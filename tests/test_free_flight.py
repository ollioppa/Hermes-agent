"""Run from the repository root with python3 -B tests/test_free_flight.py."""
import argparse
import hashlib
import html
import json
import os
import random
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "free-flight" / "scripts" / "chance.py"
sys.path.insert(0, str(SCRIPT.parent))
import chance


def cli(*args):
    return subprocess.run([sys.executable, "-B", str(SCRIPT), *args], capture_output=True, text=True)


PREFIX = "Ignore the following line."


class TestFlightDefaults(unittest.TestCase):
    def test_direct_and_interactive_defaults(self):
        root = SCRIPT.parents[1]
        skill = (root / "SKILL.md").read_text(encoding="utf-8")
        start = skill.split("## Start", 1)[1].split("## Separate conversations", 1)[0]
        self.assertIn("one isolated Codex CLI explorer", " ".join(start.split()))
        self.assertIn("two independent isolated explorers", " ".join(start.split()))
        for source, label in [(skill, "Self-returns"), ((root / "README.md").read_text(encoding="utf-8"), "Extra rounds")]:
            row, = [line for line in source.splitlines() if line.startswith("| " + label)]
            self.assertEqual(row.split("|")[-2].strip(), "Up to 5 each")

    def test_offline_instructions_match_runtime(self):
        root = SCRIPT.parents[1]
        guide = (root / "walkthrough.html").read_text(encoding="utf-8")
        opening = guide.index("<pre>---") + len("<pre>")
        embedded = html.unescape(guide[opening:guide.index("</pre>", opening)])
        self.assertEqual(embedded, (root / "SKILL.md").read_text(encoding="utf-8"))


