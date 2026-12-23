# FTC robot lab

A set of Claude Code agents that take an FTC game manual and a short brief, and work toward a finished robot design. It works for any season's game.

## Starting a run

1. Put the manual at `games/<GAME>/manual.pdf`. Git ignores it, because it's FIRST's copyright.
2. Open Claude Code in this folder and send something like this:

```
GAME = biobuzz

BRIEF = We're a rookie team, so something like the REV kitbot is fine.
4 motors and 4 servos at most. 3D print everything else if possible,
on our Bambu P3S.

Read CLAUDE.md, then run stage 1 by following pipeline/stage1.md.
When it's done, ask me your questions and stop.
```

## The brief

Write it however you like. It's saved word for word as `games/<GAME>/brief.md`, then sorted into:

- **Limits** ("4 motors max"): a concept that breaks one is out.
- **Wishes** ("if possible"): these earn points on the scorecard.
- **Background** ("rookie team"): sets how fast and how well we assume you'll drive and build.
- **Unclear**: comes back to you as a question.

Handy things to mention: experience, motor and servo limits, budget, printers and materials, build time, robots to imitate or avoid, and what you care about most (winning, learning, looks, finishing).

You can edit `brief.md` later. Only the steps that depend on it are rerun, not the manual reading.

## What's here

| Folder | What it's for |
|---|---|
| `CLAUDE.md` | Standing rules for every session |
| `pipeline/` | Which agents run when, and the fact file format |
| `.claude/agents/` | Ten stage 1 agents. `strategist`, `rules-inspector`, `drive-coach`, `structures` and `assembly` are drafts for stages 3 and 4. |
| `scripts/` | Splitting the manual, checking agents' work, working out points |
| `inventory/` | Parts we own, and the shop. These stay the same from game to game. |
| `games/<GAME>/` | The manual, the brief and everything worked out from them |

## Trying it on an older game

Use a new session, and keep that season's winning robots and scores out of this folder. Claude may still remember the game: `memory-witness` writes down what it knows. To test reasoning over memory, add a `changes.md` that alters a few point values, and see whether the design changes to match.
