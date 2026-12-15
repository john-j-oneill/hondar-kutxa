# City Models

A template-based system for generating configuration files for [Map2Model](https://map2model.com/), a tool that creates 3D-printable scale models of cities and geographic areas. Each JSON file defines a hexagonal region and model settings (roads, buildings, elevation, etc.) that Map2Model uses to generate a printable STL.

Each location is defined by a hexagonal area polygon specified as a center point and radius; the generation scripts convert these to full polygon coordinates with proper longitude scaling.

## How It Works

There are two ways to provide location data:

**Local CSV (simple):**

1. Edit **city_parameters_input.csv** to define locations (center longitude/latitude, radius)
2. Run **generate_locations.py** to produce per-city JSON files in `Locations/`
3. Use **compare_files.py** to verify generated files against the hand-made references in `Reference_Locations/`

**Google Sheets (live data):**

1. Run **run_locations.ps1** with a Google Sheets CSV export URL (or rely on the
   built-in default URL). It downloads the sheet to `Logs/downloaded_sheet.csv`,
   clears `Locations/`, and regenerates every JSON file.
2. The same hexagon generation logic is used regardless of the data source.

The hexagon vertices are computed with a `cos(latitude)` longitude correction so that the polygon is a regular hexagon in real-world distance, not just in degree-space. The rotation angle is fixed at 60 degrees for all locations.

## Project Structure

```
City_Models/
├── master_template.json          # Shared config (map, roads, buildings, etc.)
├── city_parameters_input.csv     # Per-city center and radius
├── Locations/                    # Generated JSON files (one per city)
├── Reference_Locations/          # Hand-made reference files for validation (do not modify)
├── Logs/                         # Downloaded sheets, reports, run logs (gitignored)
└── *.py / *.ps1                  # Scripts described below
```

## MiniSkylines (Map2Model replacement)

Map2Model has shut down. **generate_miniskylines.py** converts each hexagon in
`Locations/` into a workspace file for [MiniSkylines](https://miniskyline.com/map),
written to `MiniSkylines/<name>.miniskylines.json`. MiniSkylines selects a
rectangle, so each hexagon becomes its bounding box. Every other setting comes
from `miniskylines_template.json`, a workspace exported from the app; to change
the model style, export a new workspace and replace the template.

- **Reads:** `Locations/*.json`, `miniskylines_template.json`
- **Writes:** `MiniSkylines/*.miniskylines.json`
- **CLI:** `python generate_miniskylines.py [--src DIR] [--template FILE] [--out DIR] [--scale FACTOR]`
  (`--scale 2` doubles the width and height of each area around its center)

## Core Scripts

### generate_locations.py

The main generation script. Reads `master_template.json` and a CSV data source, then writes one JSON file per location into `Locations/`. The only field that changes between files is `areaPolygon.coordinates`, which is computed from each city's center, radius, and rotation angle.

The CSV data source can be either a local file or an HTTP(S) URL (such as a Google Sheets CSV export), and the column parsing is flexible (accepts `location`/`Name`, `center_longitude`/`lon`, etc., and can derive center/radius from a raw `areaPolygon.coordinates` ring).

- **Reads:** `master_template.json`, CSV file or URL
- **Writes:** `Locations/*.json`
- **CLI:** `python generate_locations.py [--data CSV_OR_URL] [--template FILE] [--out DIR] [--verbose]`

### compare_files.py

Compares generated `Locations/*.json` files against their references in `Reference_Locations/`. Reports per-vertex coordinate differences in degrees and meters using the Haversine formula.

- **Reads:** `Locations/*.json`, `Reference_Locations/*.json`
- **Writes:** Console output only

### optimize_params.py

Reverse-engineers optimal center, radius, and rotation for each location by minimizing the Haversine distance between generated hexagon vertices and the original polygon vertices. Uses a multi-pass brute-force grid search. Overwrites the CSV with optimized values.

- **Reads:** `Reference_Locations/*.json`
- **Writes:** `city_parameters_input.csv`

### analyze_city_parameters.py

Reads all location JSON files, flattens nested structures, and identifies which parameters vary between cities. Produces a CSV and text summary of the differences.

- **Reads:** `Locations/*.json`
- **Writes:** `Logs/city_parameters_comparison.csv`, `Logs/city_parameters_summary.txt`

### check_rotations.py

Sweeps rotation angles 0–360° for each location to find the optimal rotation, then compares against the current setting. Reports average vertex error and polygon regularity.

- **Reads:** `Reference_Locations/*.json`
- **Writes:** Console output only

## Google Sheets Workflow Scripts

These scripts support pulling location data from a Google Sheets CSV export.

### run_locations.ps1

End-to-end PowerShell runner. Downloads a sheet (URL passed as the first
argument, or the `SHEET_CSV_URL` env var, or a built-in default) to
`Logs/downloaded_sheet.csv`, deletes existing files in `Locations/`, and runs
`generate_locations.py` against the downloaded CSV. All steps are logged to a
timestamped file in `Logs/`.

- **Usage:** `./run_locations.ps1 [<sheet-csv-url>] [extra generate_locations.py args]`

### fetch_sheet.py

Downloads a CSV from a URL to disk and prints/logs a short preview of the header
and first lines. Used to inspect a sheet before generating.

- **Usage:** `python fetch_sheet.py <csv_export_url> [out.csv]`
- **Writes:** the CSV (defaults to `Logs/downloaded_sheet.csv`) and a `Logs/` log

### run_gen_download.py

Convenience runner that generates location files directly from an already
downloaded `Logs/downloaded_sheet.csv`, writing a timestamped log to `Logs/`.

- **Reads:** `Logs/downloaded_sheet.csv`, `master_template.json`
- **Writes:** `Locations/*.json`, `Logs/*.log`

### inspect_bridge.py / list_rows.py

Small debugging helpers for inspecting a downloaded sheet. `inspect_bridge.py`
pretty-prints the raw `Bridgewater` row and its center/radius values;
`list_rows.py` prints every location name that `generate_locations.load_location_data`
successfully parses.

- **Reads:** `Logs/downloaded_sheet.csv`
- **Writes:** Console output only

## Data Files

### city_parameters_input.csv

| Column | Description |
|---|---|
| `location` | City name (matches output filename) |
| `center_longitude` | Hexagon center longitude |
| `center_latitude` | Hexagon center latitude |
| `radius_km` | Hexagon radius in kilometers |

The rotation angle is fixed at 60° for every location (hardcoded in the generator), so it is not a CSV column. The CSV column names are flexible — `generate_locations.py` also accepts common aliases (e.g. `Name`, `lon`, `lat`).


### master_template.json

Contains all shared configuration: map dimensions, elevation, roads, buildings, water features, and other 3D city model generator settings. The `areaPolygon` section is the only part overwritten per location.

### Reference_Locations/

Contains a handful of hand-made JSON files used to validate the hexagon
generation algorithm. These should **not** be modified — they serve as the
ground-truth reference for accuracy comparisons (`compare_files.py`,
`optimize_params.py`, `check_rotations.py`). The set is intentionally small and
is not expected to match the full list of generated locations.

## Credits

All code in this project was written by GitHub Copilot (Claude Opus 4.6).
