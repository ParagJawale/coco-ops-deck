"""Emit one deck event from stdin JSON. Token stays on this VPS (read from deck.env)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for line in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "deck.env")):
    k, _, v = line.strip().partition("=")
    if k and v:
        os.environ.setdefault(k, v)
from coco_events import emit
ev = json.load(sys.stdin)
if emit(ev.pop("type"), **ev):
    print("ok", ev.get("id"))
else:
    print("deck did not accept the event:", emit.last_error or "unknown error", file=sys.stderr)
    sys.exit(1)   # callers (emit.sh, direct.py, the sync's fail streak) now see the failure
