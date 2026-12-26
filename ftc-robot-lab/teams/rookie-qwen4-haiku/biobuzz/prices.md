# BIOBUZZ prices: hive-tips and residue-park

Prices are US dollars, ex-tax, per pack as the pack is sold. Vendor prices are from revrobotics.com product pages (per-option prices read from the store's own option endpoint). Filament uses the $20/kg assumption from the brief request. Lines are in `prices.csv`; script at `/tmp/claude-0/s/510045132956/scratchpad/qh/tools/totals.py`.

## Totals

| | hive-tips | residue-park |
|---|---|---|
| Motors and servos (priced lines) | $214.50 | $265.00 |
| Other bought parts (priced lines) | $665.00 | $574.76 |
| Filament (3.0 kg hive; 1.386 kg residue, at $20/kg) | $60.00 | $27.72 |
| **Total, no starter kit** | **$939.50** | **$867.48** |
| Starter kit ($695) plus the lines it does not cover | $1,231.75 | $1,164.23 |

The no-kit total is cheaper on the named lines for both. The kit only wins if its unnamed lots (hex hubs, bearings, pillow blocks, collars, extrusions, C-channel, flap and spare wheels) are worth more than about $292 (hive-tips) or $297 (residue-park) at these prices. The concept files give no quantities for those lots, so this is not settled. Treat the no-kit totals as a floor.

Filament at vendor prices (Bambu PLA $14.99/kg, PETG $13.99/kg) would be lower; the $20/kg assumption was used as instructed.

## Lines without a price

- **am-5851** POLLEN ball, both concepts (hive-tips 6, residue-park 8). andymark.com is blocked to this session (proxy 403, DNS failure). A search snippet showed "am-5851_preview" (FTC 2026-27 game preview pack) at $5.50, contents unconfirmed, so not used.
- **am-5852** POLLEN element, hive-tips. Named in the concept, quantity not stated. Not in totals.
- **In-line fuse holder** (residue-park). COTS, no part number in the concept. Not picked, since the concept leaves it open and no ordinary part was chosen. Not in totals.
- **Kit-covered lots** in hive-tips with no quantity in the concept (hubs, pillow blocks, bearings beyond those listed, extrusions, C-channel, spare flap and omni wheels). Priced only through the kit.

## Hard to buy

- am-5851 is only on AndyMark, which this session cannot reach. Check that page before counting balls.
- Fuse BP/ATM-20-RP is priced from a retailer search result, not a vendor page (other sellers $2.93 to $7.49 per pack).

## Changes to prices.csv

- Removed garden-herd-only rows and REV-41-1349-PK4 (residue-park no longer uses 135 mm shafts). Dropped garden-herd from every `used_by`.
- Added rows: REV-41-1331-PK8, REV-41-1334-PK4, REV-41-1338-PK4, REV-41-1339-PK4, REV-41-1365, REV-41-2150-PK4, am-5852.
- Filled blank prices from product pages: REV-41-1190-PK2 $31.00, REV-41-1354-PK2 $12.50, REV-41-1347-PK4 $12.50, REV-41-1362-PK4 $23.25, REV-41-1326-PK12 $5.00, REV-41-1327-PK10 $9.75 (pack prices, from the variant endpoint, not the range shown on the page).
- Counts corrected: REV-41-1600 residue-park 4 (was 2); REV-41-3334 hive-tips 1 (was 2); REV-41-1326 residue-park 2 (was 4); REV-41-1327 residue-park 2 (was 4); REV-41-1267 unchanged.
- Residue-park removed from REV-41-1300 (Core Hex dropped in rev 3) and REV-41-1335-PK4 (60T gears dropped in rev 3).
- Hive-tips added to REV-41-1190-PK2, REV-41-1362-PK4 and REV-31-1302 (battery; the concept buys it).

## Open items

- The 1600 kit reportedly includes cartridges; the vendor page says it "comes with UltraPlanetary Cartridges" but does not list them. If the kit holds a 5:1, hive-tips needs fewer than 4 REV-41-1603 (saves $12.50 each).
- flower-claim: its lines were left alone, except for the shared rows that now have a price or lose a residue-park or garden-herd tag (REV-41-1354, 1326, 1327, 1362, 1300, 1335, FIT0224).
- Filament densities were not re-checked in this pass.
