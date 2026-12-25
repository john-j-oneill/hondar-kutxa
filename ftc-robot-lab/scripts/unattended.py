#!/usr/bin/env python3
"""Run every stage in OpenCode with nobody watching. Works for any game and team.

    python3 scripts/unattended.py <TEAM> <GAME> [--to N]

The coach approves everything in advance. Each stage gets a new session, and one that stops early is sent back.
Stages whose report already exists are skipped, so running the same command again carries on.
Nothing is committed or tidied away. After each stage a copy of the team's folder goes in ~/unattended/, with the log.
teams/<TEAM>/coach_notes.md, if there is one, goes into every prompt.
"""
import json, os, signal, subprocess, sys, tarfile, threading, time, urllib.error, urllib.request
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
TRIES, IDLE = 6, 3600           # tries per stage; seconds without any saved progress before a restart
DB = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local/share") / "opencode"

args = sys.argv[1:]
last = 7
if "--to" in args:
    i = args.index("--to")
    last = int(args[i + 1])
    del args[i:i + 2]
if len(args) != 2:
    sys.exit(__doc__)
team, game = args
home = LAB / "teams" / team / game
for need in (LAB / "teams" / team / "brief.md", LAB / "games" / game / "manual/text"):
    if not need.exists():
        sys.exit(f"missing {need.relative_to(LAB)}")
if not list((LAB / "games" / game / "facts").glob("*.jsonl")):
    sys.exit(f"games/{game} has no facts yet: run stage 1 part A first")
out = Path.home() / "unattended" / f"{team}-{game}"
out.mkdir(parents=True, exist_ok=True)
log = open(out / "log.txt", "a")
done = {n: home / ("stage1.md" if n == 1 else "report.pdf" if n == 7 else f"designs/stage{n}.md") for n in range(1, 8)}

ENV = {**os.environ, "OPENCODE_CONFIG_CONTENT": json.dumps(
    {"permission": {"websearch": "allow", "webfetch": "allow", "question": "deny", "doom_loop": "deny"}})}


def say(text):
    for f in (sys.stdout, log):
        print(time.strftime("%a %H:%M  ") + text, file=f, flush=True)


def prompt(n):
    f = done[n].relative_to(LAB)
    notes = LAB / "teams" / team / "coach_notes.md"
    return "\n".join([
        f"GAME = {game}", f"TEAM = {team}", "",
        f"Read CLAUDE.md, then run stage {n} by following pipeline/stage{n}.md. Do only this stage.",
        *(["Part A is already done for this game, so do part B only."] if n == 1 else []),
        "Run agents one at a time. Wait for each to finish before starting the next.", "",
        "THIS IS AN UNATTENDED RUN. The coach is asleep and nobody will answer.",
        "- The coach approves every finished stage in advance, the scorecard as written, and your own recommendation where a stage asks for a pick.",
        "- Go on without physical test results. Never make any up: say they're untested.",
        "- Where the pipeline says to ask the coach, choose what best fits the brief and the facts. List each choice in the "
        "stage's report under \"Decided without the coach\".",
        "- If a part file or size can't be found, mark it assumed and go on.",
        "- Don't commit, push or run scripts/tidy.py with --do, even where the stage says to. Don't delete earlier stages' files.",
        "- Some of this stage may already be done. Look before starting, and don't redo finished work.",
        f"- The stage is finished when {f} exists and is complete. Write it last.",
        *(["", "The coach's notes:", notes.read_text().strip()] if notes.exists() else [])])


def wait_for_model():
    """If the model runs on our own server, wait until it answers."""
    try:
        cfg = json.loads((Path.home() / ".config/opencode/opencode.json").read_text())
        o = cfg["provider"][os.environ["LAB_MODEL_MAIN"].split("/")[0]]["options"]
        req = urllib.request.Request(o["baseURL"].rstrip("/") + "/models", headers={"Authorization": f"Bearer {o.get('apiKey', '')}"})
    except (OSError, KeyError, ValueError):
        return
    told = False
    while True:
        try:
            urllib.request.urlopen(req, timeout=20).read()
            return
        except urllib.error.HTTPError as e:
            sys.exit(f"the model server refused us: {e}")
        except OSError as e:
            if not told:
                say(f"the model server doesn't answer ({e}). Trying again every minute.")
            told = True
            time.sleep(60)


def newest():
    return max((p.stat().st_mtime for p in DB.glob("opencode*.db*")), default=0)


def opencode(text, session):
    """One go. Returns the session's id."""
    cmd = ["opencode", "run", "--auto", "--format", "json", *(["--session", session] if session else []), text]
    p = subprocess.Popen(cmd, cwd=LAB, env=ENV, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT, text=True, start_new_session=True)
    start, over = time.time(), threading.Event()

    def watch():
        while not over.wait(30):
            if time.time() - max(start, newest()) > IDLE:
                say("no progress for an hour, restarting")
                os.killpg(p.pid, signal.SIGKILL)
                return

    threading.Thread(target=watch, daemon=True).start()
    for line in p.stdout:
        try:
            e = json.loads(line)
        except ValueError:
            if line.strip():
                say("  " + line.strip()[:300])
            continue
        session = e.get("sessionID") or session
        part = e.get("part") or {}
        if e.get("type") == "text":
            say("  " + part.get("text", "").strip()[:1500])
        elif e.get("type") == "tool_use":
            st = part.get("state") or {}
            what = (st.get("input") or {}).get("description") or st.get("title") or ""
            say(f"  [{part.get('tool')}] {what}"[:200] + (" FAILED" if st.get("status") == "error" else ""))
        elif e.get("type") == "error":
            say("  ERROR " + json.dumps(e.get("error"))[:400])
    p.wait()
    over.set()
    return session


subprocess.run([sys.executable, "scripts/build_opencode.py"], cwd=LAB, check=True)
for n in range(1, last + 1):
    if done[n].exists():
        say(f"stage {n} is already done")
        continue
    began, session = time.time(), None
    for go in range(1, TRIES + 1):
        wait_for_model()
        say(f"=== stage {n}, try {go}")
        if session and go % 3 != 1:         # every third go starts a fresh session
            text = (f"Stage {n} isn't finished: {done[n].relative_to(LAB)} doesn't exist. Nobody is here to answer. "
                    "Look at which files exist, then carry on from there and finish the stage.")
        else:
            session, text = None, prompt(n)
        session = opencode(text, session)
        if done[n].exists():
            break
        time.sleep(min(60, 10 * go))
    else:
        say(f"STOPPED: stage {n} didn't finish in {TRIES} tries. Run the same command to try again.")
        sys.exit(1)
    with tarfile.open(out / f"after-stage{n}.tgz", "w:gz") as t:
        t.add(home, f"{team}/{game}")
    say(f"=== stage {n} done in {(time.time() - began) / 3600:.1f} h")
say("ALL DONE")
