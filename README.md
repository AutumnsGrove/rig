# Rig

**`Rig` is a working name, not a final one.** She chose it on 2026-12-03 and called it "good enough for now". It is
also the industrial word for the suit and for what you do to a ship, so it earns its place until something better
arrives. Rename the folder, the repo and the module whenever — nothing reads this name.

A game, built by Autumn with an agent as the typist and a long list of played games as the inspiration bank.

## Status

**Designing, not building.** The game is 2D, top-down, at 320×180, with a pre-rendered-era look being produced by a
separate asset studio ([Ochre](https://github.com/AutumnsGrove/ochre)). Godot 4 with GDScript is the engine (D54).
Nothing playable exists yet; S4 is the next sandbox and it has not started.

## Where things live

| Path | What it is |
|---|---|
| [`RULES.md`](RULES.md) | The standing rules. Read before committing. |
| [`inspiration/`](inspiration/) | One note per work studied, plus the index. Research and her judgement kept apart. |
| [`docs/PITCH.md`](docs/PITCH.md) | One page: what the game is right now, with agent proposals marked as proposals. |
| [`docs/DESIGN.md`](docs/DESIGN.md) | The living design document. Open questions, the decision log, and what was rejected. |
| [`docs/S4.md`](docs/S4.md) | The plan for the next sandbox: two maps, one dispatch, one face. |
| [`docs/TECH.md`](docs/TECH.md) | Dated technical notes from the 3D era. Rots on purpose; partly superseded. |
| [`docs/ART-METHODS.md`](docs/ART-METHODS.md) | The texture bake-off: seven models, three scored rounds, and the negative results. |
| [`sandbox/`](sandbox/) | S0–S3. Throwaway, kept as evidence. |

## Start here

`RULES.md`, then `docs/PITCH.md`, then `docs/DESIGN.md`. Research lives in `inspiration/`.

## Licensing

Two licences, because one was the wrong shape for half of it.

- **Code is MIT** — see [`LICENSE`](LICENSE). GDScript, scenes, resources, project and tooling files.
- **Writing is CC BY 4.0** — see [`LICENSE-CONTENT.md`](LICENSE-CONTENT.md). The design documents, the research notes,
  the dialogue samples.

Neither covers a shipped game, which does not exist yet and will get its own decision. The design notes being reusable
does not mean the suit is.
