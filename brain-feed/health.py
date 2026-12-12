#!/usr/bin/env python3
"""Probe Coco ecosystem connections cheaply and emit one deck "health" event.

Usage: health.py [--print]   (--print shows the JSON and does not emit)
Every probe has a short timeout and fails soft. Windows-MCP is probed at
most every 5 minutes and cached; everything else is local or one SSH call.
Connector accounts (Gmail etc.) are shown grey: configured, not probed,
so their APIs are never hammered. The deck token never leaves the VPS:
emission goes through emit.sh like every other deck event.
"""
import json, os, socket, subprocess, sys, time, urllib.request, urllib.error
from pathlib import Path
import config

HERE = Path(__file__).resolve().parent
CFG = config.load()
CACHE = HERE / ".health-cache.json"
SEEN = Path(CFG["STATE_DIR"]) / "seen.json"
NOW = int(time.time() * 1000)


def item(id, name, status, detail, at=None):
    return {"id": id, "name": name, "status": status,
            "detail": detail[:110], "checkedAt": at or NOW}


def tunnel_proxy():
    p = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy") or ""
    return p.rsplit(":", 1)[0] + ":3130" if ":" in p else ""


def http_probe(url, timeout=6):
    """Any HTTP response (even 401) means reachable. Returns (ok, detail)."""
    proxy = tunnel_proxy()
    if not proxy:
        return None, "tunnel proxy not available in this run"
    opener = urllib.request.build_opener(
        urllib.request.ProxyHandler({"http": proxy, "https": proxy}))
    t = time.time()
    try:
        with opener.open(url, timeout=timeout) as r:
            return True, f"HTTP {r.status} in {round((time.time()-t)*1000)} ms"
    except urllib.error.HTTPError as e:
        return True, f"reachable, HTTP {e.code} (auth required)"
    except Exception as e:
        return False, f"no answer ({type(e).__name__})"


def vps_probe():
    """One SSH call: deck, heartbeat age, BTC bot, voice server, tailscale."""
    d, bot, voice = CFG["VPS_DECK_DIR"], CFG.get("BOT_PROCESS", ""), CFG.get("VOICE_PROCESS", "")
    remote = (
        "echo deck_svc=$(systemctl is-active coco-deck 2>/dev/null);"
        "echo deck_health=$(curl -s -m 3 http://127.0.0.1:8787/health);"
        f"echo hb_age=$(( $(date +%s) - $(stat -c %Y {d}/server/heartbeat.log 2>/dev/null || echo 0) ));"
        f"echo hb_last=$(tail -1 {d}/server/heartbeat.log 2>/dev/null);"
        + (f"echo btc=$(pgrep -fc '{bot}' || true);" if bot else "")
        + (f"echo voice=$(pgrep -fc '{voice}' || true);" if voice else "") +
        "tailscale status --json 2>/dev/null | python3 -c \"import json,sys;"
        "d=json.load(sys.stdin);p=d.get('Peer',{});"
        "print('ts_online=%d'%sum(1 for x in p.values() if x.get('Online')));"
        "print('ts_total=%d'%len(p))\" 2>/dev/null"
    )
    cmd = config.ssh_base(CFG) + [remote]
    out = subprocess.run(cmd, capture_output=True, text=True, timeout=40).stdout
    kv = {}
    for line in out.splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            kv[k.strip()] = v.strip()
    return kv


def windows_mcp_probe():
    cache = {}
    try:
        cache = json.loads(CACHE.read_text())
    except Exception:
        pass
    prev = cache.get("windows_mcp") or {}
    if prev.get("at") and time.time() - prev["at"] < 300:
        return item("windows-mcp", "PC Windows-MCP", prev["status"],
                    prev["detail"] + " (cached)", int(prev["at"] * 1000))
    run = Path(CFG.get("WINDOWS_MCP_RUN", "")) if CFG.get("WINDOWS_MCP_RUN") else None
    if not run or not run.exists():
        return item("windows-mcp", "PC Windows-MCP", "grey", "not configured on this machine")
    t = time.time()
    try:
        r = subprocess.run([str(run), "list-tools"], capture_output=True,
                           text=True, timeout=30)
        ok = r.returncode == 0 and "PowerShell" in r.stdout
        status = "ok" if ok else "bad"
        detail = (f"list-tools answered in {round(time.time()-t)}s" if ok
                  else "list-tools failed, PC may be off or asleep")
    except Exception as e:
        status, detail = "bad", f"no answer ({type(e).__name__}), PC may be off"
    cache["windows_mcp"] = {"at": time.time(), "status": status, "detail": detail}
    try:
        CACHE.write_text(json.dumps(cache))
    except Exception:
        pass
    return item("windows-mcp", "PC Windows-MCP", status, detail)


