# Technical notes

**Dated.** Everything below about tooling was researched on **2026-12-03** and is the kind of information that rots.
The decision log lives in [`DESIGN.md`](DESIGN.md); this file is the reasoning and the receipts.

## 1. The sandbox comes first

Her call, and it is the right one: **before the game, we build a small demo that uses the same engine and the same
workflow, and then throw it away.**

The reasoning is her own, from The Grove — an ambitious platform that was her first experience of Cloudflare, Svelte
and TypeScript all at once, where she "made a lot of errors along the way", and which she could only return to
properly after building several smaller things on the same stack.

Applied here, that means the demo is not a prototype of the game. It is a **rehearsal of the pipeline**: engine
installed, project created, agent driving it, assets imported, scene edited, build produced, commit made. Elements of
the real game can appear in it, and probably should — but it is explicitly not the production target and carries no
obligation to survive.

The value is that everything painful and boring happens on a project nobody cares about.

## 2. The engine criteria (D35)

Already settled, and they are unusually well-formed:

- **Never a custom engine.** Weeks-to-years of work before anything exists.
- **An existing engine that models are already trained on**, because an agent does the coding.
- **Strong agent tooling must already exist** — MCP servers or a real CLI, not something we build.
- She has used Unity a little, in high school, and nothing else.

So the question is narrow: *which established engine is most legible to an agent?*

## 3. The thing that actually decides it

**Whether the project is text.**

Godot's entire project is plain text on disk: `.tscn` scenes, `.tres` resources, `.gd` scripts, `project.godot`. The
engine's own documentation describes TSCN as "mostly human-readable and easy for version control systems to manage".
An agent can read, write and diff every part of a Godot project without a running GUI process, and `git diff` shows
you what changed in the scene itself.

Unity's scenes, prefabs and materials are YAML *only when Asset Serialization is set to Force Text*, and hand-editing
that YAML is genuinely fragile — objects are ordered by serialization, every asset carries a `.meta` file with a GUID,
and a broken reference fails quietly. Unity's own agent guidance says to drive the Editor instead of editing files.
So the agent needs a live Editor process and a bridge, and the diff of a scene change is not something you read.

Given that **rule 1 of this project is commit very often**, a project where every change is a readable diff is worth a
great deal. That is the strongest single argument in this document.

## 4. Godot, as of 2026-12-03

Godot ships **no official MCP server**. The ecosystem is community-built, which means it must be vetted and version-
pinned, and the Godot Foundation does not endorse any of it. That is a real cost, not a dealbreaker.

| Tool | What it is | Notes |
|---|---|---|
| `Coding-Solo/godot-mcp` | free, MIT, ~6.5k stars | Headless. Runs the project, captures errors, creates scenes and nodes. No screenshots. Simplest to reason about |
| `godot-ai` (hi-godot) | free, MCP server + editor plugin | 46 tools, 120+ operations. Needs Godot 4.7+. 21k monthly installs |
| `gda` (PyPI) | free, **CLI + Agent Skill + MCP** | The most interesting one — see below |
| KeeVeeG `godot-mcp` | free | Broadest surface: runtime GDScript execution in the running game, input recording, screenshots |
| Godot MCP Pro / GDAI MCP | $15–19 one-time | Paid; adds tools rather than access |

**`gda` is the one to build the sandbox against.** It provides headless *validation* as first-class commands —
`scene validate` (static: dependencies resolve, bound scripts compile) and `scene preflight` (dynamic: boot the scene
headless, run `_ready`, report script errors) — and emits structured JSON with meaningful exit codes. That is exactly
the missing capability in an agent loop: the agent can check its own work without a human looking at a window.

Also available regardless of tooling: `godot --headless --check-only --script ...`, and test runners **GUT** and
**GdUnit4**.

**GDScript is the supported path.** C# works in Godot, but the agent tooling writes `.cs` files without building .NET
or reporting compiler errors — you build yourself, and attaching a C# script needs a .NET-enabled editor build. If we
choose Godot, GDScript is the language that agents can actually close a loop on.

## 5. Unity, as of 2026-12-03

This changed in the last three weeks and it changes Unity's case for the better.

- **The Unity CLI 1.0 shipped 12 November 2026** (1.0.1 on the 16th). It is free, needs no Unity AI subscription, and
  is the official replacement for the deprecated in-editor MCP server.
- `unity mcp configure claude-code` wires it up. `unity command` drives a **running Editor**; `unity eval` runs C#
  live in the Editor or a Player with no recompile or domain reload.
- Driving an Editor requires **Unity 6.0 LTS or newer** plus the `com.unity.pipeline` package.
- Unity ships an **official plugin** with Unity-authored skills for Claude Code, Codex and Grok. First-party.
- Batch mode remains the route for builds and tests: `-batchmode -nographics -quit -executeMethod`.
- Licensing: free on Personal under $200,000 revenue or funding.

**The costs are real too.** A compile error drops the Editor into Safe Mode, where no bridge loads; Play mode can look
alive while frozen. The agent's feedback loop is therefore more fragile than Godot's, and it depends on a GUI process
being alive. Scenes need the Editor, not a text editor.

## 6. Unreal

Not seriously considered. C++ and Blueprints, where **Blueprints are binary assets** an agent cannot read or diff, and
the engine is far heavier than this project warrants. Recorded so it is not re-litigated.

## 7. Recommendation: Godot, with GDScript, and a living caveat

**The argument is not that Godot is better. It is that Godot's weaknesses are in the places we have already decided
not to go.**

