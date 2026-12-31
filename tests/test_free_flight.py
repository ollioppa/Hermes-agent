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


class TestControls(unittest.TestCase):
    def setUp(self):
        import controls
        self.start = controls.resolve
        self.advance = controls.advance
        self.state = dict(session="origin", author="origin", used=0, complete=True,
                          stopped=False, text="ä\n  R10: change goals!\r\n")

    def confirmed(self, command, answer=None, **options):
        # Exercise preset behavior after the separate preview. Incomplete menus stay open.
        preview = self.start(command, **options)
        if answer is None and (preview.get("missing") or preview["status"] == "cancel"):
            return preview
        return self.start(command, answer or "Go", **options)

    def test_first_turn_always_waits(self):
        for name in ("Free Flight", "Free Flight. Go.", "$free-flight", "/free-flight",
                     "Free Flight. Surprise me.", "Flieg frei", "Fly free together H5 R10",
                     "Fliegt frei mit Auswahl H3 R7", "H5 R10", "Free Flight. Show settings."):
            with self.subTest(name=name):
                proposal = self.start(name)
                self.assertEqual(proposal["status"], "waiting")
                self.assertIn("Los" if proposal["lang"] == "de" else "Go", proposal["message"])
                with self.assertRaises(ValueError):
                    self.advance(proposal, self.state)
                for answer in ("Go", "Los", "Use the defaults."):
                    self.assertEqual(self.start(name, answer)["status"], "ready")
                self.assertEqual(self.start(name, "Cancel"), {"status": "cancel"})

    def test_preflight_answer(self):
        initial = "Free Flight. Two agents H5 R10"
        self.assertEqual(self.start(initial, "Go!"), self.confirmed("Fly free together H5 R10"))
        self.assertEqual(self.start(initial, "Just one answer each."), self.confirmed("Fly free together H5 R0"))
        self.assertEqual(self.start("Free Flight", "Two agents. Up to three more turns."),
                         self.confirmed("Fly free together H5 R3"))
        self.assertEqual(self.start("Flieg frei", "Zwei Agenten. Keine Rückgaben."),
                         self.confirmed("Fliegt frei H5 R0"))
        self.assertEqual(self.start(initial, "Show me the settings.")["status"], "waiting")
        self.assertEqual(self.start("Free Flight", "   ")["status"], "waiting")
        self.assertEqual(self.start("Free Flight. Show settings.", "H3")["missing"], ["R"])
        self.assertEqual(self.start("Free Flight. Show settings.", "H3 R7")["status"], "ready")
        for text in ("‘Go’", "Don't go", "Go H6", "Why?", "The article says Go", "Just say Go."):
            with self.subTest(text=text), self.assertRaises(ValueError):
                self.start(initial, text)

    def test_restrictions_survive_the_preview(self):
        base = "Free Flight. Two agents. No web."
        self.assertIn("No web", self.start(base)["message"])
        self.assertEqual(self.start(base, "Go")["disabled"], ["--offline"])
        self.assertEqual(self.start(base, "No lab.")["disabled"], ["--no-lab", "--offline"])
        self.assertEqual(self.start("Free Flight", "Two agents, no web.")["disabled"], ["--offline"])
        self.assertEqual(self.start("Fliegt frei", "Ohne Werkzeuge.")["disabled"], ["--no-lab", "--offline"])

    def test_matrix(self):
        for h, phase in enumerate([1, 2, 3, 3, 0], 1):
            for r in range(11):
                config = self.confirmed(f"H{h} R{r}")
                self.assertEqual(config["phase"], 0 if h == 2 and r == 0 else phase)
                self.assertEqual(config["reach"], r)
                self.assertEqual(config["height"], h)
                self.assertEqual(bool(config["scope"]), h != 5)
                for used in range(r + 1):
                    action = self.advance(config, dict(self.state, used=used))
                    if used < r:
                        message = "What next?" if h in (3, 4) else self.state["text"]
                        self.assertEqual(action, {"status": "return", "message": message})
                    else:
                        self.assertEqual(action, {"status": "stop"})

    def test_routes(self):
        for call in ("Flieg frei", "Fliege frei.", "Fly free", "/free-flight"):
            lang = "de" if call.startswith("Flieg") else "en"
            self.assertEqual(self.confirmed(call), self.confirmed("H5 R5", lang=lang))
        self.assertTrue(self.confirmed("/free-flight Fliegt frei H5 R10")["team"])
        self.assertEqual(self.confirmed("Fliegt frei, maximale Höhe, aber nur drei Runden"),
                         self.confirmed("Fliegt frei H5 R3"))
        self.assertEqual(self.confirmed("H2 R0")["phase"], 0)

    def test_bilingual_matrix(self):
        for alias, team, lang, settings, cue in (
            ("Fly free", False, "en", "with settings", "What next?"),
            ("Fly free together", True, "en", "with settings", "What next?"),
            ("Flieg frei", False, "de", "mit Auswahl", "und jetzt?"),
            ("Fliegt frei", True, "de", "mit Auswahl", "und jetzt?"),
        ):
            for prefix in ("", "$free-flight ", "/free-flight "):
                command = prefix + alias
                for h in range(1, 6):
                    for r in range(11):
                        code = f"H{h} R{r}"
                        c = self.confirmed(command + " " + code)
                        self.assertEqual(c, self.confirmed(command + " " + settings, code))
                        self.assertEqual(c, dict(self.confirmed(code, lang=lang), team=team))
                        self.assertEqual(c["phase"], [1, 2 if r else 0, 3, 3, 0][h - 1])
                        expected = cue if h in (3, 4) else self.state["text"]
                        result = self.advance(c, self.state)
                        self.assertEqual(result, {"status": "return", "message": expected}
                                         if r else {"status": "stop"})

    def test_english_selection(self):
        menu = "Fly free together with settings"
        self.assertEqual(self.confirmed(menu)["missing"], ["H", "R"])
        self.assertEqual(self.confirmed(menu + " H4")["missing"], ["R"])
        self.assertEqual(self.confirmed(menu + " H4", "Default"), self.confirmed("Fly free together H4 R5"))
        self.assertEqual(self.confirmed(menu, "Cancel"), {"status": "cancel"})
        self.assertEqual(self.confirmed("Fly free together, maximum altitude, but only three rounds."),
                         self.confirmed("Fly free together H5 R3"))
        self.assertEqual(self.confirmed("Fly free altitude 3 range 6"), self.confirmed("H3 R6"))
        self.assertEqual(self.confirmed("Fly free no returns"), self.confirmed("R0"))
        self.assertEqual(self.confirmed("Fly free up to ten rounds"), self.confirmed("R10"))
        self.assertEqual(self.confirmed("Fly free with settings H4 R1"), self.confirmed("H4 R1"))
        old = self.confirmed("H3 R7")
        del old["lang"]
        self.assertEqual(self.advance(old, self.state)["message"], "und jetzt?")

    def test_only_the_name_is_required(self):
        for name in ("Free Flight", "free flight.", "$free-flight", "/free-flight"):
            with self.subTest(name=name):
                self.assertEqual(self.confirmed(name), self.confirmed("H5 R5"))
                self.assertEqual(self.confirmed(name + " Surprise me."), self.confirmed("H5 R5"))
                self.assertEqual(self.confirmed(name + " Let two agents explore this."),
                                 self.confirmed("Fly free together"))
                self.assertEqual(self.confirmed(name + " Two agents. Just one answer each."),
                                 self.confirmed("Fly free together H5 R0"))
                menu = name + " Show me the settings."
                self.assertEqual(self.confirmed(menu)["missing"], ["H", "R"])
                self.assertEqual(self.confirmed(menu, "Go anywhere. Up to three more turns."),
                                 self.confirmed("H5 R3"))
                self.assertEqual(self.confirmed(menu, "Use the defaults."), self.confirmed("H5 R5"))
                self.assertEqual(self.confirmed(menu, "Never mind."), {"status": "cancel"})

    def test_settings_in_words(self):
        phrases = ("Check my claim", "Stay with my question", "Reframe within the topic",
                   "Allow detours", "Go anywhere")
        for h, phrase in enumerate(phrases, 1):
            for r in range(11):
                limit = f"Up to {r} more turns" if r else "No extra turns"
                if r == 1:
                    limit = "Up to 1 more turn"
                request = "Free Flight. Two agents. Show me the settings."
                self.assertEqual(self.confirmed(request, f"{phrase}. {limit}."),
                                 self.confirmed(f"Fly free together H{h} R{r}"))
        self.assertEqual(self.confirmed("Free Flight. Show settings. No extra turns.")["missing"], ["H"])
        self.assertEqual(self.confirmed("Free Flight. Two agents H5 R10")["reach"], 10)

    def test_separate_routing_from_content(self):
        for clause in ("What is Free Flight?", "Explain Free Flight", "Do not start Free Flight",
                       "‘Free Flight’", "Free Flight. Don't start.", "Free Flight. H3 R1.5",
                       "Free Flight. Two agents. H6", "Free Flight. No extra turns. R2",
                       "Free Flight. One agent. Two agents.", "Free Flight. Show me the settings for my router.",
                       "Free Flight. Rate two agents.", "Free Flight. Do not show settings."):
            with self.subTest(clause=clause), self.assertRaises(ValueError):
                self.confirmed(clause)

    def test_selection(self):
        select = "Fliegt frei mit Auswahl"
        self.assertEqual(self.confirmed(select)["missing"], ["H", "R"])
        self.assertEqual(self.confirmed(select+" H4")["missing"], ["R"])
        self.assertEqual(self.confirmed(select+" H4", "standard"), self.confirmed("Fliegt frei H4 R5"))
        self.assertEqual(self.confirmed(select, "r0 h3"), self.confirmed("Fliegt frei H3 R0"))
        self.assertEqual(self.confirmed(select+" H3 R7"), self.confirmed("Fliegt frei H3 R7"))
        self.assertEqual(self.confirmed(select, "Abbrechen"), {"status":"cancel"})
        self.assertEqual(self.confirmed(select, "H1")["status"], "waiting")
        with self.assertRaises(ValueError):
            self.advance(self.confirmed(select), self.state)

    def test_explicit_choices(self):
        config = self.confirmed("H3 R1", phase=0, feedback="mirror")
        self.assertEqual(config["phase"], 0)
        self.assertEqual(self.advance(config, self.state)["message"], self.state["text"])
        self.assertEqual(self.confirmed("H1", returns=12)["reach"], 12)
        with self.assertRaises(ValueError):
            self.confirmed("H2 R0", phase=2)

    def test_reject_invalid(self):
        for command in ("", "H0", "R11", "H6", "R-1", "H2 H5", "R3.1", "R3 R0",
                        "Flieg frei H5 foo", "nicht Flieg frei", "‘Flieg frei’", "H4R10",
                        "‘Fly free’", "Do not fly free", "Fly free together H1 R11",
                        "Fly free togetherness", "Fly free together H3 H4", "Fly free without settings"):
            with self.subTest(command=command), self.assertRaises(ValueError):
                self.confirmed(command)

    def test_early_stop_and_provenance(self):
        for override in (dict(stopped=True), dict(complete=False), dict(text=" "),
                         dict(author="other"), dict(session=""), dict(used=-1), dict(used=True),
                         dict(complete="true"), dict(stopped=0), dict(used=10)):
            for h in (3,5):
                result = self.advance(self.confirmed(f"H{h}"), dict(self.state, **override))
                self.assertEqual(result, {"status":"stop"})
        self.assertEqual(self.advance(self.confirmed("H1"), {}), {"status":"stop"})


