Param()

# PowerShell replacement for run_locations.bat
# Usage: run_locations.ps1 [<sheet-csv-url>] [extra args passed to generate_locations.py]

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$LogDir = Join-Path $ScriptDir 'Logs'
if (-not (Test-Path $LogDir)) { New-Item -ItemType Directory -Path $LogDir | Out-Null }
$Timestamp = Get-Date -Format 'yyyyMMdd_HHmmss'
$LogFile = Join-Path $LogDir "run_$Timestamp.log"
"Log started at $Timestamp" | Out-File -FilePath $LogFile -Encoding utf8

# Python command (can be overridden via env var PYCMD)
$PYCMD = if ($env:PYCMD) { $env:PYCMD } else { 'python' }

# Default data file location
$DataFile = Join-Path $LogDir 'downloaded_sheet.csv'

# If first argument is an http(s) URL, treat it as the sheet URL
if ($args.Count -gt 0 -and $args[0] -match '^https?://') {
    $SheetUrl = $args[0]
    $args = $args[1..($args.Count - 1)] 2>$null
}

# Fall back to env var or canonical default
if (-not $SheetUrl) {
    if ($env:SHEET_CSV_URL) { $SheetUrl = $env:SHEET_CSV_URL }
    else { $SheetUrl = 'https://docs.google.com/spreadsheets/d/1qryibixzakbnQbxU_zqtHxTZSmXButwRKPVF6BgyZzU/export?format=csv&gid=0' }
}

if ($SheetUrl) {
    "Downloading sheet from $SheetUrl ..." | Tee-Object -FilePath $LogFile -Append
    try {
        Invoke-WebRequest -Uri $SheetUrl -OutFile $DataFile -UseBasicParsing -ErrorAction Stop
        "Download OK" | Tee-Object -FilePath $LogFile -Append
    } catch {
        "Download failed: $_" | Tee-Object -FilePath $LogFile -Append
        exit 1
    }
}

# Ensure Locations directory exists
$LocationsDir = Join-Path $ScriptDir 'Locations'
if (-not (Test-Path $LocationsDir)) { New-Item -ItemType Directory -Path $LocationsDir | Out-Null }

# Remove existing JSON files for a fresh regenerate
if (Test-Path (Join-Path $LocationsDir '*.json')) {
    "Deleting existing JSON files in $LocationsDir" | Tee-Object -FilePath $LogFile -Append
    Get-ChildItem -Path $LocationsDir -Filter '*.json' -File -ErrorAction SilentlyContinue | Remove-Item -Force -ErrorAction SilentlyContinue
}

# Build python argument string (do not embed backslashes into a -c literal)
$pyArgsList = @('--data', $DataFile, '--template', (Join-Path $ScriptDir 'master_template.json'), '--out', $LocationsDir)
if ($args) { $pyArgsList += $args }

# Export arguments via environment variable to avoid quoting/backslash escapes in the -c string
$env:BATCH_ARGS = 'generate_locations.py ' + ($pyArgsList -join ' ')

"Running generator: $PYCMD -c (import generate_locations; generate_locations.main()) with BATCH_ARGS" | Tee-Object -FilePath $LogFile -Append

# Call Python with a small -c bootstrap that reads BATCH_ARGS and invokes main()
$bootstrap = @"
import os,shlex,sys
sys.path.insert(0, r"$ScriptDir")
extra = os.environ.get("BATCH_ARGS", "")
# Use posix=False so Windows backslashes in paths are preserved
sys.argv = shlex.split(extra, posix=False) if extra else []
from generate_locations import main
main()
"@

$tmpFile = Join-Path $env:TEMP ("run_locations_bootstrap_{0}.py" -f $Timestamp)
$bootstrap | Out-File -FilePath $tmpFile -Encoding utf8
try {
    & $PYCMD $tmpFile 2>&1 | Tee-Object -FilePath $LogFile -Append
    $exitCode = $LASTEXITCODE
} finally {
    Remove-Item -LiteralPath $tmpFile -ErrorAction SilentlyContinue
}
$exitCode = $LASTEXITCODE
"Python exit code: $exitCode" | Tee-Object -FilePath $LogFile -Append
if ($exitCode -ne 0) {
    "Generation failed with exit code $exitCode" | Tee-Object -FilePath $LogFile -Append
    exit $exitCode
}

"Generation succeeded." | Tee-Object -FilePath $LogFile -Append
exit 0
