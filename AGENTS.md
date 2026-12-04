# AGENTS.md

Guidance for any agent working in this repo. It defers to [`RULES.md`](RULES.md); if the two disagree, `RULES.md`
wins and this file gets fixed.

## About Autumn

She/her, always, in commits, docs and comments. She has wanted to make a game for a long time and this is the
first one — assume curiosity over expertise on game development, and teach the reasoning as choices get made
rather than presenting finished decisions. Do not assume Python, or any language, until one is chosen and written
down.

## What this is

A game. Named `Rig` as a working title, not a final one. Designed, engine-chosen (Godot, D54), and not yet built.

## Rules that are never relaxed

- **Commit often, very often, including while planning.** See `RULES.md` rule 1.
- **Never write Autumn's opinions for her.** In `inspiration/`, researched fact and her judgement are separate
  sections, and the second one is only ever hers — quoted, organised or prompted by an agent, never invented.
- **Research is sourced and honest about uncertainty.** Where a fact is contested, a memory, an estimate or a
  reading of a design rather than a public statement, say so.
- **Leave the tree clean.** No uncommitted work at the end of a session.

## Working on inspiration notes

One work per file in `inspiration/` — a game, a book, a film — from [`TEMPLATE.md`](inspiration/TEMPLATE.md). Do the
research thoroughly enough to fill "What it is", "Why it works" and "Context" without hedging; leave "What Autumn
takes from it" empty and hand it back to her. Add the index row in `inspiration/README.md` in the same commit.

## Conventions

Conventional Commits, `type(scope): subject`, lowercase scope in this project's own vocabulary
(`inspiration`, `rules`, `docs`, `design`). Present tense, imperative, under 50 characters, no full stop. Commit
as `Autumn Brown <autumn@grove.place>`.

**Sandbox work commits straight to `main`** — no branch, no pull request. She lifted the one-branch-per-piece rule for
the throwaway sandboxes because she merges in the UI herself and it stalls a solo loop. One branch and one pull request
resume when the first build of the real game starts; check with her at that point rather than assuming.

Nothing is published yet; the repo becomes public once it has a name.
