"""Generate location JSON files from a previously downloaded sheet.

Convenience runner that calls generate_locations.generate_locations using
Logs/downloaded_sheet.csv as the data source and writes a timestamped log to
the Logs/ directory. Use run_locations.ps1 to download the sheet first.
"""

from pathlib import Path
from generate_locations import generate_locations
from datetime import datetime

script_dir = Path('.').resolve()
template_path = script_dir / 'master_template.json'
csv_source = 'Logs/downloaded_sheet.csv'
locations_dir = script_dir / 'Locations'

# Run generation
count = generate_locations(template_path, csv_source, locations_dir, verbose=True)
msg = f'Created {count} files'
print(msg)

# Write a small log in Logs/
log_dir = script_dir / 'Logs'
log_dir.mkdir(exist_ok=True)
ts = datetime.now().strftime('%Y%m%d_%H%M%S')
log_file = log_dir / f'run_gen_download_{ts}.log'
with open(log_file, 'w', encoding='utf-8') as lf:
	lf.write(msg + '\n')
