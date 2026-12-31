"""Resolve host controls. No model calls, session access, storage or launches."""
import argparse
import json
from pathlib import Path
import re
import sys

# A scope is an outer limit. Keep the invitation, routing and timing separate.
LEVELS = {
    1: ("Check", "Check only the stated claim.", "mirror", 1),
    2: ("Go deeper", "Keep the question. Explore any explanation.", "mirror", 2),
    3: ("Explore", "Reframe the question within the topic. Keep the goal.", "next", 3),
    4: ("Detours", "You can change subjects. Return to the goal after a detour.", "next", 3),
    5: ("Free flight", "", "mirror", 0),
}
DE_LABELS = {
    1: ("Prüfen", "Prüfe nur die vorgelegte Aussage."),
    2: ("Vertiefen", "Die Frage bleibt fest. Erklärungen sind frei."),
    3: ("Erkunden", "Du darfst die Frage im Thema neu fassen. Das Ziel bleibt."),
    4: ("Umwege", "Du darfst das Thema wechseln. Kehre nach einem Umweg zum Ziel zurück."),
    5: ("Freiflug", ""),
}
EN_NUMBERS = "zero one two three four five six seven eight nine ten".split()
NUMBERS = "null eine zwei drei vier fünf sechs sieben acht neun zehn".split()
CANCEL = {"abbrechen", "abbruch", "stopp", "stop", "cancel"}
DEFAULT = {"standard", "default"}


def normalize(value):
    return " ".join(value.casefold().strip().rstrip(".").replace(",", " ").split())


def tokens(text):
    """Read only host-separated settings. Unknown or conflicting text needs clarification."""
    text = re.sub(r"\b(?:max|maximum) altitude\b", "h5", text)
    text = re.sub(r"\b(?:altitude|height) (\d+)\b", r"h\1", text)
    text = re.sub(r"\brange (\d+)\b", r"r\1", text)
    text = re.sub(r"\bno (?:returns|rounds)\b", "r0", text)
    for number, word in enumerate(EN_NUMBERS):
        text = re.sub(rf"\b(?:but )?(?:only |up to )?(?:{word}|{number}) (?:rounds?|returns?)\b",
                      f"r{number}", text)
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


def resolve(command, answer=None, *, phase=None, feedback=None, returns=None, lang=None):
    """Parse the routing clause only. The caller retains the original aim and any limits."""
    text = normalize(command)
    prefix = re.match(r"^[/\$]free-flight(?: |$)", text)
    if prefix:
        text = text[prefix.end():]
    start = re.match(r"^(fly free(?: together)?|flieg(?:e|t)? frei)(?: |$)", text)
    if lang is None:
        lang = "de" if (start and start[1].startswith("flieg")) or "mit auswahl" in text else "en"
    if lang not in ("en", "de"):
        raise ValueError("Unsupported language")
    if start:
        text = text[start.end():]
    menu = bool(re.search(r"\b(?:with settings|mit auswahl)\b", text))
    text = re.sub(r"\b(?:with settings|mit auswahl)\b", "", text).strip()
    if not (prefix or start or text):
        raise ValueError("Missing controls")
    if answer is not None and not menu:
        raise ValueError("No selection pending")
    reply = normalize(answer) if answer is not None else ""
    if reply in CANCEL or text in CANCEL:
        return {"status": "cancel"}
    team = bool(start and start[1] in ("fly free together", "fliegt frei"))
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
        return {"status": "pending", "team": team, "lang": lang, "missing": missing,
                "height": values.get("h"), "reach": values.get("r")}
    height, reach = values.get("h", 5), values.get("r", 5)
    label, scope, mode, check = LEVELS[height]
    if lang == "de":
        label, scope = DE_LABELS[height]
    if phase is None:
        phase = 0 if check == 2 and reach == 0 else check
    if feedback is None:
        feedback = mode
    if type(phase) is not int or phase not in range(4) or feedback not in ("next", "mirror"):
        raise ValueError("Invalid method or feedback")
    if phase == 2 and not reach:
        raise ValueError("Explicit Phase 2 needs a return")
    return dict(status="ready", team=team, lang=lang, height=height, reach=reach, label=label,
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
    # Older saved configurations used German and have no language field.
    cue = "What next?" if config.get("lang") == "en" else "und jetzt?"
    return {"status": "return", "message": text if config["feedback"] == "mirror" else cue}


def inline_view(lang="en"):
    """Return the same two sliders for hosts that accept only an HTML fragment."""
    page = Path(__file__).resolve().parents[1] / "references" / "controls.html"
    source = page.read_text(encoding="utf-8")
    panel = source.split("<!-- BEGIN CONTROLS -->", 1)[1].split("<!-- END CONTROLS -->", 1)[0].strip()
    if lang == "de":
        return panel.replace('id="ff-controls" lang="en"', 'id="ff-controls" lang="de"', 1)
    return panel


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("command", nargs="?", help="Routing clause only, e.g. 'Fly free together H3 R7'")
    parser.add_argument("--lang", choices=("en", "de"), help="Override the command language")
    parser.add_argument("--inline", action="store_true", help="Print the slider panel")
    parser.add_argument("--answer", help="Settings reply, Default or Cancel")
    parser.add_argument("--feedback", choices=["mirror", "next"])
    parser.add_argument("--phase", type=int, choices=range(4))
    parser.add_argument("--returns", type=int, help="Explicit legacy limit outside the slider")
    parser.add_argument("--resume", action="store_true", help="Read private host state as JSON on stdin")
    args = vars(parser.parse_args())
    resume = args.pop("resume")
    if args.pop("inline"):
        lang = args.pop("lang")
        if resume or any(v is not None for v in args.values()):
            parser.error("--inline only accepts --lang")
        print(inline_view(lang or "en"))
        return 0
    if args["command"] is None:
        parser.error("Provide a command or --inline")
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
