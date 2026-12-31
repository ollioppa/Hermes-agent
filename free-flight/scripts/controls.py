"""Resolve host controls. No model calls, session access, storage or launches."""
import argparse
import json
from pathlib import Path
import re
import sys

# A scope is an outer limit. Keep the invitation, routing and timing separate.
LEVELS = {
    1: ("Prüfen", "Prüfe nur die vorgelegte Aussage.", "mirror", 1),
    2: ("Vertiefen", "Die Frage bleibt fest. Erklärungen sind frei.", "mirror", 2),
    3: ("Erkunden", "Du darfst die Frage im Thema neu fassen. Das Ziel bleibt.", "next", 3),
    4: ("Umwege", "Du darfst das Thema wechseln. Kehre nach einem Umweg zum Ziel zurück.", "next", 3),
    5: ("Freiflug", "", "mirror", 0),
}
NUMBERS = "null eine zwei drei vier fünf sechs sieben acht neun zehn".split()
CANCEL = {"abbrechen", "abbruch", "stopp", "stop", "cancel"}
DEFAULT = {"standard", "default"}


def normalize(value):
    return " ".join(value.casefold().strip().rstrip(".").replace(",", " ").split())


def tokens(text):
    """Read only host-separated settings. Unknown or conflicting text needs clarification."""
    text = text.replace("maximale höhe", "h5").replace("maximale flughöhe", "h5")
    text = re.sub(r"\b(?:flughöhe|höhe) (\d+)\b", r"h\1", text)
    text = re.sub(r"\breichweite (\d+)\b", r"r\1", text)
    text = text.replace("keine rückgaben", "r0")
    for number, word in enumerate(NUMBERS):
        text = re.sub(rf"\b(?:aber )?(?:nur |bis zu )?(?:{word}|{number}) (?:runden?|rückgaben?)\b",
                      f"r{number}", text)
    for token in text.split():
        if not re.fullmatch(r"h[1-5]|r(?:[0-9]|10)", token):
            raise ValueError("Expected H1–H5 or R0–R10")
        yield token[0], int(token[1:])


def resolve(command, answer=None, *, phase=None, feedback=None, returns=None):
    """Parse the routing clause only. The caller retains the original aim and any limits."""
    text = normalize(command)
    slash = text == "/free-flight" or text.startswith("/free-flight ")
    if slash:
        text = text[len("/free-flight"):].strip()
    start = re.match(r"^(flieg(?:e|t)? frei|fly free)(?: |$)", text)
    if start:
        text = text[start.end():]
    menu = bool(re.search(r"\bmit auswahl\b", text))
    text = re.sub(r"\bmit auswahl\b", "", text).strip()
    if not (slash or start or text):
        raise ValueError("Missing controls")
    if answer is not None and not menu:
        raise ValueError("No selection pending")
    reply = normalize(answer) if answer is not None else ""
    if reply in CANCEL or text in CANCEL:
        return {"status": "cancel"}
    team = bool(start and start[1] == "fliegt frei")
    values = {}
    if returns is not None:
        if type(returns) is not int or returns < 0:
            raise ValueError("Invalid explicit return limit")
        values["r"] = returns
    standard = reply in DEFAULT or text in DEFAULT
    for part in (text, reply):
        if part in DEFAULT:
            continue
        for key, value in tokens(part):
            if key in values and values[key] != value:
                raise ValueError("Conflicting " + key.upper() + " settings")
            values[key] = value
    missing = [key.upper() for key in ("h", "r") if key not in values]
    if menu and missing and not standard:
        return {"status": "pending", "team": team, "missing": missing,
                "height": values.get("h"), "reach": values.get("r")}
    height, reach = values.get("h", 5), values.get("r", 5)
    label, scope, mode, check = LEVELS[height]
    if phase is None:
        phase = 0 if check == 2 and reach == 0 else check
    if feedback is None:
        feedback = mode
    if type(phase) is not int or phase not in range(4) or feedback not in ("next", "mirror"):
        raise ValueError("Invalid method or feedback")
    if phase == 2 and not reach:
        raise ValueError("Explicit Phase 2 needs a return")
    return dict(status="ready", team=team, height=height, reach=reach, label=label,
                scope=scope, feedback=feedback, phase=phase)


def advance(config, state):
    """Propose one return. Only the trusted host records a successful delivery."""
    if config["status"] != "ready":
        raise ValueError("No active settings")
    session, used, text = (state.get(k) for k in ("session", "used", "text"))
    if (not isinstance(session, str) or not session.strip() or session != state.get("author")
            or type(used) is not int or not 0 <= used < config["reach"]
            or state.get("complete") is not True or state.get("stopped") is not False
            or not isinstance(text, str) or not text.strip()):
        return {"status": "stop"}
    return {"status": "return", "message": text if config["feedback"] == "mirror" else "und jetzt?"}


def inline_view():
    """Return the same two sliders for hosts that accept only an HTML fragment."""
    page = Path(__file__).resolve().parents[1] / "references" / "controls.html"
    source = page.read_text(encoding="utf-8")
    return source.split("<!-- BEGIN CONTROLS -->", 1)[1].split("<!-- END CONTROLS -->", 1)[0].strip()


def main():
    if sys.argv[1:] == ["--inline"]:
        print(inline_view())
        return 0
    parser = argparse.ArgumentParser(description=__doc__, epilog="Use --inline alone to print the slider panel.")
    parser.add_argument("command", help="Routing clause only, e.g. 'Fliegt frei H3 R7'")
    parser.add_argument("--answer", help="Selection reply, Standard or Abbrechen")
    parser.add_argument("--feedback", choices=["mirror", "next"])
    parser.add_argument("--phase", type=int, choices=range(4))
    parser.add_argument("--returns", type=int, help="Explicit legacy limit outside the slider")
    parser.add_argument("--resume", action="store_true", help="Read private host state as JSON on stdin")
    args = vars(parser.parse_args())
    resume = args.pop("resume")
    try:
        result = resolve(**args)
        if resume:
            state = json.load(sys.stdin)
            if not isinstance(state, dict):
                raise ValueError("Expected an object")
            result = advance(result, state)
    except ValueError as exc:
        print(json.dumps({"status": "invalid", "error": str(exc)}))
        return 1
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
