"""One private SQLite file per investigation. Only the trusted host opens it."""
import json
import os
import secrets
import sqlite3
import time
from pathlib import Path
from budget import ROLES, require, string


def dump(value):
    return json.dumps(value, ensure_ascii=False)


SCHEMA = """
CREATE TABLE runs(config TEXT,state TEXT,started REAL);
CREATE TABLE agents(role TEXT PRIMARY KEY,identity TEXT UNIQUE,effort TEXT,model TEXT);
CREATE TABLE contributions(seq INTEGER PRIMARY KEY,token TEXT UNIQUE,role TEXT,label TEXT UNIQUE,
 prompt TEXT,method INTEGER,effort TEXT,state TEXT,answer TEXT,started REAL,ended REAL);
CREATE TABLE sources(ref TEXT PRIMARY KEY,name TEXT,version INTEGER,origin TEXT,stamp TEXT,
 scope TEXT,body TEXT,access TEXT,UNIQUE(name,version));
CREATE TABLE findings(seq INTEGER PRIMARY KEY,role TEXT,body TEXT);
CREATE TABLE questions(id TEXT PRIMARY KEY,body TEXT);
CREATE TABLE events(seq INTEGER PRIMARY KEY,at REAL,kind TEXT,body TEXT);
"""


class Store:
    def __init__(self, path, config=None):
        os.umask(0o077)
        path = Path(path).absolute()
        if config is not None:
            path.mkdir(mode=0o700, parents=True, exist_ok=False)
        require(not path.is_symlink() and path.is_dir() and not path.stat().st_mode & 0o077,
                "Use a private run directory outside the skill")
        f = path/'run.sqlite'
        if config is None:
            require(f.is_file() and not f.is_symlink(), "Run missing")
        self.path = path
        self.db = sqlite3.connect(f, timeout=15, isolation_level="IMMEDIATE")
        self.db.row_factory = sqlite3.Row
        if config is not None:
            self.db.executescript(SCHEMA)
            with self.db:
                self.db.execute("INSERT INTO runs VALUES(?,?,?)",
                                (dump(config),dump(dict(phase="new",tasks={},mirrors={},sealed=[])),time.time()))
        self.reload()

    def reload(self):
        c, m, self.started = self.db.execute("SELECT * FROM runs").fetchone()
        self.c, self.m = json.loads(c), json.loads(m)

    def lock(self):
        self.db.execute("BEGIN IMMEDIATE")
        self.reload()

    def log(self, kind, body):
        self.db.execute("INSERT INTO events(at,kind,body) VALUES(?,?,?)",(time.time(),kind,dump(body)))

    def save(self):
        self.db.execute("UPDATE runs SET state=?",(dump(self.m),))

    def rows(self, query, *params):
        return [dict(row) for row in self.db.execute(query,params)]

    def count(self):
        return self.db.execute("SELECT count(*) FROM contributions").fetchone()[0]

    def status(self):
        self.reload()
        return dict(phase=self.m["phase"], attempts=self.count(),
                    backend=self.c["backend"], elapsed=round(self.m.get("ended",time.time())-self.started,1),
                    turns=self.rows("SELECT label,role,effort,state FROM contributions ORDER BY seq"),
                    questions=self.rows("SELECT id FROM questions"), reason=self.m.get("reason"))

    def valid(self):
        require(self.m['phase'] not in ('stopped','closed'), "Run ended")
        require(time.time()-self.started < 60*self.c["max_minutes"], "Time limit reached")

    def apply(self, fn, request):
        with self.db:
            self.lock()
            self.valid()
            require(not self.rows("SELECT 1 FROM contributions WHERE state!='done'"),
                    "Wait for all completed deliveries")
            fn(self, request)
            self.log("transition",dict(action=request["do"],phase=self.m["phase"]))
            self.save()

    def queue(self, role, label, prompt, effort="high", method=False):
        require(role in ROLES and effort in ("high","medium","low"),"Role or effort invalid")
        require(self.count()<self.c['max_attempts'], "Attempt ceiling reached")
        self.db.execute("""INSERT INTO contributions(token,role,label,prompt,method,effort,state)
                         VALUES(?,?,?,?,?,?,'queued')""",
                        (secrets.token_hex(16),role,label,string(prompt),int(method),effort))

    def claim(self, one=False):
        with self.db:
            self.lock()
            self.valid()
            rows=self.rows("SELECT * FROM contributions WHERE state='queued' ORDER BY seq")
            if one:
                rows=rows[:1]
            for j in rows:
                self.db.execute("UPDATE contributions SET state='running',started=? WHERE seq=?",
                                (time.time(),j["seq"]))
            return rows

    def finish(self, token, answer, identity, effort, model="external"):
        with self.db:
            self.lock()
            self.valid()
            j=self.rows("SELECT * FROM contributions WHERE token=? AND state='running'",token)
            require(j, "Unclaimed, late, or duplicate response")
            j=j[0]
            role=j['role']
            string(identity,"opaque session identity")
            require(effort==j['effort'],"Unexpected effort")
            if self.c["model"]:
                require(model==self.c["model"],"Unexpected model")
            matches=self.rows("SELECT * FROM agents WHERE role=? OR identity=?",role,identity)
            if matches:
                require(len(matches)==1 and matches[0]['role']==role and
                        matches[0]['identity']==identity and matches[0]['model']==model,
                        "Session changed or reused across roles")
                self.db.execute("UPDATE agents SET effort=? WHERE role=?",(effort,role))
            else:
                self.db.execute("INSERT INTO agents VALUES(?,?,?,?)",(role,identity,effort,model))
            self.db.execute("UPDATE contributions SET state='done',answer=?,ended=? WHERE seq=?",
                            (string(answer),time.time(),j['seq']))
            self.log("delivered",j["label"])

    def last(self, role):
        row=self.rows("SELECT answer FROM contributions WHERE role=? AND state='done' ORDER BY seq DESC LIMIT 1",role)
        require(row,"Missing predecessor")
        return row[0]["answer"]

    def public(self,*roles):
        out=[]
        for e in self.rows("SELECT kind,body FROM events WHERE kind IN ('message','delivered') ORDER BY seq"):
            value=json.loads(e["body"])
            if e['kind']=='message':
                if value["role"] in roles:
                    out.append(value)
            else:
                j=self.rows("SELECT role, label, answer FROM contributions WHERE label=?",value)[0]
                if j['role'] in roles:
                    out.append(j)
        return out

    def stop(self, why):
        with self.db:
            self.lock()
            if self.m['phase'] not in ('closed','stopped'):
                self.m.update(phase="stopped",reason=why,ended=time.time())
                self.db.execute("UPDATE contributions SET state='interrupted' WHERE state!='done'")
                self.log('stop',why)
                self.save()
