# Rig

**`Rig` is a working name, not a final one.** She chose it on 2026-12-03 and called it "good enough for now". It is
also the industrial word for the suit and for what you do to a ship, so it earns its place until something better
arrives. Rename the folder, the repo and the module whenever — nothing reads this name.

A game, built by Autumn with an agent as the typist and a long list of played games as the inspiration bank.

## Status

Setup. Git initialised, rules recorded. No engine, no language, no design decisions yet, and none of those are
assumed here. The next step is research: work through the inspiration list, one game at a time.

## Where things live

| Path | What it is |
|---|---|
| [`RULES.md`](RULES.md) | The standing rules. Read before committing. |
| [`inspiration/`](inspiration/) | One note per game studied, plus the index. |
| [`docs/PITCH.md`](docs/PITCH.md) | One page: what the game is right now, with agent proposals marked as proposals. |
| [`docs/DESIGN.md`](docs/DESIGN.md) | The living design document. Open questions, decisions, and what has been rejected. |
| [`docs/TECH.md`](docs/TECH.md) | Dated technical notes: engine research, tooling, environment. Rots on purpose. |

## Start here

`RULES.md`, then `docs/PITCH.md`, then `docs/DESIGN.md`. Research lives in `inspiration/`.

## Licensing

Two licences, because one was the wrong shape for half of it.

- **Code is MIT** — see [`LICENSE`](LICENSE). GDScript, scenes, resources, project and tooling files.
- **Writing is CC BY 4.0** — see [`LICENSE-CONTENT.md`](LICENSE-CONTENT.md). The design documents, the research notes,
  the dialogue samples.

Neither covers a shipped game, which does not exist yet and will get its own decision. The design notes being reusable
does not mean the suit is.