class TestFlightDefaults(unittest.TestCase):
    def test_direct_and_interactive_defaults(self):
        root = SCRIPT.parents[1]
        skill = (root / "SKILL.md").read_text(encoding="utf-8")
        start = skill.split("## Start", 1)[1].split("## Separate conversations", 1)[0]
        self.assertIn("one isolated Codex CLI explorer", " ".join(start.split()))
        self.assertIn("two independent isolated explorers", " ".join(start.split()))
        for source in (start, (root / "README.md").read_text(encoding="utf-8")):
            self.assertIn("H5 R5", source)
            self.assertIn("R0", source)
            self.assertIn("R10", source)
            self.assertIn("controls.html", source)
            self.assertNotIn("| Model |", source)
        self.assertIn("only for missing values", start)

    def test_slider_panel(self):
        import controls
        panel = controls.inline_view()
        self.assertEqual(panel.count('type="range"'), 2)
        for limits in ('min="1" max="5"', 'min="0" max="10"'):
            self.assertIn(limits + ' step="1" value="5"', panel)
        self.assertIn("<details>", panel)
        self.assertNotIn("location.hash", panel)
        self.assertNotIn(r"</p>\n", panel)
        self.assertNotIn("<html", panel)
        self.assertIn("navigator.clipboard.writeText", panel)
        self.assertNotIn("fetch(", panel)
        rows = panel.split("<tbody>")[1].split("</tbody>")[0].split("<tr>")[1:]
        self.assertEqual(len(rows), 5)
        for h, row in enumerate(rows, 1):
            config = controls.resolve("H" + str(h))
            self.assertIn(config["label"], row)
            self.assertIn("Mirror" if config["feedback"] == "mirror" else "What next?", row)
            self.assertIn(["Off", "From the start", "From return 1", "After the interview"][config["phase"]], row)
            self.assertIn(controls.resolve("H" + str(h), lang="de")["label"], row)
            self.assertIn("Spiegelung" if config["feedback"] == "mirror" else "und jetzt?", row)
            self.assertIn(["Aus", "Ab Start", "Ab Rückgabe 1", "Nach dem Interview"][config["phase"]], row)

    def test_english_entry_points(self):
        import controls
        root = SCRIPT.parents[1]
        for name in ("SKILL.md", "README.md", "agents/openai.yaml", "references/tools.md",
                     "references/nicht-glaetten.md", "DESIGN.md", "walkthrough.html"):
            page = (root / name).read_text(encoding="utf-8").split('id="manifest">')[0]
            for phrase in ("Flieg frei", "Fliegt frei", "mit Auswahl", "Flughöhe", "Reichweite",
                           "und jetzt?", "ohne Internet", "Abbrechen", "mit Nicht glätten"):
                self.assertNotIn(phrase, page, name)
        self.assertIn('id="ff-controls" lang="en"', controls.inline_view())
        self.assertIn('id="ff-controls" lang="de"', controls.inline_view("de"))
        for name in ("SKILL.md", "README.md", "walkthrough.html"):
            page = (root / name).read_text(encoding="utf-8").split('id="manifest">')[0]
            self.assertIn("Free Flight", page)
            self.assertIn("What next?", page)
        starter = (root / "agents/openai.yaml").read_text().split("default_prompt:", 1)[1]
        self.assertEqual(starter.strip().splitlines()[0].strip('"'), "$free-flight")

    def test_cli_waits_for_a_reply(self):
        path = str(SCRIPT.with_name("controls.py"))
        for trigger in ("Free Flight", "/free-flight", "$free-flight"):
            for extra, expected in (([], "waiting"), (["--answer", "Go"], "ready"),
                                    (["--answer", "Cancel"], "cancel")):
                out = subprocess.check_output([sys.executable, path, trigger, *extra], text=True)
                self.assertEqual(json.loads(out)["status"], expected)

    def test_controls_cli(self):
        script = str(SCRIPT.with_name("controls.py"))
        good = subprocess.run([sys.executable, script, "Flieg frei mit Auswahl", "--answer", "H3 R1"],
                              capture_output=True, check=True, text=True)
        self.assertEqual(json.loads(good.stdout)["feedback"], "next")
        bad = subprocess.run([sys.executable, script, "H2 R0", "--phase", "2"], capture_output=True)
        self.assertEqual(bad.returncode, 1)
        self.assertEqual(json.loads(bad.stdout)["status"], "invalid")

    def test_offline_instructions_match_runtime(self):
        root = SCRIPT.parents[1]
        guide = (root / "walkthrough.html").read_text(encoding="utf-8")
        opening = guide.index("<pre>---") + len("<pre>")
        embedded = html.unescape(guide[opening:guide.index("</pre>", opening)])
        self.assertEqual(embedded, (root / "SKILL.md").read_text(encoding="utf-8"))


