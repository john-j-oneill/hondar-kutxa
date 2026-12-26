# Verify md's distance table against field.md coordinates (inches -> ft)
import math
spots = {"audience": (-12.75, -67), "far": (-12.75, 67)}   # ~4 ft beyond opening lower edge ~19 in from Y=0
srcs = {"FLOWER audience (+24,-69)": (24, -69), "FLOWER left (-69,-24)": (-69, -24),
        "FLOWER far (-24,+69)": (-24, 69), "FLOWER right (+69,+24)": (69, 24),
        "red GARDEN centre (-60.5,-71)": (-60.5, -71), "blue GARDEN centre (+60.5,+71)": (60.5, 71),
        "LOADING ZONE centre (-66.5,+36)": (-66.5, 36)}
md = {"FLOWER audience (+24,-69)": (3.1, 11.7), "FLOWER left (-69,-24)": (5.9, 8.9),
      "FLOWER far (-24,+69)": (11.4, 1.0), "FLOWER right (+69,+24)": (10.2, 7.7),
      "red GARDEN centre (-60.5,-71)": (4.0, 12.2), "blue GARDEN centre (+60.5,+71)": (13.0, 6.1),
      "LOADING ZONE centre (-66.5,+36)": (9.7, 5.2)}
for name, (x, y) in srcs.items():
    got = tuple(round(math.dist((x, y), s) / 12, 1) for s in spots.values())
    print(f"{name}: computed {got}, md says {md[name]}", "OK" if got == md[name] else "MISMATCH")

# staged pollen total: score-05 says 40 = 16 preloads + 16 flowers + 8 gardens
print("\npollen total check:", 4*4, "preloads +", 4*4, "flowers +", 4+4, "gardens =", 16+16+8, "(score-05 says 40)")
# nectar per alliance: score-15 says 8 = 5 alliance area (score-17) + 3 up-cell (score-16)
print("nectar check: 5 + 3 =", 5+3, "(score-15 says 8)")