def main():
    items = []

    # --- VPS bundle (deck, heartbeat, bot, voice, tailscale) ---
    try:
        kv = vps_probe()
    except Exception:
        kv = {}
    if kv:
        decks = ""
        try:
            decks = f", {json.loads(kv.get('deck_health','{}')).get('decks','?')} deck(s) open"
        except Exception:
            pass
        ok = kv.get("deck_svc") == "active" and '"ok":true' in kv.get("deck_health", "")
        items.append(item("deck", "Ops Deck server", "ok" if ok else "bad",
                          f"service {kv.get('deck_svc','?')}{decks}"))
        try:
            age = int(kv.get("hb_age", "99999"))
        except ValueError:
            age = 99999
        hb = kv.get("hb_last", "")
        cpu = hb.split("cpu=")[1].split()[0] if "cpu=" in hb else "?"
        dev = hb.split("devices=")[1].split()[0] if "devices=" in hb else "?"
        items.append(item("vps-heartbeat", "VPS heartbeat",
                          "ok" if age < 600 else "warn" if age < 1800 else "bad",
                          f"last beat {age//60}m ago, CPU {cpu}%, devices {dev} online"
                          if age < 3600 else "no recent beat"))
        items.append(item("btc-bot", "BTC bot (VPS)",
                          "ok" if kv.get("btc", "0") not in ("0", "") else "bad",
                          "live bot process running" if kv.get("btc", "0") not in ("0", "")
                          else "bot process not found"))
        items.append(item("voice-server", "Coco call voice server",
                          "ok" if kv.get("voice", "0") not in ("0", "") else "bad",
                          "process running on the VPS" if kv.get("voice", "0") not in ("0", "")
                          else "voice server process not found"))
        if "ts_total" in kv:
            on, tot = kv.get("ts_online", "?"), kv.get("ts_total", "?")
            items.append(item("tailscale", "Tailscale devices",
                              "ok" if on == tot else "warn",
                              f"{on} of {tot} devices online"))
    else:
        for id, name in [("deck", "Ops Deck server"), ("vps-heartbeat", "VPS heartbeat"),
                         ("btc-bot", "BTC bot (VPS)"), ("voice-server", "Coco call voice server"),
                         ("tailscale", "Tailscale devices")]:
            items.append(item(id, name, "bad", "VPS unreachable over SSH"))

    # --- Brain feed sync state ---
    try:
        seen = json.loads(SEEN.read_text())
        streak = seen.get("emit_fail_streak", 0)
        active = sum(1 for v in seen.values()
                     if isinstance(v, dict) and v.get("status") == "active")
        items.append(item("brain-feed", "Brain feed sync",
                          "ok" if streak == 0 else "warn",
                          f"{active} active task(s), emit fail streak {streak}"))
    except Exception:
        items.append(item("brain-feed", "Brain feed sync", "warn", "state file unreadable"))

    # --- Task bridge on this VM ---
    try:
        port = int(CFG.get("TASK_BRIDGE_PORT", "8765"))
        s = socket.create_connection(("127.0.0.1", port), timeout=3)
        s.close()
        items.append(item("task-bridge", "Task bridge", "ok", "listening"))
    except Exception:
        items.append(item("task-bridge", "Task bridge", "bad", "nothing listening"))

    # --- PC side ---
    items.append(windows_mcp_probe())
    ok, detail = http_probe(CFG["LINKTOU_HEALTH_URL"]) if CFG.get("LINKTOU_HEALTH_URL") else (None, "not configured")
    items.append(item("linktou-bridge", "Linktou bridge (PC)",
                      "grey" if ok is None else "ok" if ok else "bad", detail))
    ok, detail = http_probe(CFG["LOCAL_RUNNER_URL"]) if CFG.get("LOCAL_RUNNER_URL") else (None, "not configured")
    items.append(item("local-runner", "Local Runner (PC)",
                      "grey" if ok is None else "ok" if ok else "bad", detail))

    # --- Honest grey rows: configured, not live-probed ---
    items.append(item("phone", "Phone (Coco calls)", "grey",
                      "paired; live link state not probed"))
    for id, name in [("gmail", "Gmail"), ("github", "GitHub"),
                     ("instagram", "Instagram"), ("notion", "Notion"),
                     ("gdrive", "Google Drive")]:
        items.append(item(id, name, "grey", "configured, not live-probed"))

    event = {"type": "health", "id": "connections", "summary": "Connections health",
             "connections": items}
    if "--print" in sys.argv:
        print(json.dumps(event, indent=1))
        return
    r = subprocess.run([str(HERE / "emit.sh"), json.dumps(event)],
                       capture_output=True, text=True, timeout=60)
    print(r.stdout.strip() or r.stderr.strip())
    sys.exit(r.returncode)


if __name__ == "__main__":
    main()
