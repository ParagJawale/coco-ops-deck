"""Emit deck events from Coco's permission gate. Call these around every action; failures never block Coco.

    from coco_events import emit, task
    with task("mobile", "Sending design file to laptop", tier=1):
        linktou.send(...)                     # task.start before, task.end (ok or failed) after
    emit("approval.pending", id=action_id, station="hub", summary="Reply to Priya", tier=2)
    emit("approval.done", id=action_id, approved=True, summary="Reply to Priya")
    emit("brain", brain="backup")

Keep summaries short and generic: they show on screen. Never put message bodies, passwords or file contents here.
"""
import json, os, uuid, urllib.request
from contextlib import contextmanager

DECK_URL = os.environ.get("DECK_URL", "http://127.0.0.1:8787") + "/emit"
DECK_TOKEN = os.environ.get("DECK_TOKEN", "")

def emit(type, **fields):
    body = json.dumps({"type": type, **fields}).encode()
    req = urllib.request.Request(DECK_URL, body, {"Content-Type": "application/json", "Authorization": "Bearer " + DECK_TOKEN})
    try:
        with urllib.request.urlopen(req, timeout=1.5) as r:
            r.read()
            return 200 <= r.status < 300
    except Exception as e:
        emit.last_error = f"{e.__class__.__name__}: {e}"
        return False  # the deck is a window, not a dependency: report, never raise or block the action

emit.last_error = ""

@contextmanager
def task(station, summary, tier=0, id=None):
    id = id or uuid.uuid4().hex[:12]
    emit("task.start", id=id, station=station, summary=summary, tier=str(tier))
    try:
        yield id
    except Exception:
        emit("task.end", id=id, ok=False, summary=summary)
        raise
    emit("task.end", id=id, ok=True, summary=summary)
