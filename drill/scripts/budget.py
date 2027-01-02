"""Limits shared by preview, scheduling, and host requests."""
import json
import sys

DEFAULTS = dict(language="de", backend="handoff", helpers=0, review=False,
                opening=1, web=False, lab=True, model="", instructions="",
                max_minutes=60, max_web=30, max_attempts=24, closing_effort="medium")
ROLES = ("F", "K", "A", "H1", "H2", "P", "L")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def string(v, label="text"):
    require(isinstance(v, str) and v.strip(), "Missing " + label)
    return v


def validate(data):
    require(isinstance(data, dict), "Expected an object")
    require(not set(data) - set(DEFAULTS) - {"question"}, "Unknown setting")
    c = {**DEFAULTS, **data}
    string(c.get("question"), "question")
    for key, v in DEFAULTS.items():
        require(type(c[key]) is type(v), "Invalid type: " + key)
    require(c["backend"] in ("hosted", "handoff"), "Unknown runtime")
    require(c["language"] in ("de", "en"), "Unsupported language")
    require(c["opening"] in (0, 1) and 0 <= c["helpers"] <= 2, "Outside round limits")
    require(not c["review"] or c["helpers"], "Review needs helpers")
    require(c["max_web"] >= 0 and c["max_minutes"] > 0, "Invalid resource limit")
    require(c["max_attempts"] >= 10 + c["opening"], "Reserve both flights and core roles")
    require(c["closing_effort"] in ("medium", "high", "low"), "Invalid closing effort")
    return c


def preview(c):
    core = 10 + c["opening"]
    extra = (6 if c["helpers"] == 2 else 4 + int(c["review"])) if c["helpers"] else 0
    return dict(settings=c, regular_core=core,
                regular_max=min(c["max_attempts"], core+extra+int(c["review"])),
                max_sessions=4+c["helpers"]+int(c["review"]),
                start=False)


if __name__ == "__main__":
    try:
        print(json.dumps(preview(validate(json.load(sys.stdin))), ensure_ascii=False))
    except ValueError as exc:
        print(exc, file=sys.stderr)
        sys.exit(1)
