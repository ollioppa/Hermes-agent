"""Local draws and optional historical studies. Standard library, no network."""

import argparse
import datetime
import json
from pathlib import Path
import math
import random
import sys
import time
import unicodedata
import zoneinfo

WORDS = """
accordion aftertaste algae anvil archipelago archive ash avalanche axle
ballast bellows birch border braid brass buckle buoy canal canyon caramel
cartilage chalk chorus cicada clay clockwork cloud comet compass coral
counterweight courtyard current dew dialect domino dune dusk echo eclipse
embroidery feather ferry fingerprint firefly flute fog footprint fossil
frost glass grain gravity harbour hinge horizon ink island jellyfish kettle
knot lagoon lantern lattice lavender lightning limestone loom magnet map
marble mask membrane mineral mirror moss moth needle nest octave orbit
orchard paper pearl pendulum pepper pollen prism pulse quartz rain reef
ripple river rope rust salt sand seam shadow shell silk slate smoke snow
soil spiral sponge spring stair star steam stone string sundial tide timber
tunnel twilight valley velvet violin volcano wax wheel whisper willow wind
""".split()
PLACES = (
    "Africa/Accra", "Africa/Lagos", "America/Lima", "America/Toronto",
    "Antarctica/McMurdo", "Asia/Kathmandu", "Australia/Darwin",
    "Europe/Lisbon", "Indian/Maldives", "Pacific/Fiji",
)
SOURCES = ("place", "word", "symbol", "color", "date", "number", "unit")
DE_SOURCES = ("ort", "wort", "symbol", "farbe", "datum", "zahl", "einheit")


def places():
    try:
        names = sorted(name for name in zoneinfo.available_timezones()
                       if "/" in name and not name.startswith(("Etc/", "SystemV/")))
    except (OSError, ImportError, ValueError):
        names = []
    return names or PLACES


def symbol(rng):
    # Rejection sampling avoids building a Unicode catalogue on every draw.
    while True:
        char = chr(rng.randrange(0x110000))
        if unicodedata.category(char) == "So" and unicodedata.name(char, ""):
            return f"U+{ord(char):04X} {unicodedata.name(char)}"


def source_name(source, lang):
    index = (SOURCES if source in SOURCES else DE_SOURCES).index(source)
    return (DE_SOURCES if lang == "de" else SOURCES)[index]


def value(source, rng):
    source = source_name(source, "en")
    if source == "place":
        return rng.choice(places())
    if source == "word":
        return rng.choice(WORDS)
    if source == "symbol":
        return symbol(rng)
    if source == "color":
        return f"#{rng.randrange(1 << 24):06X}"
    if source == "date":
        return datetime.date.fromordinal(rng.randint(1, datetime.date.max.toordinal())).isoformat()
    if source == "number":
        return str(rng.randint(-1_000_000, 1_000_000))
    if source == "unit":
        unit = rng.choice("m s kg K Hz N W Pa J mol V cd rad lx C A".split())
        return f"{rng.randint(1, 999)}e{rng.randint(-12, 12):+d} {unit}"
    raise ValueError(f"Unknown source: {source}")


def handoff():
    """Render the common participant text without host instructions or routing data."""
    source = (Path(__file__).resolve().parents[1] / "SKILL.md").read_text(encoding="utf-8")
    begin, end = "<!-- BEGIN INVITATION -->", "<!-- END INVITATION -->"
    if source.count(begin) != 1 or source.count(end) != 1:
        raise ValueError("Expected a single marked invitation in SKILL.md")
    invitation, marker, _ = source.partition(begin)[2].partition(end)
    if not marker or not invitation.strip():
        raise ValueError("Invalid invitation in SKILL.md")
    return "You are a participant. Explore directly. Do not recruit others.\n\n" + invitation.strip()


def delivery(line):
    return f"Ignore the following line.\n{line}"


def run(args, rng, sleep=time.sleep):
    if args.action == "encounter":
        if rng.randrange(3):
            return None
        if args.within:
            sleep(rng.random() * args.within)
    source = args.source or rng.choice(SOURCES)
    if getattr(args, "lang", None):
        source = source_name(source, args.lang)
    return f"{source} · {value(source, rng)}"


DEFAULT_NAMES = ("p1", "p2")
COPY_NAME = "CONTROL_C"


def partition(names, pool, size, rng):
    """Sample disjoint one-based positions without seeing the underlying records."""
    positions = rng.sample(range(1, pool + 1), len(names) * size)
    return {name: positions[i * size:(i + 1) * size] for i, name in enumerate(names)}


