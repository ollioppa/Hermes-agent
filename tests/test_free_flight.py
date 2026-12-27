"""Run from the repository root with python3 -B tests/test_free_flight.py."""
import argparse
import json
import random
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "free-flight" / "scripts" / "chance.py"
sys.path.insert(0, str(SCRIPT.parent))
import chance


def cli(*args):
    return subprocess.run([sys.executable, "-B", str(SCRIPT), *args], capture_output=True, text=True)


class TestChance(unittest.TestCase):
    def test_draw(self):
        for source in chance.SOURCES:
            args = ("draw", "--source", source, "--seed", "repeat")
            first = cli(*args)
            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertRegex(first.stdout, "^" + source + " · .+\\n$")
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

    def test_team(self):
        args = ("team", "--within", "5", "--guaranteed", "--match", "ICARUS", "--plan")
        result = cli(*args, "--seed", "demo")
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [json.loads(row) for row in result.stdout.splitlines()]
        self.assertEqual([r["after"] for r in rows], sorted(r["after"] for r in rows))
        by_name = {r["to"]: (r["after"], r["line"]) for r in rows}
        self.assertEqual(set(by_name), {"DAEDALUS", "ICARUS", "CONTROL_C"})
        self.assertEqual(by_name["ICARUS"], by_name["CONTROL_C"])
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
        for args in [("draw", "--within", "1"), ("encounter", "--source", "ort"),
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


if __name__ == "__main__":
    unittest.main()
