"""Private configuration and request contracts. No sign-in or live calls."""
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest

scripts = Path(os.environ.get("FREE_FLIGHT_TEST_DIR", Path(__file__).resolve().parents[1]/"free-flight"))/"scripts"
sys.path.insert(0, str(scripts))
import app_server as app

class Native(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.config = dict(tools=["web_search", "web_open"], engine=None, adapter=None)
    def profile(self, **kw):
        (self.root/"tools.json").write_text(json.dumps({**self.config, **kw}))
        return app.claim(self.root)
    def test_prepare_once(self):
        self.assertEqual(self.profile(), self.config)
        with self.assertRaises(FileExistsError):
            app.claim(self.root)
    def test_private(self):
        self.root.chmod(0o755)
        with self.assertRaises(ValueError):
            self.profile()
    def test_no_adapter(self):
        with self.assertRaises(ValueError):
            self.profile(adapter="/tmp/not-an-adapter")
    def test_allowlist(self):
        with self.assertRaises(ValueError):
            self.profile(tools=["shell"])
    def test_scope(self):
        self.assertFalse(app.specs(self.profile(tools=[])))
        self.assertEqual({s["name"] for s in app.specs(self.config)}, {"flight_search","flight_open"})
    def test_old_credential(self):
        (self.root/"auth.json").touch()
        with self.assertRaises(ValueError):
            self.profile()
    def test_no_lab_fallback(self):
        with self.assertRaises(ValueError):
            self.profile(tools=["python"], engine="shell")
    def test_request(self):
        self.assertEqual(app.envelope({"text":" a\nß "}),(" a\nß ",False))
        for bad in [{"text":"x","session":"other"},{"text":"x","review":"true"},{"text":" "},{}]:
            with self.assertRaises(ValueError):
                app.envelope(bad)
    def test_invalid_delivery(self):
        for p in ({"threadId":"b","tool":"flight_search","arguments":{"query":"test"}},
                  {"threadId":"a","tool":"flight_python","arguments":{"code":"pass"}},
                  {"threadId":"a","tool":"flight_open","arguments":{"url":"https://localhost/"}}):
            with self.assertRaises(ValueError):
                app.authorize(p,"a",self.config,False)
        p={"threadId":"a","tool":"flight_search","arguments":{"query":"public"}}
        with self.assertRaises(ValueError):
            app.authorize(p,"a",self.config,True)
        self.assertEqual(app.authorize(p,"a",self.config,False),"web_search")

if __name__=="__main__":
    unittest.main()