def events(args, rng):
    """Plan a separate opportunity for each explorer, then clone only a requested match."""
    hits = []
    for name in args.members:
        if not args.guaranteed and rng.randrange(3):
            continue
        after = rng.random() * args.within
        source = source_name(rng.choice(SOURCES), getattr(args, "lang", None))
        line = f"{source} · {value(source, rng)}"
        event = {"to": name, "after": after, "line": line, "delivery": delivery(line)}
        hits.append(event)
        if name == args.match:
            hits.append(dict(event, to=COPY_NAME))
    return sorted(hits, key=lambda event: event["after"])


def emit_team(args, rng, clock=time.monotonic, sleep=time.sleep):
    start = clock()
    for event in events(args, rng):
        if not args.plan:
            delay = start + event["after"] - clock()
            if delay > 0:
                sleep(delay)
        print(json.dumps(event, ensure_ascii=False), flush=True)


def arguments():
    parser = argparse.ArgumentParser(description=__doc__, epilog="For mixed record experiments: chance.py study --help", allow_abbrev=False)
    # Version 2 also accepted options before the command.
    parser.add_argument("--seed", help=argparse.SUPPRESS)
    parser.add_argument("--source", choices=SOURCES + DE_SOURCES, metavar="SOURCE", help=argparse.SUPPRESS)
    parser.add_argument("--within", type=float, help=argparse.SUPPRESS)
    actions = parser.add_subparsers(dest="action", required=True)

    def action(name, description):
        cmd = actions.add_parser(name, help=description, allow_abbrev=False)
        cmd.add_argument("--seed", default=argparse.SUPPRESS, help="repeat a demo on the same runtime and source data")
        return cmd

    actions.add_parser("handoff", help="print the neutral opening without a draw", allow_abbrev=False)
    draw = action("draw", "print one two-line impulse")
    draw.add_argument("--source", choices=SOURCES + DE_SOURCES, metavar="SOURCE", default=argparse.SUPPRESS,
                      help="choose from " + ", ".join(SOURCES))
    encounter = action("encounter", "one opportunity with a one-in-three chance")
    team = action("team", "emit timed JSON lines for the host to route privately")
    team.add_argument("--guaranteed", action="store_true", help="draw once for every member")
    team.add_argument("--match", metavar="MEMBER", help="mirror one private key as CONTROL_C")
    team.add_argument("--plan", action="store_true", help="print scheduled hits immediately")
    sample = action("sample", "return disjoint record positions, starting at 1")
    sample.add_argument("--pool", required=True, type=int, help="number of eligible records")
    sample.add_argument("--size", required=True, type=int, help="records per member")
    for cmd in (draw, encounter, team):
        cmd.add_argument("--lang", choices=("en", "de"), help="language for the source label")
    for cmd in (team, sample):
        cmd.add_argument("--members", nargs="+", default=DEFAULT_NAMES,
                         help="unique private keys (default p1 p2)")
    for cmd in (encounter, team):
        cmd.add_argument("--within", type=float, default=argparse.SUPPRESS,
                         required=cmd is team, metavar="SECONDS",
                         help="available delivery window, up to 3600 seconds")

    args = parser.parse_args()
    if args.source is not None and args.action != "draw":
        parser.error("--source is only available for draw")
    if args.within is not None:
        if args.action not in ("encounter", "team"):
            parser.error("--within requires encounter or team")
        if not math.isfinite(args.within) or not 0 < args.within <= 3600:
            parser.error("--within must be in (0, 3600] seconds")
    if args.action in ("team", "sample"):
        seen = {COPY_NAME.casefold()}
        for name in args.members:
            if not name.strip() or name.strip() != name or not name.isprintable():
                parser.error("use printable, nonempty member names without surrounding whitespace")
            if name.casefold() in seen:
                parser.error("members must be distinct and CONTROL_C is reserved")
            seen.add(name.casefold())
    if args.action == "team" and args.match is not None and args.match not in args.members:
        parser.error("--match must name one of the members exactly")
    if args.action == "sample":
        if args.size <= 0 or args.pool <= 0 or args.pool > sys.maxsize:
            parser.error("supply a positive pool and size within the platform range")
        if args.size * len(args.members) > args.pool:
            parser.error("too few records for disjoint samples, reduce --size or member count")
    return args


def main():
    if sys.argv[1:2] == ["study"]:
        from study import main as study_main
        study_main(sys.argv[2:])
        return
    args = arguments()
    if args.action == "handoff":
        try:
            print(handoff())
        except (OSError, ValueError) as error:
            sys.exit(f"Cannot load invitation: {error}")
        return
    rng = random.SystemRandom() if args.seed is None else random.Random(args.seed)
    if args.action == "sample":
        print(json.dumps(partition(args.members, args.pool, args.size, rng), ensure_ascii=False))
    elif args.action == "team":
        emit_team(args, rng)
    else:
        line = run(args, rng)
        if line is not None:
            print(delivery(line), flush=True)


if __name__ == "__main__":
    main()
