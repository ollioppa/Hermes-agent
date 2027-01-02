"""Only the host can add snapshots or explicitly grant an immutable reference."""
import json
from budget import ROLES, require, string
from storage import dump


def add(s, data):
    with s.db:
        s.lock()
        s.valid()
        name=string(data['name'])
        access=data["access"]
        require(isinstance(access,list) and all(x in ROLES for x in access),"Invalid source scope")
        if s.m['phase'] in ('opened','paired'):
            require(not (set(access) & {'K','A'}), "Freeze core views through first positions")
        seq=s.db.execute("SELECT IFNULL(max(version),0)+1 FROM sources WHERE name=?",(name,)).fetchone()[0]
        ref=name+"@"+str(seq)
        fields=[string(data[k],k) for k in ('origin','stamp','scope','body')]
        s.db.execute('INSERT INTO sources VALUES(?,?,?,?,?,?,?,?)',(ref,name,seq,*fields,dump(access)))
        s.log("source",{"ref":ref,"recheck_earlier_uses":seq>1})
        return ref


def read(s, role, refs):
    require(isinstance(refs,list),"Provide a list of source IDs")
    items=[]
    for ref in refs:
        rows=s.rows("SELECT * FROM sources WHERE ref=?",string(ref))
        require(rows and role in json.loads(rows[0]["access"]),"Unavailable reference for "+role)
        row=rows[0]
        del row["access"]
        latest=s.rows("SELECT version,access FROM sources WHERE name=? AND version>?",row["name"],row["version"])
        row["later_visible_version"]=any(role in json.loads(v['access']) for v in latest)
        items.append(row)
    if items:
        s.log("local_read",dict(role=role,refs=refs,characters=sum(len(i["body"]) for i in items)))
    return items
