"""Enforce scoped capabilities independently of prompt text and transcript roles."""
import argparse
import json
from pathlib import Path
import shlex
import sys


DENIED = "Tool unavailable in this flight."
MAX_INPUT = 1024 * 1024


def unique_fields(pairs):
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError("Ambiguous hook event")
    return fields


def text(value):
    return isinstance(value, str) and bool(value.strip())


def plain_task(task):
    return (isinstance(task, dict) and set(task) <= {"goal", "context"}
            and text(task.get("goal"))
            and ("context" not in task or isinstance(task["context"], str)))


def delegation(event):
    """Only native text delegation in a dedicated depth-one coordinator profile."""
    if (not isinstance(event, dict) or event.get("hook_event_name") != "pre_tool_call"
            or event.get("tool_name") != "delegate_task"):
        return False
    data = event.get("tool_input")
    if not isinstance(data, dict):
        return False
    if set(data) == {"action", "subagent_id", "message"}:
        return (data["action"] == "continue" and text(data["subagent_id"])
                and text(data["message"]))
    if set(data) == {"tasks"}:
        tasks = data["tasks"]
        return isinstance(tasks, list) and bool(tasks) and all(plain_task(t) for t in tasks)
    return plain_task(data)


def capabilities(offline, no_lab):
    return ([] if offline else ["web_search", "web_open"]) + ([] if no_lab else ["python"])


def permitted(event, args):
    kind = "PreToolUse" if args.codex else "pre_tool_call"
    if not isinstance(event, dict) or event.get("hook_event_name") != kind:
        return False
    prefixes = ["mcp__flight__"] if args.codex else ["mcp__flight__", "mcp_flight_"]
    names = [p + n for p in prefixes for n in capabilities(args.offline, args.no_lab)]
    if event.get("tool_name") in names:
        return True
    return args.coordinator and delegation(event)


def configuration(coordinator, codex, offline=False, no_lab=False):
    """Print a profile fragment for review. Never edit a live profile."""
    script = Path(__file__).resolve()
    command = [sys.executable, "-I", "-B", "-S", str(script)]
    if offline:
        command.append("--offline")
    if no_lab:
        command.append("--no-lab")
    if codex:
        hook = {"type": "command", "command": shlex.join(command + ["--codex"])}
        return json.dumps({"hooks": {"PreToolUse": [{"hooks": [hook]}]}}, indent=2)
    if coordinator:
        command.append("--coordinator")
    template = script.parents[1] / "references" / "flight-guard.yaml"
    return template.read_text(encoding="utf-8").replace(
        "__GUARD_COMMAND__", json.dumps(shlex.join(command)))


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--coordinator", action="store_true", help="Hermes delegation only")
    mode.add_argument("--codex", action="store_true", help="Codex PreToolUse worker")
    parser.add_argument("--config", action="store_true", help="print a configuration fragment")
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--no-lab", action="store_true")
    args = parser.parse_args()
    if args.config:
        print(configuration(args.coordinator, args.codex, args.offline, args.no_lab))
        return 0
    try:
        data = sys.stdin.buffer.read(MAX_INPUT + 1)
        if len(data) <= MAX_INPUT and permitted(json.loads(data, object_pairs_hook=unique_fields), args):
            print("{}")
            return 0
    except (ValueError, RecursionError, OSError):
        pass
    if args.codex:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                         "permissionDecision": "deny", "permissionDecisionReason": DENIED}}))
        return 0
    print(json.dumps({"action": "block", "message": DENIED}))
    return 2


if __name__ == "__main__":
    sys.exit(main())
