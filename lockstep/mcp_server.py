"""Lockstep MCP server (stdio, newline-delimited JSON-RPC 2.0).

Gives a coding agent the upgrade-planning tools over the Relate store:
scan a project into a stack, ask why a target release is blocked, get the
safe order of upgrades, and record progress step by step in the graph.

Hand-rolled like Relate's own MCP surface: the tool set is small, so an SDK
would only add dependencies. Register it with:

  claude mcp add lockstep -- /path/to/.venv/bin/lockstep mcp
"""
from __future__ import annotations

import datetime as dt
import json
import sys
import traceback

from . import api
from .catalog import STORE_DIR

PROTOCOL_VERSIONS = ("2025-06-18", "2025-03-26", "2024-11-05")
SERVER_INFO = {"name": "lockstep", "version": "0.1.0"}

INSTRUCTIONS = """Lockstep plans upgrades with a Relate compatibility graph of OS releases, runtimes,
databases, frameworks and packages (Ubuntu, Debian, Python, Node.js, PostgreSQL, Django and common
PyPI/npm packages), built from endoflife.date, PyPI, npm, Launchpad, Debian and the Django docs.

Use it before you upgrade anything in a project:
1. lockstep_scan the project directory (save=true) to turn its files into a stack.
2. lockstep_status shows what is past end of life.
3. lockstep_why answers "why can't I just move to X?" with the edges that block it.
4. lockstep_plan returns the safe order: every step keeps the whole stack compatible, and steps marked
   lockstep must change in one deploy. Save it (save=true) to record it in the graph.
5. Do one step at a time, run the tests, then lockstep_mark_done so the graph tracks progress.
Never bump several components at once unless the plan marks them as lockstep."""

TOOLS = [
    {
        "name": "lockstep_scan",
        "description": "Read a project (local directory path, or public GitHub 'owner/repo@ref') into a stack: OS, runtimes, "
                       "database, frameworks and packages with their versions. Reads requirements*.txt, pyproject.toml, Pipfile, "
                       "package.json, .nvmrc, runtime.txt, Dockerfiles and compose files.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "target": {"type": "string", "description": "Directory path or GitHub owner/repo@ref"},
                "name": {"type": "string", "description": "Stack name (default: directory or repo name)"},
                "save": {"type": "boolean", "description": "Save the stack into the graph (default true)"},
            },
            "required": ["target"],
        },
    },
    {
        "name": "lockstep_stacks",
        "description": "List the stacks stored in the graph, with their component counts and saved plans.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "lockstep_status",
        "description": "End-of-life status of every component in a stack. A runtime installed from the OS packages counts as "
                       "supported while its OS release is. Also lists pairs the graph cannot vouch for.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "stack": {"type": "string"},
                "on": {"type": "string", "description": "Date YYYY-MM-DD (default today)"},
            },
            "required": ["stack"],
        },
    },
    {
        "name": "lockstep_why",
        "description": "Why can't this stack move to a target release? Returns each constraint the target declares, whether the "
                       "stack meets it (with evidence and source URL), which OS release would ship a fitting runtime, and which "
                       "components would break.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "stack": {"type": "string"},
                "target": {"type": "string", "description": "Release like 'django=5.2', 'python=3.12', 'nodejs=24'"},
            },
            "required": ["stack", "target"],
        },
    },
    {
        "name": "lockstep_plan",
        "description": "The order of upgrades for a stack: the fewest deploys such that every intermediate stack stays "
                       "declared compatible (by the packages' metadata and cited curated facts) and nothing is past end of life "
                       "on the goal date. Each step says why it is needed now and what the packages declare. Flags: lockstep "
                       "(change those components in one deploy), breaking (crosses an API-changing release: code may have to "
                       "change, follow the migration notes), untested (relies on undeclared support), major (a new major "
                       "version with no migration notes in the graph), unverified (moves a version older than the graph "
                       "covers). edits: the exact requirement lines the step changes (django==4.2.30, sqlparse>=0.3.1), "
                       "to apply as one deploy. Each step is also checked against every pin it installs: bumps (pins a moved release "
                       "requires, or needs pinned because the line pip would install fails with it, raised in the same "
                       "deploy), outside_test (pins outside the graph whose own metadata, or components set aside whose "
                       "graph edges, don't declare what the step moves to), unchecked_pins (pins that say "
                       "nothing), and resolver (uv pip compile on the whole pin set: ok, blocked with the conflicting "
                       "pin, or unchecked; 'skipped' when the step changes no Python package). dev lists requirements found "
                       "only in development files: they are set aside, and a note gives the release of each that fits the "
                       "end state. Flagged or blocked steps are never just 'safe': test them.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "stack": {"type": "string"},
                "until": {"type": "string", "description": "Goal date YYYY-MM-DD: nothing may reach end of life before it (default: one year from today)"},
                "targets": {"type": "array", "items": {"type": "string"}, "description": "Extra targets like ['django=5.2']"},
                "save": {"type": "boolean", "description": "Store the plan in the graph as Step nodes (default false)"},
                "jump": {"type": "boolean", "description": "Allow skipping release lines that Django and Wagtail docs say to upgrade through one at a time (default false)"},
                "budget": {"type": "number", "description": "Seconds for planning (default 30); past it, the best plan found so far and a note saying what was cut short"},
                "check": {"type": "boolean", "description": "Check each step against the project's own pins with PyPI metadata and uv (default true; needs the network)"},
            },
            "required": ["stack"],
        },
    },
    {
        "name": "lockstep_steps",
        "description": "The saved plan for a stack and the status of each step (todo or done).",
        "inputSchema": {"type": "object", "properties": {"stack": {"type": "string"}}, "required": ["stack"]},
    },
    {
        "name": "lockstep_mark_done",
        "description": "Mark a saved plan step done after its upgrade is applied and tested. The stack in the graph moves to the "
                       "step's new releases.",
        "inputSchema": {
            "type": "object",
            "properties": {"stack": {"type": "string"}, "n": {"type": "integer", "description": "Step number"},
                           "force": {"type": "boolean", "description": "Mark it even if earlier steps in its track are not done"}},
            "required": ["stack", "n"],
        },
    },
    {
        "name": "lockstep_verify",
        "description": "Install and import every step of the plan, each in a throwaway venv made by uv for that step's "
                       "Python (takes minutes). Per step: ok (modules imported), fails (the module, the error and its "
                       "traceback), install-failed, or not checked (uv can't provide the step's Python here, or this "
                       "machine can't build or install a package it needs). A failure between "
                       "two releases in the graph is recorded as a FAILS_WITH edge and the plan is made again around it (when no release "
                       "of the failing package declares the other, verify says the plan can't route around it). "
                       "Use it before applying a plan: the resolver check in lockstep_plan doesn't install anything.",
        "inputSchema": {
            "type": "object",
            "properties": {"stack": {"type": "string"}, "until": {"type": "string"},
                           "budget": {"type": "number", "description": "Seconds for all installs (default 900)"}},
            "required": ["stack"],
        },
    },
    {
        "name": "lockstep_prove",
        "description": "Prove a saved plan in the graph: for each step, one Cypher query checks every REQUIRES edge between "
                       "the step's releases against a COMPATIBLE_WITH edge (or the pair already running together today, "
                       "or an UNDECLARED edge the step flags TEST). Returns, per step, the edges met and any unmet, and the "
                       "query. The planner orders the steps; this checks the order in Relate, independently of it.",
        "inputSchema": {"type": "object", "properties": {"stack": {"type": "string"}}, "required": ["stack"]},
    },
    {
        "name": "lockstep_cypher",
        "description": "Run a read-only Cypher query against the Lockstep graph. Labels: Product, Release, Stack, Plan, Step. "
                       "Relationships: RELEASE_OF, NEXT, SHIPS, REQUIRES {spec, evidence, source}, "
                       "COMPATIBLE_WITH {evidence, source}, UNDECLARED, FAILS_WITH {error, evidence}, REPLACED_BY, "
                       "USES {provided_by}, FOR, HAS_STEP, MOVES, BECAUSE, THEN.",
        "inputSchema": {
            "type": "object",
            "properties": {"query": {"type": "string"}, "params": {"type": "object"}},
            "required": ["query"],
        },
    },
]