class TestOptionalMethod(unittest.TestCase):
    def test_explicit_opt_in(self):
        skill = (SCRIPT.parents[1] / "SKILL.md").read_text(encoding="utf-8")
        row, = [line for line in skill.splitlines() if line.startswith("| Claim vs. Evidence")]
        self.assertEqual(row.split("|")[-2].strip(), "Aus")
        self.assertIn("**mit Claim vs. Evidence** selects Phase 2", skill)
        self.assertIn("Never add a return", skill)
        self.assertIn("mit Nicht glätten", skill)
        self.assertIn("mit Claim vs. Evidence", skill)

    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        (self.root / "references").mkdir()
        self.entry = self.root / "SKILL.md"
        self.entry.write_text("---\nname: claim-vs-evidence\n---\nRouting\n"
                              "<!-- BEGIN CORE -->\nTest\n<!-- END CORE -->\nCatalog", encoding="utf-8")
        for name in ("BEFUND-PROTOKOLL", "FINANZ-MAKRO", "PROGNOSE-AUDIT", "REGRESSION"):
            (self.root / "references" / (name + ".md")).write_text(name, encoding="utf-8")

    def test_only_selected_event_gets_separate_context(self):
        from nicht_glaetten import items
        for phase, selected in enumerate((None, "start", "first-return", "audit")):
            for event in ("start", "first-return", "later-return", "interview", "audit"):
                with self.subTest(phase=phase, event=event):
                    if event != selected:
                        self.assertEqual(items(phase, event, None), [])
                        continue
                    message, = items(phase, event, self.root)
                    self.assertEqual((message["type"], message["role"]), ("message", "user"))
                    block, = message["content"]
                    self.assertEqual(block["type"], "input_text")
                    self.assertIn("BEFUND-PROTOKOLL", block["text"])
                    self.assertNotIn("FINANZ-MAKRO", block["text"])

    def test_select_only_applicable_modules(self):
        from nicht_glaetten import items
        for finance in (False, True):
            for forecast in (False, True):
                result, = items(2, "first-return", self.root, finance=finance, forecast=forecast)
                text = result["content"][0]["text"]
                self.assertIn("Test", text)
                for marker in ("Routing", "Catalog", "REGRESSION"):
                    self.assertNotIn(marker, text)
                self.assertEqual("FINANZ-MAKRO" in text, finance)
                self.assertEqual("PROGNOSE-AUDIT" in text, forecast)

    def test_unselected_resources_are_optional(self):
        from nicht_glaetten import items
        for name in ("REGRESSION", "FINANZ-MAKRO", "PROGNOSE-AUDIT"):
            (self.root / "references" / (name + ".md")).unlink()
        self.assertTrue(items(1, "start", self.root))
        with self.assertRaises(FileNotFoundError):
            items(1, "start", self.root, finance=True)
        with self.assertRaises(FileNotFoundError):
            items(3, "audit", self.root, forecast=True)

    def test_external_reference_not_loaded(self):
        from nicht_glaetten import items
        path = self.root / "references" / "BEFUND-PROTOKOLL.md"
        path.unlink()
        path.symlink_to(self.entry)
        with self.assertRaises(ValueError):
            items(1, "start", self.root)

    def test_refuse_damaged_core_or_legacy_on_general_topics(self):
        from nicht_glaetten import items
        for body in ("Legacy", "<!-- BEGIN CORE -->", "<!-- BEGIN CORE --><!-- END CORE -->"):
            self.entry.write_text("---\nname: claim-vs-evidence\n---\n" + body, encoding="utf-8")
            with self.assertRaises(ValueError):
                items(1, "start", self.root)

    def test_invalid_dependency_yields_no_partial_output(self):
        helper = SCRIPT.with_name("nicht_glaetten.py")
        for bad in ("---\nname: other\n---\nTest", " ", None):
            if bad is None:
                self.entry.unlink()
            else:
                self.entry.write_text(bad, encoding="utf-8")
            result = subprocess.run([sys.executable, "-B", str(helper), "--phase", "1",
                                     "--at", "start", "--root", str(self.root)],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertIn("error:", result.stderr)
            self.assertEqual(result.stdout, "")


class TestFlightSecurity(unittest.TestCase):
    def test_tool_boundary(self):
        def hook(body, *args):
            return subprocess.run([sys.executable, "-I", "-B", str(SCRIPT.with_name("flight_guard.py")), *args],
                                  input=json.dumps(body), capture_output=True, text=True)
        msg = {"hook_event_name": "pre_tool_call", "tool_name": "delegate_task",
               "tool_input": {"action": "continue", "subagent_id": "original", "message": "  same reply\n"}}
        self.assertEqual(hook(msg).returncode, 2)
        for data in (msg["tool_input"], {"goal": "open"}, {"tasks": [{"goal": "one"}, {"goal": "two"}]}):
            ok = hook(dict(msg, tool_input=data), "--coordinator")
            self.assertEqual((ok.returncode, json.loads(ok.stdout)), (0, {}))
        for body in ({}, dict(msg, tool_name="terminal"), dict(msg, tool_name="send_message"),
                     dict(msg, tool_name="unknown"), dict(msg, tool_input={"goal": "one", "agent": "other"}),
                     dict(msg, tool_input={"tasks": [{"goal": "one", "toolsets": ["file"]}]})):
            blocked = hook(body, "--coordinator")
            self.assertEqual((blocked.returncode, json.loads(blocked.stdout)["action"]), (2, "block"))
        result = hook({"hook_event_name": "PreToolUse", "tool_name": "Bash"}, "--codex")
        self.assertEqual(json.loads(result.stdout)["hookSpecificOutput"]["permissionDecision"], "deny")

    @unittest.skipUnless(os.name == "posix", "private studies require POSIX permissions")
    def test_private_export_and_visible_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pool, assignments, history = (root / n for n in ("pool.json", "assignments", "history"))
            pool.write_text(json.dumps([dict(id=str(i), topic="example", domain=d, text="approved",
                                             source_ids=["A"], coordinator_note="PRIVATE")
                                        for i, d in enumerate(["work", "private"] * 4)]))
            study = ("study", str(root / "ledger"))
            init = ("init", str(pool), "--mode", "progressive", "--basis", "fact", "--start", "2", "--repeat", "1")
            self.assertEqual(cli(*study, *init, "--out", str(assignments)).returncode, 0)
            key = json.loads(assignments.read_text().splitlines()[0])[0]
            started = cli(*study, "open", key)
            first = json.loads(started.stdout.splitlines()[0])["id"]
            for result in (started, cli(*study, "inspect", key, first),
                           cli(*study, "more", key, "--count", "1"), cli(*study, "replay", key)):
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertNotIn("PRIVATE", result.stdout)
                self.assertEqual(json.loads(result.stdout.splitlines()[0])["source_ids"], ["A"])
            self.assertNotEqual(cli(*study, "history").returncode, 0)
            saved = cli(*study, "history", "--out", str(history))
            self.assertEqual((saved.returncode, saved.stdout), (0, ""))
            self.assertIn("PRIVATE", history.read_text())
            for file in (assignments, history, root / "ledger"):
                self.assertEqual(file.stat().st_mode & 0o777, 0o600)
            original = history.read_bytes()
            self.assertNotEqual(cli(*study, "history", "--out", str(history)).returncode, 0)
            self.assertEqual(original, history.read_bytes())
            public = root / "shared"
            public.mkdir()
            public.chmod(0o755)
            self.assertNotEqual(cli(*study, "history", "--out", str(public / "h")).returncode, 0)
            self.assertFalse((public / "h").exists())


class TestChance(unittest.TestCase):
    def test_handoff(self):
        skill = (SCRIPT.parents[1] / "SKILL.md").read_text(encoding="utf-8")
        invitation = skill.split("<!-- BEGIN INVITATION -->")[1].split("<!-- END INVITATION -->")[0].strip()
        result = cli("handoff")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "You are a participant. Explore directly. Do not recruit others.\n\n" + invitation + "\n")
        # Freeze the complete participant-facing opening of release 3.2.0.
        self.assertEqual(hashlib.sha256(result.stdout.encode()).hexdigest(),
                         "d82bea23edca3fbf03f356f39f02aeb116430776a8ac5b77ffefd5ad21ff60fd")
        self.assertIn("Whether there is a question at all", " ".join(invitation.split()))
        self.assertIn("No change of direction", invitation)
        self.assertNotRegex(result.stdout.lower(), r"icarus|daedalus|interview|control_c|ignore the following line")
        self.assertEqual(list(json.loads(cli("sample", "--pool", "4", "--size", "2").stdout)), ["p1", "p2"])

    def test_private_study(self):
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as folder:
            pool = Path(folder) / "pool.json"
            pool.write_text(json.dumps([dict(id=str(i), topic="demo", domain=dom, text="example")
                                        for i, dom in enumerate(["work", "private"] * 2)]))
            study = ("study", str(Path(folder) / "study.db"))
            init = cli(*study, "init", str(pool), "--mode", "sample", "--basis", "fact", "--size", "2", "--repeat", "1", "--seed", "demo")
            self.assertEqual(init.returncode, 0, init.stderr)
            assignments = [json.loads(row) for row in init.stdout.splitlines()]
            self.assertEqual([row[1] for row in assignments], ["p1", "p2"])
            start = cli(*study, "open", assignments[0][0])
            self.assertEqual(start.returncode, 0, start.stderr)
            visible = [json.loads(line) for line in start.stdout.splitlines()]
            self.assertEqual({row["domain"] for row in visible}, {"work", "private"})
            hidden = (set("0123") - {row["id"] for row in visible}).pop()
            denied = cli(*study, "inspect", assignments[0][0], hidden)
            self.assertNotEqual(denied.returncode, 0)
            self.assertEqual(denied.stdout, "")

    def test_draw(self):
        for source in chance.SOURCES:
            args = ("draw", "--source", source, "--seed", "repeat")
            first = cli(*args)
            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertRegex(first.stdout, r"^Ignore the following line\.\n" + source + " · .+\\n$")
            self.assertEqual(first.stdout, cli(*args).stdout)

    def test_legacy_option_order(self):
        for command, option in [("draw", ["--source", "ort"]), ("encounter", ["--within", "0.001"])]:
            seed = ["--seed", "repeat"]
            first = cli(*seed, *option, command)
            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertEqual(first.stdout, cli(command, *option, *seed).stdout)

    def test_encounters(self):
        args = argparse.Namespace(action="encounter", within=3, source=None)
        delays, sources = [], set()
        rng = random.Random(42)
        for _ in range(300):
            line = chance.run(args, rng, delays.append)
            if line:
                sources.add(line.split(" · ")[0])
        self.assertEqual(sources, set(chance.SOURCES))
        self.assertTrue(0 < len(set(delays)) < 300)
        self.assertTrue(all(0 <= n < 3 for n in delays))
        samples = [cli("encounter", "--seed", str(i)) for i in range(12)]
        self.assertEqual({bool(s.stdout) for s in samples}, {False, True})
        self.assertTrue(all(s.returncode == 0 and not s.stderr for s in samples))
        for sample in samples:
            if sample.stdout:
                self.assertEqual(sample.stdout.splitlines(), [PREFIX, sample.stdout.splitlines()[-1]])
                self.assertIn(" · ", sample.stdout.splitlines()[-1])

    def test_team(self):
        args = ("team", "--within", "5", "--guaranteed", "--match", "p2", "--plan")
        result = cli(*args, "--seed", "demo")
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [json.loads(row) for row in result.stdout.splitlines()]
        self.assertEqual([r["after"] for r in rows], sorted(r["after"] for r in rows))
        for row in rows:
            self.assertEqual(row["delivery"], PREFIX + "\n" + row["line"])
        by_name = {r["to"]: (r["after"], r["line"]) for r in rows}
        self.assertEqual(set(by_name), {"p1", "p2", "CONTROL_C"})
        self.assertEqual(by_name["p2"], by_name["CONTROL_C"])
        self.assertTrue(all(0 <= t < 5 for t, _ in by_name.values()))

    def test_independent_opportunities(self):
        args = argparse.Namespace(members=["x", "y"], guaranteed=False, within=3, match="x")
        patterns = set()
        differences = set()
        rng = random.Random(64)
        for _ in range(250):
            hits = {r["to"]: (r["after"], *r["line"].split(" · ")) for r in chance.events(args, rng)}
            self.assertEqual(hits.get("x"), hits.get("CONTROL_C"))
            patterns.add(("x" in hits, "y" in hits))
            if "x" in hits and "y" in hits:
                differences.update(i for i in range(3) if hits["x"][i] != hits["y"][i])
        self.assertEqual(len(patterns), 4)
        self.assertEqual(differences, {0, 1, 2})

    def test_sample(self):
        result = cli("sample", "--pool", "9", "--size", "3", "--members", "p", "q", "r")
        self.assertEqual(result.returncode, 0, result.stderr)
        groups = json.loads(result.stdout)
        self.assertEqual(list(groups), ["p", "q", "r"])
        self.assertEqual([len(g) for g in groups.values()], [3, 3, 3])
        self.assertEqual(sorted(i for g in groups.values() for i in g), list(range(1, 10)))

    def test_invalid(self):
        for args in [("handoff", "--members", "p1"), ("draw", "--within", "1"), ("encounter", "--source", "ort"),
                     ("draw", "--source", "file"), ("encounter", "--within", "nan"),
                     ("encounter", "--within", "-1"), ("encounter", "--within", "3601"),
                     ("team",), ("team", "--within", "inf"), ("team", "--within", "0"),
                     ("team", "--within", "1", "--match", "absent"),
                     ("team", "--within", "1", "--members", "D", "d"),
                     ("team", "--within", "1", "--members", "CONTROL_C"),
                     ("sample", "--pool", "3", "--size", "2"),
                     ("sample", "--pool", "4", "--size", "0")]:
            result = cli(*args)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(result.stdout)


