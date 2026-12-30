"""Private, replayable paired draws. Only the coordinator has the full ledger."""
import argparse
import datetime
import hashlib
import json
import os
import random
import sqlite3
import stat
import sys
from pathlib import Path

MODES = ("shuffle", "sample", "overlap", "progressive")
BASES = ("fact", "topic")
NAMES = ("p1", "p2")
REQUIRED = ("id", "topic", "domain", "text")
EVIDENCE = ("period", "source_ids", "qualifications", "corrections")


def participant_record(row):
    """Project at read time, including records in existing private ledgers."""
    if not isinstance(row, dict) or any(
            not isinstance(row.get(k), str) or not row[k].strip() for k in REQUIRED):
        raise ValueError("Each row needs id, topic, domain, text")
    packet = {key: row[key] for key in REQUIRED}
    for key in EVIDENCE:
        if key in row:
            value = row[key]
            values = value if isinstance(value, list) else [value]
            if not all(isinstance(item, str) for item in values):
                raise ValueError(f"{key} must be text or a list of strings")
            packet[key] = value
    return packet


def private_location(path, *, existing=False):
    if os.name != "posix":
        raise ValueError("Private studies require POSIX file permissions")
    parent = path.parent.lstat()
    if (not stat.S_ISDIR(parent.st_mode) or parent.st_uid != os.geteuid()
            or parent.st_mode & 0o077):
        raise ValueError("Use a private study directory owned by you (mode 0700)")
    if existing:
        info = path.lstat()
        if (not stat.S_ISREG(info.st_mode) or info.st_uid != os.geteuid()
                or info.st_mode & 0o077 or info.st_nlink != 1):
            raise ValueError("Expected your own private regular database (mode 0600)")


def create_private(path):
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0)
    return os.open(path, flags, 0o600)


def write_private(path, rows):
    private_location(path)
    descriptor = create_private(path)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as stream:
            for row in rows:
                stream.write(encode(row) + "\n")
    except BaseException:
        path.unlink()
        raise


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def order(rows, basis, rng):
    """Uniform among remaining records, or among remaining topics then records."""
    buckets = {}
    for row in rows:
        key = row["topic"] if basis == "topic" else "*"
        buckets.setdefault(key, []).append(row)
    for bucket in buckets.values():
        rng.shuffle(bucket)
    result = []
    while buckets:
        key = rng.choice(list(buckets))
        result.append(buckets[key].pop())
        if not buckets[key]:
            del buckets[key]
    return result


def pair(rows, mode, basis, size, shared, rng):
    if mode == "shuffle":
        return [order(rows, basis, rng) for _ in NAMES]
    if mode != "overlap":
        shared = 0
    if not (0 <= shared < size) or size < 2 or 2 * size - shared > len(rows):
        raise ValueError("Invalid size/overlap or insufficient distinct records")
    # Randomly interleave allocation to avoid always giving one person the first topics.
    for _ in range(500):
        deck = order(rows, basis, rng)
        common = deck[:shared]
        hands = [list(common), list(common)]
        slots = [0, 1] * (size - shared)
        rng.shuffle(slots)
        for i, row in zip(slots, deck[shared:]):
            hands[i].append(row)
        if all(len({r['domain'] for r in hand}) == 2 for hand in hands):
            return [order(hand, basis, rng) for hand in hands]
    raise ValueError("No mixed pair found. Check domain counts and size.")


def record(db, run, event, payload):
    now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="microseconds")
    db.execute("INSERT INTO history(run,utc,event,data) VALUES(?,?,?,?)",
               (run, now, event, encode(payload)))


def log(db, run=None):
    query = "SELECT * FROM history"
    if run is not None:
        query += " WHERE run=?"
    for seq, key, utc, event, data in db.execute(query+" ORDER BY seq", () if run is None else (run,)):
        yield dict(seq=seq, run=key, utc=utc, event=event, data=json.loads(data))


def init(db, args):
    rows = json.loads(Path(args.pool).read_text(encoding="utf-8"))
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected a nonempty array of records")
    for row in rows:
        participant_record(row)
    if len(set(r["id"] for r in rows)) != len(rows):
        raise ValueError("Duplicate record IDs")
    if {r["domain"] for r in rows} != {"work", "private"} or args.repeat < 1:
        raise ValueError("Need work and private records and a positive repeat count")
    db.execute("CREATE TABLE history(seq INTEGER PRIMARY KEY, run TEXT, utc TEXT, event TEXT, data TEXT)")
    for op in ("UPDATE", "DELETE"):
        db.execute(f"CREATE TRIGGER forbid_{op} BEFORE {op} ON history BEGIN SELECT RAISE(ABORT,'append only'); END")
    seed = args.seed if args.seed is not None else os.urandom(16).hex()
    rng = random.Random(seed)
    spec = dict(seed=seed, python=sys.version, rows=rows, version=1,
                code=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                repeat=args.repeat, size=args.size, shared=args.shared, start=args.start)
    record(db, "", "pool", spec)
    tasks = [(mode, basis, i) for mode in args.mode for basis in args.basis
             for i in range(1, args.repeat + 1)]
    rng.shuffle(tasks)
    runs = []
    for mode, basis, i in tasks:
        size = args.start if mode == "progressive" else args.size
        hands = pair(rows, mode, basis, size, args.shared, rng)
        for name, hand in zip(NAMES, hands):
            key = os.urandom(10).hex()
            info = dict(mode=mode, basis=basis, repeat=i, member=name,
                        ids=[r["id"] for r in hand], stream=rng.getrandbits(128))
            record(db, key, "assigned", info)
            runs.append([key, name, mode, basis, i])
    return runs


