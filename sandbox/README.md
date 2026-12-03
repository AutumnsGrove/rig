# Sandboxes

Throwaway projects. **Nothing here is the game.** Each one exists to teach one thing, and each may be deleted by
`git rm -r` without consequence to anything else. The plan and the reasoning are in
[`../docs/TECH.md`](../docs/TECH.md) §9.

| Directory | What it teaches | Status |
|---|---|---|
| `s0-rehearsal/` | The engine and the agent workflow: scenes, scripts, signals, input, physics, UI, headless validation, export | project created, empty |
| `s1-two-modes/` | Two modes, one hill — the thesis in its smallest form | not started |
| `s2-scavenge/` | Gathering, inventory, carrying, one automatable machine | not started |
| `s3-voice/` | Dialogue, TTS generation, subtitles, the suit's limits | not started |

Then the first build (D34) — one hillside, one hazard, one suit-only obstacle — which is *not* a sandbox and lives
somewhere else.

## Engine and toolchain, as installed on 2026-12-03

| | Version | Where |
|---|---|---|
| Godot | 4.7.2 stable, official | `/Applications/Godot.app`, `godot` on PATH via Homebrew |
| Blender | 5.3.0 | `/Applications/Blender.app`, `blender` on PATH via Homebrew |
| gda | 0.25.0, with the `[mcp]` extra | `~/.local/bin/gda`, `~/.local/bin/gda-mcp` (uv tool) |
| Python / uv | 3.13.13 / 0.10.12 | system / Homebrew |

## The MCP server

`.pi/mcp.json` at the repo root registers **`gda-mcp`** as a *project-scoped* server, so it exists only in this project
and never in any other. It is read only for a trusted project.

Two environment variables make it work, and both are mandatory — `gda` finds neither on its own:

- **`GDA_GODOT`** — the Godot binary. Without it, every call fails with `binary_not_found`.
- **`GDA_PROJECT`** — the Godot project directory. `gda-mcp` resolves the target project from this first, then from the
  MCP workspace roots, then from cwd. cwd is unreliable across clients, so this is set explicitly.

**When we move to the next sandbox, `GDA_PROJECT` is the one line to change.** One server drives one project at a time.

`GDA_PROJECT` is an absolute path, so **it only works on this machine**. This repo is public; if anyone clones it, they
change that one line to their own checkout. gda resolves the project from `GDA_PROJECT`, then the MCP workspace roots,
then cwd — but cwd is unreliable across MCP clients, which is why it is pinned explicitly here.

Exposure is `deferred`: 80 tools are not declared to the model until `tool_search` finds one, which keeps the context
cost off until a tool is actually needed. Change `"exposure"` in `.pi/mcp.json` to `direct` or `codemode` if that turns
out to be the wrong trade.

## Verified working

Done end to end against `s0-rehearsal`, headless, no GUI involved:

```bash
gda project create sandbox/s0-rehearsal --name "S0 Rehearsal"
gda scene create scenes/main.tscn --root-type Node3D
gda node add scenes/main.tscn --type CharacterBody3D --name Player
gda script validate player.gd          # structured errors with line numbers
gda script attach scenes/main.tscn --node Player --script player.gd
gda scene validate scenes/main.tscn    # {"valid": true}
gda scene preflight scenes/main.tscn   # boots headless, runs _ready, reports failures
```

And the asset pipeline: `blender --background --python export.py` producing a `.glb` in under a second, importable by
Godot with no GUI. Blender and Godot both run fully headless, so an agent can drive the whole chain.

## Two traps found while setting this up

- **`gda` needs `GDA_GODOT` set explicitly.** It does not discover the Homebrew symlink. Every operation fails with
  `binary_not_found` until it is set.
- **Attach a script with `gda script attach`, not `gda node set --property script`.** The latter refuses on purpose and
  tells you why; the former verifies the script compiles and that its base type matches the node.
