#!/usr/bin/env python3
"""Emit Ops Deck events for Coco's direct (main-agent) work.

The brain-feed sync only sees subagents and approvals, so direct work done
in chat never reached the deck. This helper is the third source:
  direct.py start <station> "<summary>" [tier]   -> task.start, records it
  direct.py end [ok]                             -> task.end for current task
  direct.py status                               -> show current direct task

Direct entries are recorded in the same seen.json the sync uses, with
source "direct", so the sync re-emits task.start every minute (the deck
caps each pose at 90s) and must NOT end them itself; only direct.py end
closes a direct task. Summaries are generic, max 60 chars, never message
bodies, file contents, passwords, or private details.
Stations: server, vaultA, vaultB, mobile, hub, command, lounge.
"""
import json, os, subprocess, sys, time, uuid

SEEN = "/home/hatch/workspace/goals/ops-deck-brain-feed-sync/hidden_files/seen.json"
CURRENT = "/home/hatch/workspace/goals/ops-deck-brain-feed-sync/hidden_files/direct-current.json"
EMIT = "/home/hatch/workspace/coco-ops-deck/brain-feed/emit.sh"
STATIONS = {"server", "vaultA", "vaultB", "mobile", "hub", "command", "lounge"}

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

def cmd_start(args):
    if len(args) < 2:
        print("usage: direct.py start <station> \"<summary>\" [tier]", file=sys.stderr); sys.exit(2)
    station, summary = args[0], args[1][:60]
    if station not in STATIONS:
        print(f"bad station {station}, use one of {sorted(STATIONS)}", file=sys.stderr); sys.exit(2)
    tier = int(args[2]) if len(args) > 2 else 2
    cur = load(CURRENT)
    if cur.get("deck_id"):
        print(f"a direct task is already active: {cur['deck_id']} ({cur.get('summary')}). End it first.", file=sys.stderr); sys.exit(2)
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
    cur = load(CURRENT)
    if not cur.get("deck_id"):
        print("no active direct task", file=sys.stderr); sys.exit(2)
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

def cmd_status(args):
    print(json.dumps(load(CURRENT), indent=2) or "no active direct task")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    {"start": cmd_start, "end": cmd_end, "status": cmd_status}[sys.argv[1]](sys.argv[2:])
