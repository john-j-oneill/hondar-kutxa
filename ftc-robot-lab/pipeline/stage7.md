# Stage 7: report and tidying

A short report of how one team's run went, then a clean folder with only the chosen robot in it. Needs stage 6, approved. One team at a time.

| Step | Who | Model | Writes (in `teams/<TEAM>/<GAME>/`) |
|---|---|---|---|
| T1 | main session | | `report/`: pictures, `tokens.json` |
| T2 | `report-writer` | Sonnet | `report/report.html`, `README.md` |
| T3 | main session | | runs `scripts/report.py`, looks at every page |
| T4 | `fact-checker` in report mode | **Sonnet** (override) | its reply lists what's wrong |
| T5 | `report-writer` again, one round | Sonnet | fixes |
| T6 | main session | | `report.pdf`; commits and pushes; `scripts/tidy.py` |

That is 3 agent runs per team.

## Pictures and tokens

- The stopped concepts: `scripts/layout_view.py ... --clean DIR`. The finished robot: `scripts/cad_view.py ... --clean DIR` on its `robot/` folder, after `scripts/robot.py`. Then `scripts/report.py <folder> --pictures DIR ...` trims them.
- `scripts/tokens.py` reads Claude Code's logs or OpenCode's database; its help says where they are. If it can't sort an agent, it names it. If the figures can't be read, say so in the report. Don't estimate them.

## Checking the report

The sources are deleted afterwards, so mistakes in the report last. In T4, give the checker the PDF's text and the team's folder, and ask it to find the source of every number and every reason a concept was cut. Anything it can't find comes out.

## Tidying

`scripts/tidy.py <folder>` lists what would go. With `--do` it removes it.

- **What stays:** `README.md`, `report.pdf`, `prices.csv` (the parts list's prices come from it), and the chosen design's `cad/` and `robot/`: CAD, print files, parts list, guides, code and its tests.
- **What goes:** the other concepts, all reviews, the designers' notes, the scorecard and match models, the stage reports.
- The team's brief, parts and printer, and the game's facts, are used again and stay.
- It refuses until everything is committed and pushed. Put the commit it prints in the final message and the lab's `README.md`, so anyone can get the rest back.
- It then lists files that mention something that's gone. Fix those by hand.
- Run `scripts/robot.py` and `scripts/code.py` once more. The numbers must be the same as before.
- Once every team here has finished the game, delete pages that show several teams, such as `teams/<GAME>_3d.html`.

Then send the coach the PDF and stop.
