"""Synthetic tests. No model or network."""
import os
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from budget import validate, preview
from storage import Store
from orchestrator import step


class TestKeepDigging(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.s = Store(Path(tmp.name)/'run', validate(dict(question="Main?", helpers=2, review=True)))
        self.addCleanup(self.s.db.close)

    def send(self, action, **opts):
        self.s.apply(step, dict(do=action, **opts))
        self.turns = [] if action=="close" else self.s.claim()
        for job in self.turns:
            self.s.finish(job["token"], job["label"]+" result", "test-"+job["role"], job["effort"])
        return [j["label"] for j in self.turns]

    def core(self):
        self.send("open")
        self.send("echo")
        self.assertEqual(self.turns[0]['prompt'], 'F1 result')
        self.assertTrue(self.turns[0]['method'])
        self.send("pair", context="private-context")
        self.assertNotIn("private-context", self.turns[0]["prompt"])
        self.assertIn("private-context", self.turns[1]["prompt"])
        self.assertRaises(ValueError, self.send, "decide")
        self.send("decide", position="Approved A1")
        self.assertNotIn("private-context", self.turns[0]["prompt"])

    def test_budget(self):
        self.assertEqual(preview(validate(dict(question="x")))["regular_max"],11)
        self.assertRaises(ValueError, validate, dict(question="x",opening=2))

    def test_dependent(self):
        self.assertRaises(ValueError, self.send, "pair")
        self.core()
        self.send("assign", tasks=["Only this", "Other"])
        self.assertNotIn("Main?",self.turns[0]["prompt"])
        self.assertRaises(ValueError,self.send,"review")
        self.send("reflect", roles=["H1","H2"])
        self.send("review")
        self.assertRaises(ValueError,self.send,"reflect",roles=["H1"])
        self.send("reply", objections={"H1":"missing row","H2":"which unit?"})
        self.assertNotIn("which unit?",self.turns[0]["prompt"])
        self.send("synthesis")
        self.send("judge", position="Approved A2")
        self.send("brief", text="Provisional finding")
        self.assertNotIn("K3 result", self.turns[0]["prompt"])
        for _ in range(3):self.send("echo")
        self.assertRaises(ValueError,self.send,"echo")
        self.send("close",text="Answer",questions=[dict(id="Q1",text="Further question")])
        self.assertEqual(self.s.status()["attempts"],18)

    def test_replay(self):
        self.s.apply(step,{"do":"open"})
        j=self.s.claim()[0]
        self.assertRaises(ValueError,self.send,"echo")
        self.s.finish(j["token"],"original","f","high")
        self.assertRaises(ValueError,self.s.finish,j["token"],"replacement","f","high")

    def test_source_freeze_and_versions(self):
        import sources
        example=dict(name="event",origin="synthetic",stamp="v1",scope="excerpt",body="7",access=["K","A"])
        self.assertEqual(sources.add(self.s,example),"event@1")
        self.assertRaises(ValueError,sources.read,self.s,"H1",["event@1"])
        self.send("open")
        self.assertRaises(ValueError,sources.add,self.s,example)
        self.send("echo")
        self.assertRaises(ValueError,self.send,"pair",sources={"K":["event@1"]})
        self.send("pair",sources={"A":["event@1"],"K":["event@1"]})
        self.send("decide")
        self.assertEqual(sources.add(self.s,dict(example,body="8")),"event@2")
        self.assertTrue(sources.read(self.s,"K",["event@1"])[0]["later_visible_version"])

    def test_stop_and_wrong_session(self):
        self.send("open")
        self.s.apply(step,{"do":"echo"})
        token=self.s.claim()[0]["token"]
        self.assertRaises(ValueError,self.s.finish,token,"text","replacement","high")
        self.s.stop("cancel")
        self.assertRaises(ValueError,self.s.finish,token,"text","test-F","high")

    def test_dependent_seal_and_correction(self):
        self.core()
        self.send("assign",tasks=["x","y"],dependent=True)
        self.assertRaises(ValueError,self.send,"second",result="x")
        self.send("reflect",roles=["H1"],efforts={"H1":"medium"},reason="conflicting inputs")
        self.send("second",result="scoped x")
        self.send("reflect",roles=["H2"])
        self.send("review")
        self.send("synthesis")
        self.send("judge",position="approved")
        self.send("correct",text="basis changed")
        self.send("recheck",position="corrected")
        self.assertRaises(ValueError,self.send,"correct",text="again")
        self.send("brief",text="new basis")
        self.send("close",text="qualified result", early_end="participant stopped")

    def test_quota(self):
        self.core()
        self.send("assign",tasks=["x","y"])
        for _ in range(2):self.send("reflect",roles=["H1","H2"],reason="try missing date")
        self.assertRaises(ValueError,self.send,"reflect",roles=["H2"],reason="extra case")
        self.send("review")
        self.assertRaises(ValueError,self.send,"reply",objections={"H2":"more?"})

    def test_no_helpers(self):
        self.core()
        self.send("synthesis")
        self.send("judge",position="sanitized")
        self.send("brief",text="conditional")
        self.assertRaises(ValueError,self.send,"close",text="early")
        for _ in range(3):self.send("echo")
        self.send("clarify",text="check")
        self.assertRaises(ValueError,self.send,"clarify",text="again")
        self.send("close",text="result")


if __name__ == "__main__":
    unittest.main()
