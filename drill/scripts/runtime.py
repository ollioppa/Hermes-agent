"""Linux worker service and portable host-mediated turn exchange."""
import json
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Lock
from budget import ROLES, require, string
from storage import Store
from flight_adapter import flight, method, capabilities


def checkout(s):
    require(s.c['backend']=="handoff","Not a handoff run")
    # Resolve optional method before claiming. A claim must never be replayed.
    injection=method(s.c["language"]) if s.rows(
        "SELECT 1 FROM contributions WHERE state='queued' AND method=1") else []
    result=[]
    for j in s.claim():
        result.append(dict(token=j["token"],label=j["label"],role=j["role"],effort=j["effort"],
                           model=s.c["model"],tools=capabilities(s.c,j["role"]),
                           context_items=injection if j['method'] else [],prompt=j["prompt"]))
    return result


def web(s, response=None):
    """Only the outside host may service restricted public requests."""
    require(s.c['backend']=="hosted" and s.c["web"],"Web disabled")
    s.valid()
    sys.path.insert(0,str(flight()/'scripts'))
    import flight_tools as relay
    if response is None:
        pending=[]
        for role in ROLES:
            root=s.path/"queues"/role
            for ask in root.glob("*.ask"):
                try:
                    if not ask.with_suffix(".reply").exists():
                        pending.append(dict(role=role,id=ask.stem,**relay.pending(root,ask.stem)))
                except (ValueError,FileNotFoundError):
                    continue
        return pending
    role=response["role"]
    require(role in ROLES,"Unknown role")
    root=s.path/"queues"/role
    ident=response["id"]
    req=relay.pending(root,ident)
    require(req["tool"] in capabilities(s.c,role),"Access denied")
    with s.db:
        s.lock()
        s.valid()
        count=s.db.execute("SELECT COUNT(*) FROM events WHERE kind='web'").fetchone()[0]
        deny=response.get('deny') or count>=s.c["max_web"]
        if not deny and role in ("P","K"):
            string(response.get("reason"),"exception reason")
        body="Host declined." if deny else string(response.get("text"))
        require(len(body.encode())<=relay.lab.LIMIT,"Return a smaller excerpt")
        relay.publish(root/(ident+'.reply'),dict(error=bool(deny),text=body))
        s.log("denied" if deny else "web",dict(role=role,tool=req["tool"],
              length=len(body),reason=response.get("reason","")))
    return {"delivered":not deny}


class Host:
    def __init__(self,s):
        self.sessions={}
        self.guard=Lock()
        self.store=s
        self.base=flight()/'scripts'
        self.root=s.path/'queues'
        self.root.mkdir(mode=0o700,exist_ok=False)
        sys.path.insert(0,str(self.base))
        import app_server
        self.api=app_server

    def execute(self,j):
        role=j["role"]
        s=Store(self.store.path)
        def observe(event):
            if event["kind"]=="message" and event.get("phase")!="commentary":
                return
            s.log(event["kind"],dict(role=role,label=j["label"],**event))
            s.db.commit()
        try:
            if role not in self.sessions:
                directory=self.root/role
                tools=capabilities(s.c,role)
                args=[sys.executable,"-IBS",str(self.base/'flight_tools.py'),"prepare",
                      str(directory),"--host","codex","--engine","bwrap"]
                if "python" not in tools:
                    args.append("--no-lab")
                if "web_open" not in tools:
                    args.append("--offline")
                subprocess.run(args,capture_output=True,check=True)
                worker=self.api.Session(directory,model=s.c["model"] or None,
                                        effort=j["effort"],emit=observe)
                try:
                    with self.guard:
                        require(sorted(worker.config["tools"])==sorted(tools),"Tools differ")
                        for other in self.sessions.values():
                            require(all(a!=b for a,b in zip(worker.boundary,other.boundary)),
                                    "Shared session boundary")
                        self.sessions[role]=worker
                except BaseException:
                    worker.close()
                    raise
            w=self.sessions[role]
            w.emit=observe
            w.check()
            if w.effort!=j["effort"]:
                w.effort=j["effort"]
                w.ask("thread/settings/update",{"threadId":w.thread,"environments":[],"effort":w.effort})
                w.wait("thread/settings/updated",15)
            if j["method"]:
                w.ask("thread/inject_items",{"threadId":w.thread,"items":method(s.c["language"])})
            s.reload()
            s.valid()
            result=w.turn(j["prompt"])
            actual=[v["item"] for k,v in w.events if k=="item/completed" and
                    v["item"]["type"]=="userMessage"]
            require(len(actual)==1 and ''.join(x["text"] for x in actual[0]["content"]
                    if x["type"]=="text")==j["prompt"],"Delivery mismatch")
            s.finish(j["token"],result,w.thread,w.effort,w.model)
            print(j["label"],w.effort,len(result),flush=True)
        finally:
            s.db.close()

    def close(self):
        for w in self.sessions.values():
            w.close()
        shutil.rmtree(self.root,ignore_errors=True)


def serve(s, serial=False):
    import fcntl
    require(s.c["backend"]=="hosted" and sys.platform=="linux","Use handoff on this host")
    s.valid()
    with (s.path/"worker.lock").open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        require(not s.rows("SELECT 1 FROM contributions WHERE state!='queued'"),
                "Lost sessions cannot resume. Save the previous result and start a linked run.")
        method(s.c["language"])
        host=Host(s)
        pool=ThreadPoolExecutor(max_workers=1 if serial else 2)
        jobs=[]
        try:
            while True:
                s.reload()
                if s.m["phase"] in ("closed","stopped"):
                    break
                s.valid()
                for future in jobs.copy():
                    if future.done():
                        future.result()
                        jobs.remove(future)
                if not jobs and s.rows("SELECT 1 FROM contributions WHERE state='queued'"):
                    jobs=[pool.submit(host.execute,j) for j in s.claim(one=serial)]
                time.sleep(.2)
        except BaseException as exc:
            s.stop("Worker interrupted: "+type(exc).__name__)
            raise
        finally:
            with host.guard:
                for w in host.sessions.values():
                    if w.active:
                        w.proc.terminate()
            pool.shutdown(wait=True,cancel_futures=True)
            host.close()
