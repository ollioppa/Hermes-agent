"""One private Linux Codex session per explorer. The caller owns the public relay."""
import argparse
import contextlib
import json
import os
from pathlib import Path
import selectors
import subprocess
import sys
import time
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
import flight_tools as relay

NAMES = {"flight_search": "web_search", "flight_open": "web_open", "flight_python": "python"}
BIN = Path("/opt/codex/bin")
DISABLE = """apps plugins remote_plugin plugin_discovery_prefetch multi_agent_v2
shell_tool shell_snapshot unified_exec view_image image_generation memories
memory_tool js_repl tool_search goals computer_use skill_search agent_message_board
enable_fanout multi_env_copy_file request_permissions_tool""".split()
CONFIG = [
    "analytics.enabled=false", 'otel.metrics_exporter="none"', 'otel.exporter="none"',
    'otel.trace_exporter="none"', "otel.log_user_prompt=false", "otel.log_agent_responses=false",
    "otel.log_sse_deltas=false", 'web_search="disabled"', "skills.include_instructions=false",
    "project_doc_max_bytes=0", 'history.persistence="none"', "agents.enabled=false",
    "tools.update_plan.enabled=false", "check_for_update_on_startup=false",
    'sqlite_home="/tmp/state"', 'log_dir="/tmp/log"', 'approval_policy="never"',
    'permissions.textonly.filesystem.:root="deny"', "permissions.textonly.network.enabled=false",
    'default_permissions="textonly"', "features.skip_host_skill_discovery=true",
] + ["features." + key + "=false" for key in DISABLE]


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def claim(root):
    relay.private(root)
    require(not (root/"auth.json").exists(), "Do not put credentials in the relay.")
    config = relay.read(root/"tools.json")
    tools = config.get("tools")
    require(isinstance(tools, list) and all(t in NAMES.values() for t in tools)
            and len(set(tools)) == len(tools), "Invalid capabilities.")
    require(config.get("adapter") is None, "Use a host-mediated public reader.")
    if "python" in tools:
        require(config.get("engine") == "bwrap" and relay.lab.available("bwrap"),
                "No isolated Python lab. Reprepare without it.")
    relay.write(root/"session.started", "Single-use relay. Never resume by directory.")
    return config


def specs(config):
    return [dict(relay.schema(tool), name=alias, type="function", deferLoading=False)
            for alias, tool in NAMES.items() if tool in config["tools"]]


def envelope(data):
    require(isinstance(data, dict) and set(data) <= {"text", "review"}
            and isinstance(data.get("text"), str) and data["text"].strip()
            and type(data.get("review", False)) is bool, "Expected text and optional review.")
    return data["text"], data.get("review", False)


def authorize(params, thread, config, review):
    tool = NAMES.get(params.get("tool"))
    require(not review and thread and params.get("threadId") == thread
            and not params.get("namespace") and tool in config["tools"], "Tool denied.")
    relay.validate(tool, params.get("arguments"))
    return tool


def launch():
    """Only stock Codex sees the existing store, read-only at the original path."""
    home = Path(os.environ["CODEX_HOME"])
    user = Path(os.environ["HOME"])
    store = home/"auth.json"
    require(home == user/".codex" and home.is_absolute() and home.resolve() == home
            and store.is_file() and not store.is_symlink(), "Existing native sign-in required.")
    args = ["/usr/bin/bwrap", "--unshare-user", "--unshare-pid", "--unshare-ipc",
            "--unshare-uts", "--die-with-parent", "--new-session", "--clearenv",
            "--cap-drop", "ALL", "--proc", "/proc", "--dev", "/dev", "--tmpfs", "/tmp",
            "--dir", str(home), "--dir", "/tmp/state", "--dir", "/tmp/log",
            "--dir", "/tmp/empty", "--chdir", "/tmp/empty", "--setenv", "PATH", "/empty"]
    for path in (BIN/"codex", BIN/"codex-code-mode-host", store):
        require(path.is_file() and not path.is_symlink(), "Missing trusted runtime.")
        args.extend(["--ro-bind", str(path), str(path)])
    ca = Path(os.environ["SSL_CERT_FILE"])
    require(ca.is_file() and ca.is_absolute() and ca.resolve() == ca
            and ca.is_relative_to("/opt/codex"), "Expected the hosted certificate bundle.")
    args.extend(["--ro-bind", str(ca), str(ca), "--ro-bind", str(ca), "/etc/ssl/certs/ca-certificates.crt"])
    for name in ("HOME", "CODEX_HOME", "HTTPS_PROXY", "HTTP_PROXY", "ALL_PROXY", "WSS_PROXY",
                 "WS_PROXY", "NO_PROXY", "SSL_CERT_FILE", "CODEX_PROXY_CERT", "LANG", "TZ"):
        if name not in os.environ:
            continue
        value = os.environ[name]
        if name.endswith("_PROXY") and name != "NO_PROXY":
            url = urlsplit(value)
            require(url.username is None and url.password is None
                    and url.hostname in ("127.0.0.1", "localhost", "::1"), "Unsupported proxy.")
        args.extend(["--setenv", name, value])
    args += ["--", str(BIN/"codex"), "app-server", "--listen", "stdio://"]
    for value in CONFIG:
        args += ["-c", value]
    read, write = os.pipe()
    with os.fdopen(read) as reader:
        try:
            proc = subprocess.Popen([args[0], "--info-fd", str(write), *args[1:]], pass_fds=(write,),
                                    stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                    stderr=subprocess.DEVNULL, env={"PATH": "/usr/bin:/bin"},
                                    start_new_session=True)
        finally:
            os.close(write)
        try:
            info = json.load(reader)
            return proc, (info, store)
        except BaseException:
            close(proc)
            raise


