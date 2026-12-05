# Lockstep for coding agents


`.mcp.json` registers two MCP servers for Claude Code (or any MCP host) opened in this folder:

- `lockstep`: ten domain tools: `lockstep_scan`, `lockstep_stacks`, `lockstep_status`, `lockstep_why`,
  `lockstep_plan`, `lockstep_steps`, `lockstep_mark_done`, `lockstep_verify`, `lockstep_prove` and `lockstep_cypher`.
- `relate`: Relate's own MCP server (`relate serve --mcp stdio --database data/store --read-only`) for raw Cypher.
  It needs the `relate` CLI, v1.5.0: `sh scripts/install_relate_cli.sh` installs the release binary to `~/.local/bin`,
  sha256 checked (Relate's own `install.sh` always takes the newest release). The `lockstep` server needs only
  `pip install -e .`.

`lockstep_plan` checks each step against the project's own pins (needs the network; pass `check: false` to skip): it
returns `edits` (the exact requirement lines each step changes, such as `django==4.2.30, sqlparse>=0.3.1`),
`bumps` (pins a moved release needs, to raise or add in the same deploy), `outside_test` (pins outside the graph,
or components set aside, that don't declare what the step moves to),
`unchecked_pins`, and `resolver` (`uv pip compile` on the whole pin set: `ok`, `blocked` with the conflicting pin, or
`unchecked`). See [How Lockstep plans](planner.md#checked-against-your-own-pins).

The skill in [`.claude/skills/lockstep/SKILL.md`](../.claude/skills/lockstep/SKILL.md) tells the agent when to reach for
Lockstep: before any runtime, framework, database or OS upgrade. It also says how to work: scan, plan, then one step at
a time, keeping lockstep steps in one deploy, and marking each step done in the graph after its tests pass.

To use both in any other project:

```bash
claude mcp add lockstep -- "$PWD/.venv/bin/lockstep" mcp     # run from the lockstep checkout
mkdir -p ~/.claude/skills && cp -r .claude/skills/lockstep ~/.claude/skills/
```

A real run: we gave Claude Code (Sonnet) the skill and the MCP server, in a copy of
[`tests/fixtures/old-app`](../tests/fixtures/old-app), and asked: *"This shop app has not been upgraded since 2020. Get it
off end-of-life versions, with a goal date of 2027-12-01. Plan first and show me the plan. Then do step 1 only: edit the
files, and mark the step done."* In the session the video replays, it loaded the skill, called `lockstep_scan` and
`lockstep_plan` (save), edited `requirements.txt` for step 1 only (`Pillow>=8.4.0` → `Pillow==10.4.0`), and called
`lockstep_mark_done`. An earlier run flagged that the scanner had treated `psycopg2` as `psycopg2-binary`. That was a
real modeling shortcut, and it is now fixed: `psycopg2` is its own product.
