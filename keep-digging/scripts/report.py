"""Readable private reports and append-only follow-up notes."""
import json
from datetime import datetime, timezone
from budget import require, string
from storage import dump


def points(s):
    out={row["id"]:dict(json.loads(row["body"]),history=[])
         for row in s.rows("SELECT * FROM questions")}
    for row in s.rows("SELECT body FROM events WHERE kind='follow' ORDER BY seq"):
        note=json.loads(row['body'])
        out[note['id']]['history'].append(note)
    return out


def follow(s,data):
    with s.db:
        s.lock()
        require(s.m['phase']=="closed","Finish the main question first")
        ident=string(data['id'])
        selected=points(s)
        require(ident in selected,"Unknown question")
        require(isinstance(data.get("remaining",""),str),"Invalid remaining note")
        result=dict(id=ident, finding=string(data['finding']),effect=string(data['effect']),
                    remaining=data.get('remaining',''), evidence=data.get('evidence',[]))
        s.log("follow",result)
        return points(s)[ident]


def render(s):
    de=s.c['language']=="de"
    status=s.status()
    out=["# Keep Digging · "+status["phase"],s.c["question"]]
    out.extend(i['body'] for i in s.rows("SELECT body FROM findings"))
    if status['reason']:
        out.append(status['reason'])
    out.append("## Fragen und Fortsetzungen" if de else "## Questions and follow-up")
    for key,q in points(s).items():
        out.append("### "+key+" · "+q.pop('text'))
        for e in q.pop('history'):
            out.append(e['finding']+" → "+e['effect']+" "+e['remaining']+" "+dump(e['evidence']))
        if q:
            out.append(dump(q))
    out.append("## Durchführung" if de else "## Execution")
    facts=dict(backend=s.c['backend'],seconds=status['elapsed'],
               started_utc=datetime.fromtimestamp(s.started,timezone.utc).isoformat(),
               attempts=status['attempts'],agents=s.rows("SELECT role,model,effort FROM agents"),
               phases=s.rows("SELECT label,effort,state FROM contributions ORDER BY seq"),
               exceptions=s.rows("SELECT kind,body FROM events WHERE kind IN ('review_unavailable','escalate','early_helper_end')"),
               shortened=s.m.get('short',[]),tools=s.rows("SELECT body FROM events WHERE kind='tool'"),
               counts=s.rows("SELECT kind,count(*) AS total FROM events GROUP BY kind"),
               references=s.rows("SELECT ref,origin,stamp,scope FROM sources"))
    out.append("    "+json.dumps(facts,ensure_ascii=False,indent=2).replace("\n","\n    "))
    out.append("## Beiträge in Eingangsfolge" if de else "## Contributions in arrival order")
    for entry in s.public("F","K","A","H1","H2","P","L"):
        value=entry.get('text',entry.get('answer'))
        out.append("### "+entry["label"]+" · "+entry.get('phase','final'))
        out.append("    "+value.replace("\n","\n    "))
    return "\n\n".join(out)
