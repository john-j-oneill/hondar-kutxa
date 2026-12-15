"""Debugging helper: print the raw 'Bridgewater' row from a downloaded sheet.

Reads Logs/downloaded_sheet.csv and pretty-prints the matching row plus the
raw center/radius values, useful for diagnosing column-name or parsing issues.
"""

import csv, pprint

with open('Logs/downloaded_sheet.csv', encoding='utf-8') as f:
    r = csv.DictReader(f)
    found = False
    for i, row in enumerate(r, start=1):
        name = row.get('Name') or row.get('name') or row.get('location')
        if name and name.strip() == 'Bridgewater':
            print('Row', i)
            pprint.pprint(row)
            keys = list(row.keys())
            print('Keys:', keys)
            print('center_longitude raw:', repr(row.get('center_longitude')))
            print('center_latitude raw:', repr(row.get('center_latitude')))
            print('radius_km raw:', repr(row.get('radius_km')))
            found = True
            break
    if not found:
        print('Bridgewater row not found')