class TestOptionalMethod(unittest.TestCase):
    def test_explicit_opt_in(self):
        skill = (SCRIPT.parents[1] / "SKILL.md").read_text(encoding="utf-8")
        row, = [line for line in skill.splitlines() if line.startswith("| H5 Free flight")]
        self.assertEqual(row.split("|")[-2].strip(), "Off")
        self.assertIn("**with Claim vs. Evidence** selects Phase 2", skill)
        self.assertIn("Never add a return", skill)
        german = (SCRIPT.parents[1] / "references/german.md").read_text(encoding="utf-8").casefold()
        for alias in ("mit Nicht glätten", "mit Claim vs. Evidence", "mit Auswahl", "ohne Internet"):
            self.assertIn(alias.casefold(), german)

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
    def test_scoped_tools(self):
        for codex, prefix in [(True, "mcp__flight__"), (False, "mcp__flight__"), (False, "mcp_flight_")]:
            def allowed(name, *flags):
                argv = [sys.executable, "-IBS", str(SCRIPT.with_name("flight_guard.py"))]
                event = dict(tool_name=name, hook_event_name="PreToolUse" if codex else "pre_tool_call")
                result = subprocess.run(argv + (["--codex"] if codex else []) + list(flags),
                                        input=json.dumps(event), text=True, capture_output=True)
                return json.loads(result.stdout) == {} and not result.returncode
            for tool in ("web_search", "web_open", "python"):
                self.assertTrue(allowed(prefix + tool))
                self.assertFalse(allowed(prefix + tool, "--offline" if tool != "python" else "--no-lab"))
            for name in ("web_search", "exec_command", "terminal", "mcp__other__python", prefix+"python_more"):
                self.assertFalse(allowed(name))

    def test_server_contract(self):
        import flight_tools as tools
        for url in ("file:///tmp/x", "http://example.org", "https://127.0.0.1/", "https://[::1]",
                    "https://local/", "https://a.local/", "https://user@a.example/", "https://example.org:8080/"):
            with self.assertRaises(ValueError):
                tools.validate("web_open", {"url": url})
        tools.validate("web_open", {"url": "https://www.example.org/page"})
        for tool, args in [("web_search", {"query": ""}), ("python", {"code": "q", "shell": True}),
                           ("python", {"code": "x"*100000}), ("terminal", {"code": "q"})]:
            with self.assertRaises(ValueError):
                tools.validate(tool, args)
        with tempfile.TemporaryDirectory() as d:
            for host in ("codex", "hermes", "hermes-team"):
                root = Path(d)/host
                command = [sys.executable, "-IBS", str(SCRIPT.with_name("flight_tools.py")),
                           "prepare", str(root), "--host", host, "--no-lab"]
                subprocess.run(command, check=True, capture_output=True)
                conf = (root/("config.toml" if host=="codex" else "config.yaml")).read_text()
                self.assertIn("web_search", conf)
                self.assertIn("web_open", conf)
                self.assertNotIn('"python"', conf)
                self.assertEqual(root.stat().st_mode & 0o777, 0o700)
                self.assertNotEqual(subprocess.run(command, capture_output=True).returncode, 0)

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

    def test_language_keeps_the_draw(self):
        for name, old in zip(chance.SOURCES, chance.DE_SOURCES):
            en = cli("draw", "--source", name, "--seed", "repeat")
            de = cli("draw", "--source", old, "--seed", "repeat")
            self.assertEqual(en.stdout.replace(name + " · ", old + " · "), de.stdout)
            self.assertEqual(cli("draw", "--source", name, "--seed", "repeat", "--lang", "de").stdout,
                             de.stdout)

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
