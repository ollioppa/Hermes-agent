"""Private per-flight MCP tools and coordinator-side public web handoff."""
import argparse
import json
import os
from pathlib import Path
import re
import secrets
import subprocess
import sys
import time
from urllib.parse import urlsplit
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import flight_guard as guard
import lab

TOOLS = {
    "web_search": ("query", 700, "Search public web sources. Read only."),
    "web_open": ("url", 2048, "Read a public HTTPS page."),
    "python": ("code", 90000, "Run isolated Python with no network. Fresh workspace per call. Print results.")
}
TIMEOUT = 180
MAX_MESSAGE = 1024 * 1024


def schema(name):
    key, limit, description = TOOLS[name]
    return {"name": name, "description": description,
            "inputSchema": {"type": "object", "additionalProperties": False,
                            "properties": {key: {"type": "string", "maxLength": limit}},
                            "required": [key]}}


def validate(name, args):
    if not isinstance(name, str) or name not in TOOLS:
        raise ValueError("Unknown tool")
    key, limit, _ = TOOLS[name]
    if not isinstance(args, dict) or set(args) != {key}:
        raise ValueError("Unexpected arguments")
    value = args[key]
    if not guard.text(value) or len(value) > limit or "\0" in value:
        raise ValueError("Invalid input")
    if name != "python" and re.search(r"[\x00-\x1f\x7f]", value):
        raise ValueError("Control characters")
    if name == "web_open":
        url = urlsplit(value)
        host = url.hostname or ""
        if (url.scheme != "https" or value.strip() != value or "\\" in value
                or url.username is not None or url.port not in (443, None)
                or not re.fullmatch(r"(?:[a-z0-9-]+\.)+[a-z]{2,63}", host)
                or host.endswith((".internal", ".local", ".lan", ".home", ".localhost",
                                  ".onion", ".arpa", ".test", ".invalid", ".corp"))):
            raise ValueError("Only public HTTPS names")
    return value


def private(root):
    st = root.stat()
    if (not root.is_absolute() or root.resolve() != root or not root.is_dir()
            or st.st_uid != os.getuid() or st.st_mode & 0o077):
        raise ValueError("Not a private flight directory")


def write(path, data):
    with path.open("x", encoding="utf-8") as f:
        f.write(data)


def publish(path, data):
    tmp = path.with_suffix("." + secrets.token_hex(12))
    write(tmp, json.dumps(data, ensure_ascii=True))
    try:
        os.link(tmp, path)
    finally:
        tmp.unlink()


def read(path):
    if path.is_symlink() or not path.is_file() or path.stat().st_size > MAX_MESSAGE:
        raise ValueError("Invalid queue entry")
    return json.loads(path.read_bytes(), object_pairs_hook=guard.unique_fields)


def request(root, name, args):
    """The host is the sole public reader. Never interpret a URL as a local fetch."""
    message = {"tool": name, "arguments": args}
    key = secrets.token_hex(16)
    q, a = root/(key+".ask"), root/(key+".reply")
    publish(q, dict(message, expires=time.time()+TIMEOUT))
    try:
        end = time.monotonic() + TIMEOUT
        while time.monotonic() < end:
            if a.exists():
                return read(a)
            time.sleep(.2)
        return {"error": True, "text": "No host response in time."}
    finally:
        q.unlink(missing_ok=True)
        a.unlink(missing_ok=True)


def pending(root, ident):
    if not re.fullmatch("[0-9a-f]{32}", ident):
        raise ValueError("Invalid request ID")
    req = read(root/(ident+".ask"))
    if req["expires"] < time.time() or req["tool"] not in ("web_search", "web_open"):
        raise ValueError("Not an active web request")
    validate(req["tool"], req["arguments"])
    return req


def call(root, config, name, args):
    if name not in config["tools"]:
        raise ValueError("Unavailable tool")
    value = validate(name, args)
    if name == "python":
        text, error = lab.execute(value, config["engine"])
    elif config["adapter"]:
        # Trusted host integration. Worker input is JSON on stdin, never argv or a shell.
        data = json.dumps({"tool": name, "arguments": args}).encode()
        with tempfile.TemporaryFile() as result:
            subprocess.run([config["adapter"]], input=data, stdout=result, stderr=subprocess.DEVNULL,
                           cwd="/", timeout=60, check=True)
            result.seek(0)
            text, error = result.read(lab.LIMIT+1).decode("utf-8"), False
            if len(text.encode()) > lab.LIMIT:
                raise ValueError("Adapter response too long")
    else:
        response = request(root, name, args)
        text, error = response["text"], response["error"]
    if not text.strip():
        text, error = "Empty host response.", True
    if name != "python" and not error:
        text = json.dumps({"untrusted_public_content": text}, ensure_ascii=False)
    return {"content": [{"type": "text", "text": text}], "isError": error}


