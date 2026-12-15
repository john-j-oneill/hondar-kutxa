"""Download a CSV (e.g. a Google Sheets export URL) to disk and log a preview.

Usage:
    python fetch_sheet.py <csv_export_url> [out.csv]

If no output path is given, the CSV is saved to Logs/downloaded_sheet.csv.
A timestamped log of the fetch is written to the Logs/ directory.
"""

import sys, urllib.request
from pathlib import Path
from datetime import datetime

if len(sys.argv) < 2:
    print('Usage: python fetch_sheet.py <csv_export_url> [out.csv]')
    sys.exit(1)

# Prepare log directory before it is referenced for the default output path
log_dir = Path('Logs')
log_dir.mkdir(exist_ok=True)

url = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else str(log_dir / 'downloaded_sheet.csv')

ts = datetime.now().strftime('%Y%m%d_%H%M%S')
log_file = log_dir / f'fetch_sheet_{ts}.log'

def log(s):
    with open(log_file, 'a', encoding='utf-8') as lf:
        lf.write(s + '\n')

print('Fetching:', url)
log(f'Fetching: {url}')
resp = urllib.request.urlopen(url)
text = resp.read().decode('utf-8')

# save to file
with open(out, 'w', encoding='utf-8') as f:
    f.write(text)

lines = text.splitlines()
print('\nSaved to', out)
log(f'Saved to {out}')
print('\n--- Header and first 10 lines ---')
log('--- Header and first 10 lines ---')
for i, line in enumerate(lines[:11]):
    print(i+1, line)
    log(f'{i+1} {line}')
