# FTC robot lab: starter files

1. Unzip, and open Claude Code **in this folder**. The agents live in `.claude/agents/`, which your file browser may hide because the name starts with a dot.
2. Fix the inventory. `inventory/parts.csv` is an **example**: see the notes in `inventory/shop.md`.
3. Paste in `START_PROMPT.md`.

## What's here

| File | What it's for |
|---|---|
| `START_PROMPT.md` | The first message to paste |
| `CLAUDE.md` | Standing rules Claude Code reads every session |
| `.claude/agents/` | The agents: nine for stage 1, plus five reviewers |
| `pipeline/` | Which agents run when, and the fact file format |
| `scripts/` | Splitting the manual, checking facts, working out points |
| `.claude/settings.json` | Makes Claude Code ask before searching the web |
| `inventory/` | Example parts list and shop limits |
| `games/<GAME>/manual.pdf` | The game manual. Add it yourself: git ignores it |
| `designs/` | Empty, concepts go here |

The stage 1 agents are listed in `pipeline/stage1.md`. The reviewers:

| Agent | Model | Use from |
|---|---|---|
| `strategist` | Opus | Stage 3 |
| `rules-inspector` | Sonnet | Stage 3 |
| `drive-coach` | Opus (try Sonnet too) | Stage 3 |
| `structures` | Sonnet | Stage 4 |
| `assembly` | Sonnet | Stage 4 |

## Backtesting an older game

1. Make `games/<name>/` and put that season's manual in it.
2. Keep the winning robots and scores **outside this folder**. A rule asking Claude not to peek is weaker than there being nothing to peek at.
3. Change the GAME line in the prompt and start a **new session**.
4. Grade it yourself: did it find the strategy that won, and did the reviewers catch what really broke?

Claude may remember older games from training. To test reasoning over memory, copy the game to a new folder and add a `changes.md` that alters a few point values or dimensions and says it overrides the manual. Then see whether the design changes to match.
