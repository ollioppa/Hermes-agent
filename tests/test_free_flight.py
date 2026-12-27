"""Run from the repository root with python3 -B tests/test_free_flight.py."""
import argparse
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

    def test_invalid(self):
        for args in [("draw", "--within", "1"), ("encounter", "--source", "ort"),
                     ("draw", "--source", "file"), ("encounter", "--within", "nan"),
                     ("encounter", "--within", "-1"), ("encounter", "--within", "3601")]:
            result = cli(*args)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(result.stdout)


if __name__ == "__main__":
    unittest.main()
