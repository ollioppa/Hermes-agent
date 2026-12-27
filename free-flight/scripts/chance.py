"""One optional encounter. Standard library only, no network or saved state."""

import argparse
import datetime
import math
import random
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
SOURCES = ("ort", "wort", "symbol", "farbe", "datum", "zahl", "einheit")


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


def value(source, rng):
    if source == "ort":
        return rng.choice(places())
    if source == "wort":
        return rng.choice(WORDS)
    if source == "symbol":
        return symbol(rng)
    if source == "farbe":
        return f"#{rng.randrange(1 << 24):06X}"
    if source == "datum":
        return datetime.date.fromordinal(rng.randint(1, datetime.date.max.toordinal())).isoformat()
    if source == "zahl":
        return str(rng.randint(-1_000_000, 1_000_000))
    if source == "einheit":
        unit = rng.choice("m s kg K Hz N W Pa J mol V cd rad lx C A".split())
        return f"{rng.randint(1, 999)}e{rng.randint(-12, 12):+d} {unit}"
    raise ValueError(f"Unknown source: {source}")


def run(args, rng, sleep=time.sleep):
    if args.action == "encounter":
        if rng.randrange(3):
            return None
        if args.within:
            sleep(rng.random() * args.within)
    source = args.source or rng.choice(SOURCES)
    return f"{source} · {value(source, rng)}"


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("action", choices=("draw", "encounter"),
                        help="draw always emits a line, encounter does so with probability 1/3")
    parser.add_argument("--source", choices=SOURCES, help="choose a source for an intentional draw")
    parser.add_argument("--within", type=float, metavar="SECONDS",
                        help="delay a hit randomly inside a host-provided encounter window")
    parser.add_argument("--seed", help="repeat an experiment on the same runtime and data")
    args = parser.parse_args()
    if args.source and args.action != "draw":
        parser.error("--source is only available for draw")
    if args.within is not None:
        if args.action != "encounter" or not math.isfinite(args.within) or not 0 < args.within <= 3600:
            parser.error("--within requires encounter and a window in (0, 3600] seconds")
    rng = random.SystemRandom() if args.seed is None else random.Random(args.seed)
    line = run(args, rng)
    if line is not None:
        print(line, flush=True)


if __name__ == "__main__":
    main()
