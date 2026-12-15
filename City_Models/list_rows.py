"""Debugging helper: list the location names parsed from a downloaded sheet.

Runs generate_locations.load_location_data over Logs/downloaded_sheet.csv with
verbose logging and prints every location name that was successfully parsed.
"""

from generate_locations import load_location_data
rows = load_location_data('Logs/downloaded_sheet.csv', verbose=True)
print('\nLoaded names:')
for r in rows:
    print('-', r['name'])