def _date(s):
    return dt.date.fromisoformat(s) if s else None


def call_tool(name: str, args: dict, store: str):
    if name == "lockstep_scan":
        return api.scan(args["target"], name=args.get("name"), save=args.get("save", True), store=store)
    if name == "lockstep_stacks":
        return api.stacks(store)
    if name == "lockstep_status":
        return api.status(args["stack"], _date(args.get("on")), store)
    if name == "lockstep_why":
        return api.why(args["stack"], args["target"], store)
    if name == "lockstep_plan":
        return api.plan(args["stack"], _date(args.get("until")), args.get("targets"), bool(args.get("save")), store,
                        jump=bool(args.get("jump")), check=False if args.get("check") is False else None,
                        budget=args.get("budget"))
    if name == "lockstep_steps":
        return api.steps(args["stack"], store)
    if name == "lockstep_mark_done":
        return api.done(args["stack"], int(args["n"]), store, force=bool(args.get("force")))
    if name == "lockstep_verify":
        from .verify import verify
        return verify(args["stack"], _date(args.get("until")), store, budget=float(args.get("budget") or 900))
    if name == "lockstep_prove":
        return api.prove(args["stack"], store)
    if name == "lockstep_cypher":
        return api.cypher(args["query"], args.get("params"), store)
    raise KeyError(f"unknown tool {name}")


def handle(msg: dict, store: str) -> dict | None:
    method = msg.get("method")
    mid = msg.get("id")
    if mid is None:
        return None  # notification (notifications/initialized, cancelled, ...)
    try:
        if method == "initialize":
            asked = (msg.get("params") or {}).get("protocolVersion")
            version = asked if asked in PROTOCOL_VERSIONS else PROTOCOL_VERSIONS[0]
            result = {"protocolVersion": version, "capabilities": {"tools": {"listChanged": False}},
                      "serverInfo": SERVER_INFO, "instructions": INSTRUCTIONS}
        elif method == "ping":
            result = {}
        elif method == "tools/list":
            result = {"tools": TOOLS}
        elif method == "tools/call":
            params = msg.get("params") or {}
            try:
                data = call_tool(params.get("name"), params.get("arguments") or {}, store)
                text = json.dumps(api._clean(data), indent=1, ensure_ascii=False)
                result = {"content": [{"type": "text", "text": text}], "isError": False}
            except Exception as exc:  # tool errors go back to the model, not the protocol
                result = {"content": [{"type": "text", "text": f"{type(exc).__name__}: {exc}"}], "isError": True}
        elif method in ("resources/list", "prompts/list"):
            result = {method.split("/")[0]: []}
        else:
            return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": f"method not found: {method}"}}
        return {"jsonrpc": "2.0", "id": mid, "result": result}
    except Exception as exc:
        traceback.print_exc(file=sys.stderr)
        return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32603, "message": str(exc)}}


def serve(store: str = str(STORE_DIR)) -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            out = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "parse error"}}
        else:
            out = handle(msg, store)
        if out is not None:
            sys.stdout.write(json.dumps(out, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    serve()