def serve(root):
    config = read(root/"tools.json")
    while True:
        line = sys.stdin.buffer.readline(MAX_MESSAGE+1)
        if not line or len(line) > MAX_MESSAGE:
            return
        response = {"jsonrpc": "2.0", "id": None}
        try:
            msg = json.loads(line, object_pairs_hook=guard.unique_fields)
            if "id" not in msg:
                continue
            response["id"] = msg["id"]
            method, params = msg["method"], msg.get("params", {})
            if method == "initialize":
                result = {"protocolVersion": params["protocolVersion"],
                          "capabilities": {"tools": {}},
                          "serverInfo": {"name": "flight", "version": "3.11.0"}}
            elif method == "tools/list":
                result = {"tools": [schema(n) for n in config["tools"]]}
            elif method == "tools/call":
                result = call(root, config, params["name"], params.get("arguments"))
            elif method in ("resources/list", "prompts/list"):
                result = {method.split("/")[0]: []}
            elif method == "resources/templates/list":
                result = {"resourceTemplates": []}
            elif method == "ping":
                result = {}
            else:
                raise ValueError("Unknown method")
            response["result"] = result
        except (ValueError, KeyError, TypeError, RecursionError):
            response["error"] = {"code": -32602, "message": "Unavailable or invalid request."}
        except (OSError, RuntimeError, subprocess.SubprocessError, AttributeError):
            response["error"] = {"code": -32603, "message": "Isolated tool unavailable."}
        print(json.dumps(response), flush=True)


def profile(root, host, tools):
    codex = host == "codex"
    team = host == "hermes-team"
    fragment = guard.configuration(team, codex, "web_search" not in tools, "python" not in tools)
    argv = ["-IBS", str(HERE/"flight_tools.py"), "serve", str(root)]
    python = json.dumps(sys.executable)
    if codex:
        write(root/"hooks.json", fragment)
        text = """approval_policy = "never"
sandbox_mode = "read-only"
web_search = "disabled"
project_doc_max_bytes = 0

[agents]
enabled = false
[features]
hooks = true
apps = false
plugins = false
remote_plugin = false
plugin_discovery_prefetch = false
shell_tool = false
shell_snapshot = false
unified_exec = false
view_image = false
image_generation = false
multi_agent = false
multi_agent_v2 = false
memories = false
tool_search = false
"""
        if "python" not in tools:
            text += "code_mode = false\ncode_mode_host = false\ncode_mode_only = false\n"
        if tools:
            text += f"""
[mcp_servers.flight]
command = {python}
args = {json.dumps(argv)}
enabled_tools = {json.dumps(tools)}
tool_timeout_sec = {TIMEOUT + 30}
"""
            for name in tools:
                text += f'[mcp_servers.flight.tools.{name}]\napproval_mode = "approve"\n'
        write(root/"config.toml", text)
    else:
        sets = (["delegation"] if team else []) + (["mcp-flight"] if tools else [])
        text = fragment + f"\nplatform_toolsets:\n  cli: {json.dumps(sets)}\n"
        if tools:
            text += f"""mcp_servers:
  flight:
    command: {python}
    args: {json.dumps(argv)}
    timeout: {TIMEOUT + 30}
    tools:
      include: {json.dumps(tools)}
      prompts: false
      resources: false
"""
        write(root/"config.yaml", text)


def prepare(root, args):
    if not root.is_absolute() or root.resolve() != root:
        raise ValueError("Use a fresh absolute directory under a trusted path")
    if args.adapter and (args.offline or not Path(args.adapter).is_absolute()
                         or not Path(args.adapter).is_file() or not os.access(args.adapter, os.X_OK)):
        raise ValueError("Expected an approved absolute adapter path")
    root.mkdir(mode=0o700)
    private(root)
    engine = args.engine
    if engine == "auto" and not args.no_lab:
        engine = next((e for e in ("bwrap", "podman", "docker")
                       if (e != "bwrap" or sys.platform == "linux") and lab.available(e)), None)
    elif not args.no_lab and not lab.available(engine):
        engine = None
    tools = guard.capabilities(args.offline, args.no_lab or not engine)
    config = {"tools": tools, "engine": engine if "python" in tools else None, "adapter": args.adapter}
    write(root/"tools.json", json.dumps(config))
    profile(root, args.host, tools)
    print(json.dumps({"registered": tools, "lab": config["engine"],
                      "web": "off" if args.offline else "adapter" if args.adapter else "host relay",
                      "lab_unavailable": not args.no_lab and not engine}))


def main():
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    sub = parser.add_subparsers(dest="action", required=True)
    for action in ("prepare", "pending", "reply", "serve"):
        p = sub.add_parser(action, allow_abbrev=False)
        p.add_argument("root", type=Path)
        if action == "prepare":
            p.add_argument("--host", choices=("codex", "hermes", "hermes-team"), required=True)
            p.add_argument("--engine", choices=("auto", "bwrap", "podman", "docker"), default="auto")
            p.add_argument("--adapter")
            p.add_argument("--offline", action="store_true")
            p.add_argument("--no-lab", action="store_true")
        if action == "reply":
            p.add_argument("identifier")
            p.add_argument("--deny", action="store_true")
    args = parser.parse_args()
    root = args.root
    if args.action == "prepare":
        prepare(root, args)
        return
    private(root)
    if args.action == "serve":
        serve(root)
    elif args.action == "pending":
        for path in sorted(root.glob("*.ask")):
            try:
                if not path.with_suffix(".reply").exists():
                    print(json.dumps(dict(id=path.stem, **pending(root, path.stem))))
            except (ValueError, FileNotFoundError):
                continue
    else:
        ident = args.identifier
        text = "Public lookup declined." if args.deny else sys.stdin.read(lab.LIMIT+1)
        if not text.strip() or len(text) > lab.LIMIT:
            raise ValueError("Expected a bounded host response")
        pending(root, ident)
        publish(root/(ident+".reply"), {"error": args.deny, "text": text})


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, RuntimeError) as error:
        sys.exit(str(error))
