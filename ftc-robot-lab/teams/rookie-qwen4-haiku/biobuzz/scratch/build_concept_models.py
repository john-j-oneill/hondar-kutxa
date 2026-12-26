#!/usr/bin/env python3
"""Build the stage-2 CONCEPTS match models for team rookie / biobuzz from the
shared action_values.json. Parameters are copied verbatim (with their origin
provenance) so every concept is priced with exactly the same numbers. Run from
the repo root:  python3 teams/rookie-qwen4-haiku/biobuzz/scratch/build_concept_models.py
Then run scripts/match_model.py on each output file."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)                      # teams/rookie-qwen4-haiku/biobuzz
AV = json.load(open(os.path.join(BASE, "action_values.json")))
P_ALL = AV["parameters"]

def params(*keys):
    """Copy parameter entries verbatim, in the given order."""
    out = {}
    for k in keys:
        out[k] = dict(P_ALL[k])   # verbatim, origin provenance kept
    return out

PERIODS = dict(AV["periods"])

MODELS = {}

# ---------------------------------------------------------------- hive-tips
# The stage 1 full plan, priced with the shared values: LEAVE in AUTO, then
# collect-and-launch cycles that tip the hive; residue and the CELL give-up
# accounted for. Same route method as the shared launch_cycle plan_template.
MODELS["hive-tips"] = {
    "note": ("hive-tips concept model (stage 2). The stage 1 full plan, priced with the shared "
             "action_values.json entries copied verbatim. Plan: drive off the perimeter wall in AUTO "
             "(LEAVE), then collect-and-shoot cycles in TELEOP that tip the alliance's HIVE; POLLEN "
             "that lands but does not tip is scored as CELL residue at match end; the 6 free CELL "
             "points are given up exactly when at least one TIP happens. Partner robot does nothing. "
             "Every total is an average over many matches played this way ('low' is the pessimistic "
             "case: largest times, smallest rates). Free alliance points not credited here: own GARDEN "
             "4 POLLEN = 4 (untouched, score-08 x score-56); CELL nectar 6 while no TIP happens."),
    "periods": PERIODS,
    "parameters": params(
        "auto_leave_pts", "tip_pts", "teleop_s", "max_control", "supply",
        "cell_free_pts", "cell_left_pts", "collect_s", "drive_s", "align_s",
        "score_s", "return_s", "hit_rate", "first_tip_pollen",
        "later_tip_pollen", "max_trips", "leave_s"),
    "plan": [
        {"period": "auto", "action": "leave_wall", "seconds": "leave_s",
         "points": "auto_leave_pts",
         "note": ("drive off the perimeter wall in the first seconds of AUTO; LEAVE assessed at end "
                  "of AUTO (score-27, score-46). No other AUTO actions: rookie auto is drive-only. "
                  "No firing in AUTO: an early TIP would flip the up CELL and cost the free CELL "
                  "points with no point gain (score-23 keeps the 20 either way)")},
        {"period": "driver", "action": "cycles",
         "let": {
             "cycle_s": "collect_s + drive_s + align_s + score_s + return_s",
             "n_cycles": "min(floor(teleop_s/cycle_s), max_trips)",
             "gathered": "min(n_cycles*max_control, supply)",
             "landed": "gathered*hit_rate",
             "tips_k": "max(0, floor((landed + later_tip_pollen - first_tip_pollen) / later_tip_pollen))",
             "consumed": "first_tip_pollen*min(tips_k, 1) + later_tip_pollen*max(0, tips_k - 1)",
             "remaining": "max(0, landed - consumed)"},
         "seconds": "n_cycles*cycle_s",
         "points": "tips_k*tip_pts",
         "note": ("shared launch_cycle route method (action_values plan_template): each cycle carries "
                  "at most max_control balls (match-51); gathered capped by the 20-ball reachable "
                  "supply; a TIP pays only when enough balls have LANDED for its gaps #1 threshold "
                  "(expected counts, so near a threshold the true average can differ slightly). The "
                  "concept's T-minus launcher inhibit keeps everything at rest for the end assessment "
                  "(score-24) and needs no separate parameter: it fits inside the cycle budget")},
        {"period": "driver", "action": "cell_residue", "seconds": "0",
         "points": "remaining*cell_left_pts",
         "note": ("POLLEN that landed but did not trigger a TIP stays in the upward-facing CELL at "
                  "match end, 2 points each (score-53/34/24). Assumes balls stay put (gaps #8 unknown)")},
        {"period": "driver", "action": "cell_free_given_up",
         "let": {"cell_loss": "min(tips_k, 1)*cell_free_pts"}, "seconds": "0",
         "points": "-cell_loss",
         "note": ("if the hive tips at all, the 3 staged NECTAR in the up CELL (6 free alliance "
                  "points: score-16 x score-53) leave it and are not assumed back (gaps #2), so they "
                  "are subtracted once. If no TIP happens the alliance keeps them: free points, not "
                  "credited to the robot")},
    ],
}

# ---------------------------------------------------------------- residue-park
# LEAVE in AUTO; one visit to the launch spot fires the 4 pre-loads into the
# up CELL (same route method as launch_cycle, minus collect/return: single trip,
# no FLOWER trips); residue is the payout; then PARK and hold to 0:00.
MODELS["residue-park"] = {
    "note": ("residue-park concept model (stage 2). Shared action_values.json entries copied "
             "verbatim. Plan: drive off the wall in AUTO and stop (LEAVE; no firing in AUTO - an "
             "early TIP flips the up CELL and costs the free CELL points, and the strategy fixes "
             "AUTO = leave and stop); in TELEOP make ONE visit to the launch spot and fire the 4 "
             "pre-loads into the upward-facing CELL (shared launch_cycle route method minus "
             "collect_s/return_s: single trip, no FLOWER trips, parks afterwards); balls that land "
             "score as CELL residue at match end; then drive to the LOADING ZONE and hold inside it "
             "until 0:00 (TELEOP PARK). Partner robot does nothing. Every total is an average over "
             "many matches ('low' pessimistic). Free points not credited here: own GARDEN 4 POLLEN = "
             "4 (untouched); CELL nectar 6 - kept, because with at most 4 pre-loads the hive cannot "
             "reach even the optimistic first-TIP threshold after hit_rate (max landed 3.6 < 4)."),
    "periods": PERIODS,
    "parameters": params(
        "auto_leave_pts", "leave_s", "max_control", "supply", "hit_rate",
        "first_tip_pollen", "later_tip_pollen", "tip_pts", "cell_left_pts",
        "cell_free_pts", "drive_s", "align_s", "score_s",
        "teleop_park_pts", "park_s", "hold_s"),
    "plan": [
        {"period": "auto", "action": "leave_wall", "seconds": "leave_s",
         "points": "auto_leave_pts",
         "note": ("timed departure: drive off the wall so the robot no longer contacts it (score-46, "
                  "match-108) inside the leave_s budget, then stop and hold. AUTO PARK deliberately "
                  "not attempted: at pessimistic shared values a combined leave+park needs 38 s > 30 "
                  "s AUTO (action_values park_auto note); recorded as a coach decision, not a claim")},
        {"period": "driver", "action": "fire_preloads",
         "let": {
             "gathered": "min(max_control, supply)",
             "landed": "gathered*hit_rate",
             "tips_k": "max(0, floor((landed + later_tip_pollen - first_tip_pollen) / later_tip_pollen))",
             "consumed": "first_tip_pollen*min(tips_k, 1) + later_tip_pollen*max(0, tips_k - 1)",
             "remaining": "max(0, landed - consumed)"},
         "seconds": "drive_s + align_s + score_s",
         "points": "tips_k*tip_pts",
         "note": ("one visit to the launch spot (~3.75 ft per concept; shared drive/align/score "
                  "times): fire all 4 pre-loads into the up CELL. gathered = min(max_control, supply) "
                  "= 4 (match-51 cap); tips_k uses the same gaps #1 threshold method as the shared "
                  "launch_cycle template, so the model books a TIP only if enough balls land for it. "
                  "No collect_s: nothing is collected - no FLOWER trips. No return_s: the robot parks "
                  "afterwards. Missed balls are never recovered (gaps #8: one-shot supply)")},
        {"period": "driver", "action": "cell_residue", "seconds": "0",
         "points": "remaining*cell_left_pts",
         "note": ("the payout: POLLEN that lands and stays in the up CELL scores 2 each at match end "
                  "(score-53/34/24). Assumes balls stay put in the tilted CELL (gaps #8 unknown - "
                  "this concept's single biggest risk)")},
        {"period": "driver", "action": "cell_free_given_up",
         "let": {"cell_loss": "min(tips_k, 1)*cell_free_pts"}, "seconds": "0",
         "points": "-cell_loss",
         "note": ("accounting step kept from the shared template: the 6 free CELL points are given "
                  "up only if a TIP happens. With 4 pre-loads max landed = 4*0.9 = 3.6 < 4 = best "
                  "first-TIP threshold, tips_k is 0 in every case here, so nothing is given up; the "
                  "alliance keeps its free 6")},
        {"period": "driver", "action": "park_zone", "seconds": "park_s + hold_s",
         "points": "teleop_park_pts",
         "note": ("drive to the LOADING ZONE (23 x 11 in against the wall) and stay at least partly "
                  "inside it until 0:00 (score-50, assessed end of MATCH, score-28); hold_s covers "
                  "rookie drift/adjustment. Launcher disabled while parking")},
    ],
}

# ---------------------------------------------------------------- flower-claim
# LEAVE in AUTO; pre-chime staging leg beside the LZ tile; post-chime one trip:
# 3 queued POLLEN + a NECTAR placed last (top-most = ownership) into one chosen
# FLOWER. collect_s dropped: nothing is collected from a FLOWER bottom.
MODELS["flower-claim"] = {
    "note": ("flower-claim concept model (stage 2). Shared action_values.json entries copied "
             "verbatim. Plan: drive off the wall in AUTO (LEAVE only, no PARK); before the chime, "
             "stage beside the LOADING ZONE tile where a drive-team member places the NECTAR "
             "(match-90/G427 - a human action, not robot time); after the chime, one trip to one "
             "chosen FLOWER carrying 3 queued POLLEN + the NECTAR entering last, so our NECTAR is "
             "the top-most qualifying one of our colour and we own the FLOWER (score-39). Every "
             "element in an owned FLOWER scores 2 (score-55), capped by the gaps #7 capacity. "
             "Nothing enters any FLOWER before the last 60 s (score-36 per G410; gaps.md instruction "
             "kept). collect_s is dropped and stated: no FLOWER-bottom collection in this plan. "
             "Ownership stays binary, not probabilised (action_values.md decision 1); the contest "
             "is the top unmodelled risk. Partner robot does nothing. Totals are averages over many "
             "matches; here every case is the same because no uncertain parameter reaches points. "
             "Free points not credited: own GARDEN 4 POLLEN = 4 (untouched); CELL nectar 6 "
             "(untouched - no launches at any CELL)."),
    "periods": PERIODS,
    "parameters": params(
        "auto_leave_pts", "leave_s", "drive_s", "place_s",
        "max_control", "flower_capacity", "flower_pts"),
    "plan": [
        {"period": "auto", "action": "leave_wall", "seconds": "leave_s",
         "points": "auto_leave_pts",
         "note": ("leave the wall only; no PARK in AUTO - dropped-list #2 keeps it to plays 2/4 "
                  "(strategies.md). Margin at pessimistic times: 22 s of the 30 s AUTO")},
        {"period": "driver", "action": "stage_at_lz", "seconds": "drive_s",
         "points": "0",
         "note": ("pre-chime staging leg: drive to beside the LOADING ZONE tile and wait for the "
                  "human to place the NECTAR there (match-90/G427). Costs drive_s of the 60 s "
                  "pre-chime window (margin 50 s at pessimistic times); nothing enters any FLOWER "
                  "before 1:00 remains (score-36)")},
        {"period": "driver", "action": "claim_trip", "seconds": "drive_s + place_s",
         "points": "min(max_control, flower_capacity)*flower_pts",
         "note": ("post-chime trip = drive_s + place_s per the concept (30/19/11 s of the 60 s "
                  "window; margins 30/41/49). Carries 4 elements = max_control cap exactly (3 hopper "
                  "POLLEN + 1 nest NECTAR, match-51); POLLEN dribble in first, NECTAR enters last so "
                  "it is the top-most qualifying NECTAR of our colour (score-39 ownership). Points = "
                  "elements placed x flower_pts, capped by the gaps #7 FLOWER capacity. UNPRICED: the "
                  "LZ-tile NECTAR scoop into the crescent nest has no shared parameter (concept: "
                  "'rehearsal required'); a ball that bounces off the ring or perches above the "
                  "volume does not count (score-42) and is lost supply. Bottom NECTAR Bonus NOT "
                  "counted in the main case - see match_model_alt_bottom_bonus.json")},
    ],
}

# ---------------------------------------------------------------- garden-herd
# LEAVE in AUTO; one TELEOP pass carrying the 4 pre-loads to own GARDEN, priced
# with the shared herd_to_garden expression verbatim. The concept's
# "deterministic drop" claim is a designer accuracy claim -> alternative file.
MODELS["garden-herd"] = {
    "note": ("garden-herd concept model (stage 2). Shared action_values.json entries copied "
             "verbatim. Plan: drive off the wall in AUTO (LEAVE), carry all 4 pre-loads through the "
             "transition untouched (control = 4, exactly the cap), then in TELEOP make one pass that "
             "puts those 4 POLLEN into our own GARDEN strip; points are priced with the shared "
             "herd_to_garden expression verbatim (garden_share x max_control x garden_pts, gaps "
             "range used exactly as given). The concept replaces pushing with a deterministic drop "
             "and claims garden_share is not consumed by these 4 balls - that is a designer accuracy "
             "claim about its own mechanism (drop scatter unmeasured, X-park tolerance unverified), "
             "so it does NOT enter the main case (scorecard rule 1); it is saved as a labelled "
             "alternative in match_model_alt_deterministic_drop.json. Recovery nudges of loose balls "
             "are priced by garden_share too but are not scheduled: they happen only if needed, and "
             "no count is guaranteed. Partner robot does nothing. Every total is an average over many "
             "matches ('low' pessimistic). Free points not credited: CELL nectar 6 (untouched); own "
             "GARDEN staged 4 POLLEN = 4 - kept in principle, but herding near the strip can knock "
             "them out (score-45); that give-up has no shared rate and is booked as a risk here, not "
             "parameterised (action_values.md decision 2). Balls that miss the band end on tiles "
             "worth nothing and are counted nowhere."),
    "periods": PERIODS,
    "parameters": params(
        "auto_leave_pts", "leave_s", "herd_s", "garden_share",
        "max_control", "garden_pts"),
    "plan": [
        {"period": "auto", "action": "leave_wall", "seconds": "leave_s",
         "points": "auto_leave_pts",
         "note": ("drive off the perimeter wall in AUTO (score-48/46); carry all 4 through the "
                  "transition untouched. Optional repositioning of the remaining AUTO seconds is not "
                  "modelled (no points, no shared time parameter for it)")},
        {"period": "driver", "action": "garden_pass", "seconds": "herd_s",
         "points": "garden_share*max_control*garden_pts",
         "note": ("shared herd_to_garden expression verbatim: one full pass of max_control = 4 balls "
                  "(match-51/G407 cap; herding counts as control, match-98), garden_share is the "
                  "gaps range used exactly as given (0.4/0.7/0.9) multiplied into points, so the "
                  "total is an average over many matches. Supply is the 4 pre-loads (score-10); the "
                  "opponent's GARDEN is never touched (score-44: points go to the GARDEN's own "
                  "alliance). Stops early enough for everything to rest before the end-of-TELEOP "
                  "assessment (score-26/22)")},
    ],
}

# ---------------------------------------------------------------- alternatives
alt_bb = json.loads(json.dumps(MODELS["flower-claim"]))
alt_bb["note"] = ("ALTERNATIVE (labelled, not the main case) for flower-claim: counts the Bottom "
                  "NECTAR Bonus (score-54, 5 pts) on the claim trip. Basis: a lone qualifying NECTAR "
                  "is labelled both TOP and BOTTOM (score-41) and the bonus goes to the alliance with "
                  "the bottom-most scoring NECTAR of its colour (score-38), so one well-placed NECTAR "
                  "can bank it. Not in the main case because ownership/bottom status is contested - "
                  "nothing protects a FLOWER (gaps #4) and an opponent may place in the same last-60 "
                  "s window - and gaps #3 says assume a bottom NECTAR blocks the POLLEN above it. "
                  "Same plan, same shared values otherwise.")
alt_bb["parameters"]["bottom_bonus_pts"] = dict(P_ALL["bottom_bonus_pts"])
for step in alt_bb["plan"]:
    if step["action"] == "claim_trip":
        step["points"] = "min(max_control, flower_capacity)*flower_pts + bottom_bonus_pts"
        step["note"] += " ALTERNATIVE: + bottom_bonus_pts (score-54/38/41), see model note."
MODELS["flower-claim::alt_bottom_bonus"] = alt_bb

alt_drop = json.loads(json.dumps(MODELS["garden-herd"]))
alt_drop["note"] = ("ALTERNATIVE (labelled, not the main case) for garden-herd: the concept's own "
                    "claim that its gravity drop into the 2 in band is deterministic, priced as "
                    "share = 1.0 (garden_share parameter removed so the script cannot see it). NOT "
                    "counted per scorecard rule 1 and C1 anchors: a designer's accuracy claim does "
                    "not enter; drop scatter from the 3.2 in lip and the +/-0.63 in X-park tolerance "
                    "are unmeasured (concept risks 1 and 3), and gaps.md hands the 0.4/0.7/0.9 range "
                    "to every team identically. Shown only to bound what the concept claims.")
alt_drop["parameters"].pop("garden_share")
for step in alt_drop["plan"]:
    if step["action"] == "garden_pass":
        step["points"] = "max_control*garden_pts"
        step["note"] += " ALTERNATIVE: share = 1.0 claim, see model note."
MODELS["garden-herd::alt_deterministic_drop"] = alt_drop

for name, model in MODELS.items():
    concept, _, suffix = name.partition("::")
    d = os.path.join(BASE, "designs", concept, "analysis")
    os.makedirs(d, exist_ok=True)
    fname = "match_model.json" if not suffix else f"match_model_{suffix}.json"
    path = os.path.join(d, fname)
    with open(path, "w") as f:
        json.dump(model, f, indent=1)
        f.write("\n")
    print("wrote", os.path.relpath(path, os.path.dirname(BASE)))