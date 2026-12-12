"""Real telemetry for the Ops Deck: CPU from load average, devices from Tailscale.
Runs from cron every 5 minutes. Never blocks anything; emit() already gives up after 1.5s.
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for line in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "deck.env")):
    k, _, v = line.strip().partition("=")
    if k and v:
        os.environ.setdefault(k, v)
from coco_events import emit

def main():
    with open("/proc/loadavg") as f:
        load1 = float(f.read().split()[0])
    cpu = round(min(100.0, load1 / os.cpu_count() * 100), 1)
    try:
        st = json.loads(subprocess.check_output(["tailscale", "status", "--json"], timeout=10))
        peers = st.get("Peer", {}) or {}
        online = sum(1 for p in peers.values() if p.get("Online"))
        total = len(peers)
    except Exception:
        online, total = 0, 0
    ok = emit("heartbeat", cpu=cpu, devices=online + 1, devicesTotal=total + 1)
    print(f"heartbeat cpu={cpu} devices={online + 1}/{total + 1}" + ("" if ok else f" NOT DELIVERED: {emit.last_error}"))
    if not ok:
        sys.exit(1)

if __name__ == "__main__":
    main()
