# Independent piece trace for the full plan, worked from the facts by hand logic.
import math

cases = {
    #  collect drive align score return hit first later
    "low":  (16, 10, 10, 16, 8, 0.5,  15, 21),
    "mid":  (10,  7,  6, 10, 5, 0.75,  8, 12),
    "high": ( 6,  5,  3,  6, 3, 0.9,   4,  7),
}
SUPPLY = 20          # 4 preloads (score-10) + 16 flower (score-06/07)
MAX_HOLD = 4         # match-51/G407
MAX_TRIPS = 5

for c, (collect, drive, align, score, ret, hr, first, later) in cases.items():
    cycle = collect + drive + align + score + ret
    n = min(120 // cycle, MAX_TRIPS)          # trips that fit in teleop, capped
    gathered = min(n * MAX_HOLD, SUPPLY)      # balls actually held over the match
    landed = gathered * hr
    k = 0                                     # tips: largest k with landed >= first + (k-1)*later
    while landed >= first + k * later:
        k += 1
    consumed = (first if k >= 1 else 0) + later * max(0, k - 1)
    remaining = max(0.0, landed - consumed)
    pts = 3 + 20 * k + 2 * remaining - (6 if k >= 1 else 0)
    print(f"{c}: cycle={cycle}s trips={n} gathered={gathered:g} "
          f"(= 4 preloads + {gathered-4:g} from flowers, supply {SUPPLY}) "
          f"landed={landed:g} tips={k} consumed={consumed:g} residue_balls={remaining:g} "
          f"-> 3 LEAVE + {20*k} TIPS + {2*remaining:g} residue - {6 if k>=1 else 0} free = {pts:g}")

print()
# Worst-unknown check: first_tip_pollen is the biggest swing; worst (pessimistic) = 15, rest mid.
landed, first, later = 12 * 0.75, 15, 12
k = 0
while landed >= first + k * later:
    k += 1
remaining = max(0.0, landed - ((first if k >= 1 else 0) + later * max(0, k - 1)))
pts = 3 + 20 * k + 2 * remaining - (6 if k >= 1 else 0)
print(f"Worst-unknown total (mid plan but first_tip_pollen=15): landed={landed:g} tips={k} "
      f"residue_balls={remaining:g} -> total {pts:g}")

# md's ceiling claim: perfect accuracy, friendliest thresholds 4/7/7, only 20 balls of supply
landed, first, later = 20.0, 4, 7
k = 0
while landed >= first + k * later:
    k += 1
remaining = landed - ((first if k >= 1 else 0) + later * max(0, k - 1))
print(f"Ceiling check (all 20 land, thresholds 4/7/7): tips={k} residue_balls={remaining:g} "
      f"-> 3 + {20*k} + {2*remaining:g} - 6 = {3 + 20*k + 2*remaining - 6:g}")

# md's one-TIP-vs-residue claim at mid thresholds: "at L=9, one-TIP path 16 vs residue-only 18"
L, first = 9, 8
one_tip = 20 - 6 + (L - first) * 2
residue_only = L * 2
print(f"One-TIP vs residue at L=9, first=8: one-TIP {one_tip} vs residue-only {residue_only} "
      f"(difference {one_tip - residue_only}); formula 14-2*first = {14 - 2*first}")

# Simple plan sanity
print()
for c, (leave, park, hold) in {"low": (8, 20, 10), "mid": (5, 14, 5), "high": (3, 8, 2)}.items():
    print(f"simple {c}: LEAVE 3 + PARK 5 = 8; auto {leave}s of 30; driver {park+hold}s of 120")