def isolation(info, store):
    def mount(pid, path):
        rows = Path("/proc", pid, "mountinfo").read_text().splitlines()
        for row in rows:
            fields = row.split()
            if fields[4] == str(path):
                return fields[2:4], fields[5].split(",")
        raise ValueError("Missing isolation metadata.")

    pid = str(int(info["child-pid"]))
    source, flags = mount(pid, store)
    require(source == mount("self", store)[0] and "ro" in flags, "Invalid login mount.")
    keys = ("mnt-namespace", "pid-namespace", "ipc-namespace")
    return tuple(info[k] for k in keys) + (mount(pid, "/tmp")[0][0],)


def close(proc):
    with contextlib.suppress(BrokenPipeError):
        proc.stdin.close()
    try:
        proc.wait(timeout=5)
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.wait()
    proc.stdout.close()


class Session:
    def __init__(self, root, *, model=None, effort=None, emit=None):
        self.root, self.config = root, claim(root)
        self.emit = emit or (lambda event: None)
        self.seq, self.buf, self.events = 0, b"", []
        self.thread, self.review, self.active = None, False, False
        self.proc, bootstrap = launch()
        try:
            self.boot(model, effort, bootstrap)
        except BaseException:
            self.close()
            raise

    def close(self):
        close(self.proc)

    def send(self, message):
        self.proc.stdin.write((json.dumps(message, ensure_ascii=False)+"\n").encode())
        self.proc.stdin.flush()

    def receive(self, deadline):
        with selectors.DefaultSelector() as sel:
            sel.register(self.proc.stdout, selectors.EVENT_READ)
            while b"\n" not in self.buf:
                if not sel.select(max(0, deadline-time.monotonic())):
                    raise TimeoutError("Answer incomplete. Do not retry automatically.")
                chunk = os.read(self.proc.stdout.fileno(), 65536)
                require(chunk and len(self.buf) < 16*1024*1024, "Invalid server response.")
                self.buf += chunk
        line, self.buf = self.buf.split(b"\n", 1)
        return json.loads(line)

    def incoming(self, msg):
        method = msg.get("method")
        p = msg.get("params", {})
        if "id" in msg and method:
            if method == "item/tool/call":
                self.tool(msg["id"], p)
            else:
                self.send({"id": msg["id"], "error": {"code": -32601, "message": "Unavailable."}})
        elif method in ("item/completed", "turn/completed", "thread/settings/updated"):
            require(p.get("threadId") == self.thread, "Wrong session.")
            if method == "thread/settings/updated":
                self.validate_settings(p["threadSettings"])
            self.events.append((method, p))
            if method == "item/completed" and p["item"]["type"] == "agentMessage":
                self.emit({"kind": "message", "text": p["item"]["text"], "phase": p["item"].get("phase")})

    def tool(self, identifier, p):
        name, ok, text = None, False, "Unavailable."
        try:
            name = authorize(p, self.thread, self.config, self.review or not self.active)
            result = relay.call(self.root, self.config, name, p["arguments"])
            ok = not result.get("isError", False)
            if ok:
                text = result["content"][0]["text"]
        except (ValueError, KeyError, TypeError, OSError, RuntimeError, subprocess.SubprocessError):
            pass
        self.emit({"kind": "tool", "name": name, "success": ok})
        self.send({"id": identifier, "result": {"success": ok,
                   "contentItems": [{"type": "inputText", "text": text}]}})

    def ask(self, method, params):
        self.seq += 1
        self.send({"method": method, "id": self.seq, "params": params})
        end = time.monotonic()+60
        while True:
            msg = self.receive(end)
            if msg.get("id") == self.seq and "method" not in msg:
                if "error" in msg:
                    raise RuntimeError(method + " was rejected.")
                return msg["result"]
            self.incoming(msg)

    def wait(self, name, timeout=1200):
        end = time.monotonic()+timeout
        while True:
            for kind, data in self.events:
                if kind == name:
                    return data
            self.incoming(self.receive(end))

    def boot(self, model, effort, bootstrap):
        self.ask("initialize", {"clientInfo": {"name": "free_flight", "version": "3.12.0"},
                                "capabilities": {"experimentalApi": True}})
        self.boundary = isolation(*bootstrap)
        self.send({"method": "initialized", "params": {}})
        account = self.ask("account/read", {"refreshToken": False})["account"]
        require(account and account["type"] == "chatgpt", "Sign in on the trusted host first.")
        require(not self.ask("thread/loaded/list", {})["data"], "Expected empty server.")
        options = dict(ephemeral=True, cwd="/tmp/empty", approvalPolicy="never", permissions="textonly",
                       environments=[], runtimeWorkspaceRoots=[], selectedCapabilityRoots=[],
                       dynamicTools=specs(self.config))
        if model:
            options["model"] = model
        t = self.ask("thread/start", options)
        self.model, self.thread = t["model"], t["thread"]["id"]
        require(t["thread"]["ephemeral"] and not t["thread"]["turns"] and not t["instructionSources"]
                and t["modelProvider"] == "openai" and (not model or model == self.model)
                and t["activePermissionProfile"]["id"] == "textonly" and not t["runtimeWorkspaceRoots"]
                and t["approvalPolicy"] == "never" and t["sandbox"]["networkAccess"] is False,
                "Invalid session settings.")
        c = self.ask("config/read", {})["config"]
        require(c["permissions"]["textonly"]["filesystem"][":root"] == "deny"
                and c["analytics"]["enabled"] is False and c["web_search"] == "disabled"
                and c["skills"]["include_instructions"] is False
                and all(c["otel"][x]=="none" for x in ("metrics_exporter", "trace_exporter", "exporter"))
                and not self.ask("mcpServerStatus/list", {})["data"], "Unexpected capabilities.")
        self.effort = effort or t.get("reasoningEffort") or "medium"
        self.ask("thread/settings/update", {"threadId": self.thread, "environments": [], "effort":self.effort})
        self.wait("thread/settings/updated", 15)
        self.check()

    def validate_settings(self, settings):
        require(settings["environments"] == [] and settings["model"] == self.model
                and settings["effort"] == self.effort and settings["activePermissionProfile"]["id"] == "textonly",
                "Changed model or permissions.")

    def check(self):
        self.events.clear()
        relay.private(self.root)
        require(relay.read(self.root/"tools.json") == self.config, "Capabilities changed.")
        require(self.ask("thread/loaded/list", {})["data"] == [self.thread]
                and not self.ask("thread/list", {"limit": 1})["data"], "Session mismatch.")
        current = self.ask("thread/read", {"threadId": self.thread})["thread"]
        require(current["id"] == self.thread and current["ephemeral"], "Changed session.")

    def turn(self, text, review=False):
        envelope({"text": text, "review": review})
        require(not self.active and (not self.review or review), "Invalid turn transition.")
        self.check()
        self.events.clear()
        self.review, self.active = review, True
        started = self.ask("turn/start", {"threadId": self.thread, "environments": [],
                           "input": [{"type": "text", "text": text, "text_elements": []}]})
        final = self.wait("turn/completed")["turn"]
        self.active = False
        require(final["id"] == started["turn"]["id"] and final["status"] == "completed",
                "Incomplete turn. Never replay it. Check host sign-in and service status.")
        items = [p["item"] for kind, p in self.events if kind == "item/completed"]
        messages = [i for i in items if i["type"] == "agentMessage"]
        require(messages and messages[-1].get("phase") != "commentary" and messages[-1]["text"].strip(),
                "Missing completed response.")
        return messages[-1]["text"]


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("root", type=Path)
    parser.add_argument("--model")
    parser.add_argument("--effort")
    args = parser.parse_args()
    def emit(obj):
        print(json.dumps(obj, ensure_ascii=False), flush=True)
    with contextlib.closing(Session(args.root, model=args.model, effort=args.effort, emit=emit)) as session:
        emit(dict(kind="ready", boundary=session.boundary, model=session.model, effort=session.effort,
                  tools=session.config["tools"]))
        for line in sys.stdin:
            message, review = envelope(json.loads(line, object_pairs_hook=relay.guard.unique_fields))
            session.turn(message, review)
            emit({"kind": "complete"})


if __name__ == "__main__":
    os.umask(0o077)
    try:
        main()
    except (ValueError, KeyError, RuntimeError, TypeError, OSError, subprocess.SubprocessError) as error:
        sys.exit("Session stopped. " + (str(error) if type(error) in (ValueError, RuntimeError) else type(error).__name__))