def access(db, args):
    events = list(log(db, args.run))
    if not events or events[0]["event"] != "assigned":
        raise ValueError("Unknown run")
    spec = events[0]["data"]
    rows = next(log(db, ""))["data"]["rows"]
    lookup = {r["id"]:r for r in rows}
    seen = [i for e in events if e["event"] in ("open","more") for i in e["data"]["ids"]]
    action = args.action
    if any(e["event"] == "answer" for e in events) and action != "review":
        raise ValueError("Answer already stored")
    if action == "answer" or action == "review":
        if not seen or (action == "review" and not any(e["event"]=="answer" for e in events)):
            raise ValueError("Missing previous step")
        text = sys.stdin.read().strip()
        if not text or not set(args.used).issubset(seen):
            raise ValueError("Empty response or unseen reference")
        record(db,args.run,action,dict(text=text,used=args.used))
        return ["saved"]
    if action == "open":
        if seen:
            raise ValueError("Already opened, use replay")
        ids = spec["ids"]
    elif action == "more":
        if not seen or spec["mode"] != "progressive" or args.count < 1:
            raise ValueError("Need an open progressive run and positive count")
        available = [r for r in rows if r["id"] not in seen and
                     (not args.topic or r["topic"] == args.topic)]
        if len(available) < args.count:
            record(db,args.run,"shortage",dict(topic=args.topic,count=args.count,available=len(available)))
            return ["Insufficient records",len(available)]
        rng = random.Random(str(spec["stream"])+":"+str(len(seen)))
        ids = [r["id"] for r in order(available,spec["basis"],rng)[:args.count]]
    elif action == "replay":
        ids = seen
    else:
        ids = args.ids
        if not ids or not set(ids).issubset(seen):
            raise ValueError("Only visible IDs may be inspected")
    record(db,args.run,action,dict(ids=ids,topic=getattr(args,"topic",None)))
    return [participant_record(lookup[i]) for i in ids]


def main(argv):
    cli = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    cli.add_argument("database", type=Path)
    sub = cli.add_subparsers(dest="action",required=True)
    p = sub.add_parser("init")
    p.add_argument("pool")
    p.add_argument("--out", type=Path, help="new private assignments file (otherwise a coordinator pipe)")
    p.add_argument("--seed")
    p.add_argument("--mode",choices=MODES,nargs="+",default=MODES)
    p.add_argument("--basis",choices=BASES,nargs="+",default=BASES)
    for key, default in dict(repeat=3,size=100,shared=30,start=10).items():
        p.add_argument("--"+key,type=int,default=default)
    sub.add_parser("history").add_argument("--out", type=Path, required=True,
                                           help="new private JSONL file containing the entire study")
    for action in ("open","more","replay","inspect","answer","review"):
        p = sub.add_parser(action)
        p.add_argument("run")
        if action == "more":
            p.add_argument("--topic")
            p.add_argument("--count",type=int,default=5)
        if action == "inspect":
            p.add_argument("ids",nargs="+")
        if action in ("answer","review"):
            p.add_argument("--used",nargs="*",default=[])
    args = cli.parse_args(argv)
    try:
        run_study(args)
    except (OSError, sqlite3.Error, ValueError, KeyError) as error:
        cli.error(str(error))


def run_study(args):
    path = args.database
    new = args.action == "init"
    out = getattr(args, "out", None)
    private_location(path, existing=not new)
    if out is None:
        mode = os.fstat(sys.stdout.fileno()).st_mode
        if stat.S_ISREG(mode) or (new and not stat.S_ISFIFO(mode)):
            raise ValueError("Use init --out or a private coordinator pipe. No file redirection.")
    if new:
        os.close(create_private(path))
    db = None
    exported = False
    try:
        db = sqlite3.connect(path,timeout=30)
        db.execute("BEGIN IMMEDIATE")
        if new:
            result = init(db,args)
        elif args.action == "history":
            result = log(db)
        else:
            result = access(db,args)
        if out is not None:
            write_private(out, result)
            exported = True
        db.commit()
    except BaseException:
        if db is not None:
            db.rollback()
        if exported:
            out.unlink()
        if new:
            path.unlink()
        raise
    finally:
        if db is not None:
            db.close()
    if out is None:
        for item in result:
            print(encode(item))
