#!/usr/bin/env python3
"""Keep Digging CLI. All structured input is JSON from the trusted host on stdin."""
import json
import os
from pathlib import Path
import sqlite3
import sys
from budget import validate, preview, require, string
from storage import Store,dump
from orchestrator import step
from runtime import serve, checkout, web
import sources


def request():
    obj=json.load(sys.stdin)
    require(isinstance(obj,dict),"Expected a JSON object")
    return obj


def main(args):
    if not args or args[0] in ("help","--help"):
        return "keep_digging.py preview | init/step/status/read/serve/claim/return/source/sources/web/answer/stop/report/points/follow RUN [arg] — see references/usage.md"
    action=args[0]
    if action=="preview":
        return preview(validate(request()))
    path=Path(args[1]).expanduser().resolve()
    root=Path(__file__).resolve().parents[1]
    require(not path.is_relative_to(root),"Run data belongs outside the skill")
    if action=="init":
        return Store(path,validate(request())).status()
    s=Store(path)
    if action=="status":
        return s.status()
    if action=="step":
        s.apply(step,request())
        return s.status()
    if action=="serve":
        return serve(s, "--serial" in args[2:])
    if action=="claim":
        return checkout(s)
    if action=="return":
        require(s.c["backend"]=="handoff","Not a handoff run")
        r=request()
        s.finish(r['token'],r['answer'],r['identity'],r['effort'],string(r["model"]))
        return s.status()
    if action=="read":
        if len(args)==3:
            return s.rows("SELECT label,answer FROM contributions WHERE label=? AND state='done'",args[2])
        return s.rows("SELECT label,answer FROM contributions WHERE state='done' ORDER BY seq")
    if action=="stop":
        s.stop("User stop")
        return s.status()
    if action=="source":
        return sources.add(s,request())
    if action=="sources":
        return s.rows("SELECT ref,origin,stamp,scope,access FROM sources")
    if action=="web":
        return web(s)
    if action=="answer":
        return web(s,request())
    if action in ("report","points","follow"):
        import report
        if action=="report":
            return report.render(s)
        if action=="points":
            return report.points(s)
        return report.follow(s,request())
    raise ValueError("Unknown command")


if __name__=="__main__":
    os.umask(0o077)
    try:
        result=main(sys.argv[1:])
        if result is not None:
            print(result if isinstance(result,str) else dump(result))
    except (ValueError,TypeError,KeyError,IndexError,OSError,RuntimeError,sqlite3.Error) as err:
        print("Keep Digging:",err,file=sys.stderr)
        sys.exit(1)