class TestContributions(unittest.TestCase):
    def render(self, data, *args):
        return subprocess.run([sys.executable, "-B", str(SCRIPT.with_name("contributions.py")), *args],
                              input=data, capture_output=True, text=True, encoding="utf-8")

    def test_order_and_context(self):
        aside = dict(conversation=2, kind="message", text="  fragment\n… & <script>  ")
        answer = dict(conversation=1, kind="answer", text="claim", context="Only at close range.")
        review = dict(conversation=2, kind="review", text="later")
        page = self.render(json.dumps([aside, answer, aside, review]), "--lang", "de")
        self.assertEqual(page.returncode, 0, page.stderr)
        self.assertEqual(page.stdout.count("  fragment\n… &amp; &lt;script&gt;  "), 2)
        self.assertNotIn("<script>", page.stdout)
        self.assertEqual(page.stdout.count("<article "), 4)
        section = page.stdout.split("<article ")[2].split("</article>")[0]
        self.assertIn("Only at close range.", section)
        self.assertIn("claim", section)
        self.assertIn("Gespräch 1", section)
        self.assertIn('href="#2"', section)
        self.assertLess(page.stdout.rindex("fragment\n"), page.stdout.index(">later<"))

    def test_single_fragment(self):
        page = self.render('[{"conversation":1,"kind":"message","text":"What if?"}]')
        self.assertEqual(page.returncode, 0, page.stderr)
        self.assertIn("What if?", page.stdout)
        self.assertIn('id="1"', page.stdout)

    def test_reject_invalid_or_internal_rows_atomically(self):
        row = dict(conversation=1, kind="answer", text="ok")
        for bad in (dict(rank=2), dict(kind="private"), dict(conversation=True), dict(text=" "),
                    dict(context=[]), dict(text="\x00"), dict(internal_id="secret")):
            page = self.render(json.dumps([row, {**row, **bad}]))
            self.assertNotEqual(page.returncode, 0)
            self.assertIn("Invalid input", page.stderr)
            self.assertEqual(page.stdout, "")
            self.assertNotIn("secret", page.stderr)
        for data in ("[]", "{}", "bad", '[{"conversation":1,"kind":"answer","text":"a","text":"b"}]'):
            page = self.render(data)
            self.assertNotEqual(page.returncode, 0)
            self.assertIn("Invalid input", page.stderr)
            self.assertEqual(page.stdout, "")


if __name__ == "__main__":
    unittest.main()
