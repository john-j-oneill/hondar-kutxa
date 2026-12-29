# FTC robot lab

A set of Claude Code agents that take an FTC game manual and a team's brief, and work toward a finished robot design and the Java that runs it. It also runs in OpenCode, with other models. It's meant to work for any season's game and any team.

## See what it made

These are examples for made-up teams. Nothing has been built or tested on real hardware.

| Rookie, BIOBUZZ (2026-27) | Competitive, BIOBUZZ (2026-27) | Competitive, INTO THE DEEP (2024-25) |
|---|---|---|
| ![Rookie robot](teams/rookie-claude/biobuzz/designs/tip-the-hive/robot/picture.jpg) | ![Competitive robot](teams/competitive/biobuzz/designs/tip-nonstop/robot/picture.jpg) | ![Competitive robot, INTO THE DEEP](teams/competitive/intothedeep/designs/known-spots-only/robot/picture.jpg) |
| [How it went (PDF)](teams/rookie-claude/biobuzz/report.pdf) | [How it went (PDF)](teams/competitive/biobuzz/report.pdf) | [How it went (PDF)](teams/competitive/intothedeep/report.pdf) |
| [The robot's files](teams/rookie-claude/biobuzz/README.md) | [The robot's files](teams/competitive/biobuzz/README.md) | [The robot's files](teams/competitive/intothedeep/README.md) |

Everything made along the way, such as the designs that weren't chosen and all the reviews, is in Git: commit `9b82490` for BIOBUZZ, `92b02eb` for INTO THE DEEP.

## The stages

| Stage | What comes out |
|---|---|
| 1. Understand the game | Checked facts, a scorecard for this team |
| 2. Concepts | Four robots with different strategies |
| 3. Kill round | Reviews, blocky 3D layouts, one winner |
| 4. Riskiest mechanism | CAD and print files for the part most likely to fail |
| 5. Full robot | CAD, print files, parts list, build guide |
| 6. Robot code | Java, tested on a pretend robot |
| 7. Report and tidying | A 2 to 3 page PDF, and a folder with only the chosen robot |

The coach approves each one before the next starts.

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

**Each later stage** goes in a new session, which uses far fewer tokens than one long one. Everything the stage needs is in the files:

```
GAME = biobuzz
TEAM = rookie

I approve stage 1. My answers to its questions: ...

Read CLAUDE.md, then run stage 2 by following pipeline/stage2.md.
When it's done, report and stop.
```

**To run a finished team again,** copy its brief to a new team, such as `teams/rookie-mymodel/`, so both results stay. The agents are told not to open other teams' folders, but nothing stops them: for a strict comparison, work in a copy without the old results. Delete `games/<GAME>/` too, except `manual.pdf`, to have the manual read again.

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
| `rookie` | Example brief: a first-year team with tight limits. Copy it to run it |
| `rookie-claude` | The finished BIOBUZZ run of that brief, with Claude |
| `rookie-qwen4` | The same brief with Qwen4 on a laptop, stopped in stage 3 |
| `rookie-qwen4-haiku` | The Qwen4 run, carried on from the middle of stage 3 with Haiku. Stopped in stage 5: the robot can't score ([report](teams/rookie-qwen4-haiku/biobuzz/report.pdf)) |
| `competitive` | Example: a team aiming for state playoffs |
| `home` | The coach's own shop |
| `outreach` | Not a game: a printed swerve module designed from a requirements list ([how](pipeline/requirements-job.md)) |

## What's here

| Folder | What it's for |
|---|---|
| `CLAUDE.md` | Standing rules for every session |
| `pipeline/` | Which agents run when, and the fact file format |
| `.claude/agents/` | One file per agent, each naming its stage |
| `scripts/` | Splitting the manual, checking agents' work, adding up parts and points |
| `container/` | The tools at fixed versions, for running this on a server |
| `scripts/ftcsim/` | The pretend robot that robot code is tested on |
| `inventory/kits/` | What's in each kit |
| `games/<GAME>/` | The manual and the facts about the game |
| `teams/<TEAM>/` | Each team's brief and parts, and its robot for each game |

## Trying it on an older game

Use a new session, and keep that season's winning robots and scores out of this folder. Claude may still remember the game: `memory-witness` writes down what it knows. To test reasoning over memory, add a `changes.md` that alters a few point values, and see whether the design changes to match.
