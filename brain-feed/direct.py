#!/usr/bin/env python3
"""Emit Ops Deck events for Coco's direct (main-agent) work.

The brain-feed sync only sees subagents and approvals, so direct work done
in chat never reached the deck. This helper is the third source:
  direct.py start <station> "<summary>" [tier]   -> task.start, records it
  direct.py end [ok] [deck_id]                   -> task.end for current task
  direct.py status                               -> show current direct task

Only one direct task can be active at a time (single direct-current.json,
shared across chats). A start while a fresh task is active is refused, so
callers must check the exit code and the printed deck_id, never hide stderr.
A task left active over 90 minutes is stale (its chat ended without calling
end): start closes it first, then starts the new one, instead of silently
blocking every later task. Passing deck_id to end refuses to close a
different chat's task. Caught 2026-12-13: a resume fetch never reached the
deck because a 5-hour-old task was still active and the refusal was hidden.

Direct entries are recorded in the same seen.json the sync uses, with
source "direct", so the sync re-emits task.start every minute (the deck
caps each pose at 90s) and must NOT end them itself; only direct.py end
closes a direct task. Summaries are generic, max 60 chars, never message
bodies, file contents, passwords, or private details.
Stations: server, vaultA, vaultB, mobile, hub, command, lounge.
"""
import json, os, subprocess, sys, time, uuid
from pathlib import Path
import config

CFG = config.load()
SEEN = os.path.join(CFG["STATE_DIR"], "seen.json")
CURRENT = os.path.join(CFG["STATE_DIR"], "direct-current.json")
EMIT = str(Path(__file__).resolve().parent / "emit.sh")
STATIONS = {"server", "vaultA", "vaultB", "mobile", "hub", "command", "lounge"}
STALE_AFTER = 90 * 60  # seconds; older active direct task = abandoned

def load(path):
    try:
        with open(path) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(data, f, indent=2, sort_keys=True)

def emit(event):
    r = subprocess.run([EMIT, json.dumps(event)], capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        print(f"emit failed rc={r.returncode}: {r.stdout[-500:]} {r.stderr[-500:]}", file=sys.stderr)
        sys.exit(1)
    print("emitted:", json.dumps(event))

def close_current(cur, ok=True):
    deck_id = cur["deck_id"]
    emit({"type": "task.end", "id": deck_id, "summary": cur.get("summary", ""), "ok": ok})
    seen = load(SEEN)
    if deck_id in seen:
        seen[deck_id]["status"] = "ended"
        save(SEEN, seen)
    try:
        os.remove(CURRENT)
    except FileNotFoundError:
        pass
    print("ended:", deck_id, "ok:", ok)

def cmd_start(args):
    if len(args) < 2:
        print("usage: direct.py start <station> \"<summary>\" [tier]", file=sys.stderr); sys.exit(2)
    station, summary = args[0], args[1][:60]
    if station not in STATIONS:
        print(f"bad station {station}, use one of {sorted(STATIONS)}", file=sys.stderr); sys.exit(2)
    tier = int(args[2]) if len(args) > 2 else 2
    cur = load(CURRENT)
    if cur.get("deck_id"):
        age = int(time.time()) - int(cur.get("started_at") or 0)
        if age > STALE_AFTER:
            print(f"closing stale direct task {cur['deck_id']} ({cur.get('summary')}, "
                  f"active {age // 60} min) before starting the new one", file=sys.stderr)
            close_current(cur, ok=True)
        else:
            print(f"a direct task is already active: {cur['deck_id']} ({cur.get('summary')}, "
                  f"active {age // 60} min). End it first.", file=sys.stderr); sys.exit(2)
    deck_id = "direct-" + uuid.uuid4().hex[:8]
    emit({"type": "task.start", "id": deck_id, "station": station, "summary": summary, "tier": tier})
    seen = load(SEEN)
    seen[deck_id] = {"deck_id": deck_id, "station": station, "summary": summary,
                     "tier": tier, "status": "active", "seen_at": int(time.time()), "source": "direct"}
    save(SEEN, seen)
    save(CURRENT, {"deck_id": deck_id, "station": station, "summary": summary,
                   "tier": tier, "started_at": int(time.time())})
    print("deck_id:", deck_id)

def cmd_end(args):
    ok = True if not args else args[0].lower() not in ("0", "false", "no", "fail")
    expect = args[1] if len(args) > 1 else None
    cur = load(CURRENT)
    if not cur.get("deck_id"):
        print("no active direct task", file=sys.stderr); sys.exit(2)
    if expect and expect != cur["deck_id"]:
        print(f"refusing to end {cur['deck_id']} ({cur.get('summary')}): "
              f"caller expected {expect}, that task belongs to another chat", file=sys.stderr)
        sys.exit(2)
    close_current(cur, ok=ok)

def cmd_status(args):
    print(json.dumps(load(CURRENT), indent=2) or "no active direct task")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    {"start": cmd_start, "end": cmd_end, "status": cmd_status}[sys.argv[1]](sys.argv[2:])