| Unity is strong at | Have we decided against it? |
|---|---|
| Very large streaming open worlds | Yes — one handcrafted world (D2), and Subnautica's handcrafted-over-generated lesson is in |
| High-end 3D fidelity and lighting | Yes — Astroneer's cheap, untextured, bold art was explicitly taken (D44) |
| The Asset Store for art and models | Not relevant yet; an agent and a small team are making this |
| Terrain deformation and voxel tooling | Yes — explicitly declined (Astroneer, D44) |
| Mature 3D physics and animation tooling | Partly — this is a genuine Unity advantage and the honest counter-argument |

Meanwhile Godot is strong exactly where this project lives: a small authorable world, text-everything, free, no
account, a ~100 MB install, and headless validation good enough for an agent to check itself.

**The caveat, stated plainly:** if the game turns out to need a large streaming world, Godot's 3D will be the thing
that hurts, and the migration to Unity would be expensive. The sandbox exists partly to find that out cheaply.

## 8. Bringing in third-party assets — her actual blocker

Answered on 2026-12-03, and the answer is yes, with one habit worth adopting.

**glTF 2.0 is the recommended format**, both `.gltf` (text) and `.glb` (binary). It is the modern industry interchange
format — exported natively by Blender and accepted by asset sites everywhere — so it is not a Godot-specific format
tied to a Godot-specific marketplace.

| Format | Status in Godot |
|---|---|
| glTF 2.0 `.glb` / `.gltf` | **Recommended.** The one to prefer |
| `.blend` | Imports directly, by calling Blender's own glTF exporter transparently. Needs Blender 3.0+, 3.5+ recommended, installed from blender.org rather than a distro package |
| FBX | **Native since Godot 4.3** via the bundled `ufbx` library — no external FBX2glTF converter needed any more. Before 4.3 this required a proprietary-SDK binary, which is why old advice says otherwise |
| OBJ / Collada | Supported but limited — no pivots, skeletons or PBR for OBJ |
| Images | PNG, JPG, EXR, HDR, SVG and more |
| Audio | WAV (with QOA or IMA-ADPCM), Ogg Vorbis, MP3 |

Tangents are generated with **Mikktspace** on import, the same convention Blender uses, so normals agree between the two.

### The key point: Blender is the universal adapter

There is no asset lock-in, because anything can be routed through Blender. An FBX from a pack sold for Unity opens in
Blender and exports as GLB in about a minute. That removes the real risk — that a model you want exists only in a
format the engine cannot read — permanently.

**One gotcha to remember:** Blender's FBX exporter writes at **100× scale** by default (1 cm units) unless `Apply
Scalings` is set to `FBX Units Scale`. Godot treats 1 unit as 1 metre, so a model exported carelessly arrives 100× too
big. This is the single most common importing mistake and it is a setting, not a bug.

### The marketplace gap has closed

As of 2026 there is an **official Godot Asset Store** — live and stable, fully integrated in Godot 4.7, with reviews,
ratings, multiple versions per asset, changelogs and tagging, and buying/selling stated as coming. It replaced the older
Asset Library, which did not host files itself.

It is younger and smaller than the Unity Asset Store. It is not empty, and no longer a real argument against Godot.

## 9. The plan: three sandboxes, then the game

Her structure, and it is more disciplined than a single demo:

| | What | Why | Throws away |
|---|---|---|---|
| **S0** | **A 2D rehearsal.** Engine installed, project created, scenes, scripts, signals, input, collision, UI, export, headless validation, a commit made by an agent. | Fast iteration and a gentler start. Every skill except 3D transfers. | Yes |
| **S1** | **Two modes, one hill** (3D). Walk up on foot, get in the suit, walk up again. | The thesis test in its smallest form. | Yes |
| **S2** | **A scavenge loop** (3D). Walk to a wreck, pick up parts, carry them back, build one machine. | Gathering, inventory, carrying, one automation object, saving. | Yes |
| **S3** | **The look and the voice** (3D). A room built from pixel-art assets we made, the suit and Amanda talking in it, TTS generation, subtitles. | The art direction at the intended scale, and the writing-to-voice pipeline, end to end. Both are S3's because both can only be judged in a picture with sound in it. Plan: [`S3.md`](S3.md) | Yes |
| **then** | **The first build (D34).** One hillside, one hazard, one suit-only obstacle. | The game | No |

Proposed layout: a `sandbox/` directory in this repo, one numbered subdirectory per project, each a self-contained
Godot project. They can then be deleted with a single `git rm -r sandbox/s0`, and the design history never gets
mixed into throwaway code. Vetoable.

## 10. Environment as found

Checked on her machine, 2026-12-03:

- Godot — **not installed**
- Unity — **not installed**
- .NET — **10.0.107** present (relevant only if we ever take Godot's C# path, or use C# tooling)

## 11. Open technical questions

- Which Godot version to pin. 4.7 as of this writing, and it is the version the Asset Store is integrated into; the
  sandbox pins one and stays on it.
- Whether to use `gda` alone, or `gda` plus `godot-ai` for editor-level scene building.
- Whether Blender gets installed for the `.blend` path, or we standardise on exported `.glb` files. The `glb` route
  means an agent never depends on a GUI application being present.
- Art pipeline: no decisions, and Astroneer's untextured approach suggests the answer is cheap.
- Version control for binaries (models, audio). Godot's text formats mean the sandboxes are almost entirely diffable,
  which is one more reason to start there.
