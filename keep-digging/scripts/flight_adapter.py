"""Read the installed sibling's opening and method. Never modify its checkout."""
import os
import sys
import re
from pathlib import Path
from budget import require


def locate(name, variable):
    legacy=variable.replace("KEEP_DIGGING_","DRILL_",1)
    location=os.environ.get(variable,os.environ.get(legacy))
    if location:
        paths=[Path(location).expanduser()]
    else:
        paths=list(Path(__file__).resolve().parents[2].iterdir())
    valid=[]
    for folder in paths:
        f=folder/'SKILL.md'
        if folder.is_symlink() or not f.is_file() or f.is_symlink():
            continue
        header=f.read_text(encoding="utf-8").split('---',2)
        if len(header)==3 and re.search(r'(?m)^name: *'+re.escape(name)+r' *$',header[1]):
            valid.append(folder.resolve())
    require(len(valid)==1, "Set "+variable+" to the trusted "+name+" skill directory")
    return valid[0]


def flight():
    return locate("free-flight","KEEP_DIGGING_FLIGHT")


def invitation():
    body=(flight()/'SKILL.md').read_text(encoding="utf-8")
    start, end='<!-- BEGIN INVITATION -->','<!-- END INVITATION -->'
    require(body.count(start)==body.count(end)==1,"Incompatible Free Flight")
    return body.split(start)[1].split(end)[0].strip()


def method(language):
    sys.path.insert(0,str(flight()/'scripts'))
    from nicht_glaetten import items
    return items(2,'first-return',locate("claim-vs-evidence","KEEP_DIGGING_METHOD"),lang=language)


def capabilities(c,role):
    tools=[]
    if c['web'] and role in ('K','H1','H2','P','L'):
        tools.extend(['web_search','web_open'])
    if c['lab'] and role!='F':
        tools.append('python')
    return tools
