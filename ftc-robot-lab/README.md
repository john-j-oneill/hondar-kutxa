# FTC robot lab

A set of Claude Code agents that take an FTC game manual and a team's brief, and work toward a finished robot design and the Java that runs it. It works for any season's game and any team.

## Starting a run

1. Put the manual at `games/<GAME>/manual.pdf`. Git ignores it, because it's FIRST's copyright.
2. Open Claude Code in this folder and send something like this:

```
GAME = biobuzz
TEAM = rookie

BRIEF = We are a rookie team, so we want a robot that can score in one
meaningful way, that kids can put together in 4 or 5 two-hour
practices, for well under $1000 of parts. Only use 4 motors and
4 servos max, and 3D print everything else if possible on our Bambu P2S.

Read CLAUDE.md, then run stage 1 by following pipeline/stage1.md.
When it's done, ask me your questions and stop.
```

Leave out `BRIEF` to use the one already in `teams/<TEAM>/brief.md`.

## Running it in OpenCode

`container/README.md` explains how to run this on your own server with other models.

## Writing a brief

Plain language is fine. Mention what you know of:

- your goal, such as finishing, learning or making the playoffs
- experience
- limits, such as motors, budget or build time
- parts and kits you own
- printers, machines and materials
- robots to imitate or avoid

Say "max" or "only" for a limit, and "if possible" for a wish. Anything unclear comes back as a question.

The manual is read once per game, and each team adds four more agent runs. Changing a brief doesn't mean rereading the manual.

## Teams here

| Team | What it's for |
|---|---|
| `rookie` | Example: a first-year team with tight limits |
| `competitive` | Example: a team aiming for state playoffs |
| `home` | The coach's own shop |

## What's here

| Folder | What it's for |
|---|---|
| `CLAUDE.md` | Standing rules for every session |
| `pipeline/` | Which agents run when, and the fact file format |
| `.claude/agents/` | Eleven stage 1 agents. `strategist`, `rules-inspector`, `drive-coach`, `structures` and `assembly` are drafts for stages 3 and 4. |
| `scripts/` | Splitting the manual, checking agents' work, adding up parts and points |
| `container/` | The tools at fixed versions, for running this on a server |
| `scripts/ftcsim/` | The pretend robot that robot code is tested on |
| `inventory/kits/` | What's in each kit |
| `games/<GAME>/` | The manual and the facts about the game |
| `teams/<TEAM>/` | Each team's brief, parts and designs |

## Trying it on an older game

Use a new session, and keep that season's winning robots and scores out of this folder. Claude may still remember the game: `memory-witness` writes down what it knows. To test reasoning over memory, add a `changes.md` that alters a few point values, and see whether the design changes to match.
