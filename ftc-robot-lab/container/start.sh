#!/bin/sh
set -e
if [ ! -f /work/ftc-robot-lab/CLAUDE.md ]; then
  echo "Can't find the lab. Map the folder you cloned the repository into to /work." >&2; exit 1
fi
cd /work/ftc-robot-lab
[ $# -gt 0 ] && exec "$@"
if [ -z "$OPENCODE_SERVER_PASSWORD" ]; then
  echo "Set OPENCODE_SERVER_PASSWORD. Without it, anyone on your network could run commands here." >&2; exit 1
fi
python scripts/build_opencode.py
exec opencode serve --hostname 0.0.0.0 --port 4096
