# Rookie team, BIOBUZZ, run with Qwen4 (stopped partway)

The same brief and game facts as [rookie-claude](../../rookie-claude/biobuzz/README.md), run unattended by Qwen4-35B-A3B (UD-Q4_K_M) on a laptop with an 8 GB graphics card: 131K context, medium reasoning effort, about 90 tokens/s. The coach stopped it in stage 3 after 18 hours.

| Stage | Time | State |
|---|---|---|
| 1, part B only | 1.3 h | done |
| 2 | 5.3 h | done |
| 3 | 12 h | 12 reviews, prices and 3 of 3 fix rounds done. The first 3D layout is unfinished, and there are no rechecks, scores or `stage3.md` |

| Concept | Average points (low / middle / high) | State |
|---|---|---|
| `hive-tips` | 11 / 19 / 57 | in the running |
| `residue-park` | 12 / 14 / 15 | in the running, but its launcher can't work: see below |
| `flower-claim` | 11, then 7 after its fix round | probably out: the scorecard drops 8 or less |
| `garden-herd` | 4.6 / 5.8 / 6.6 | out by the scorecard |

## Found when comparing the two runs

- **`residue-park` can't shoot.** Its flywheels need about 1183 rpm and turn at the speed of a Core Hex motor, which `hive-tips` and `flower-claim` give as 125 rpm. Its designer and reviewer both said they had no speed for that motor, so it got "fix" and a bench test.
- **The two point estimates differ in two ways.** Qwen allows 38 s for one round of collecting and launching 4 balls, the other run about 14 s. Qwen also stops at 20 balls: 4 pre-loads and the 16 in FLOWERS. The other run launches 32, so it needs balls from elsewhere, such as spilled ones. With the faster times and still 20 balls, Qwen's model gives 31.0 instead of 19.0, against 48.8.

`run_log.txt` is the run's log, with the server's address removed.
