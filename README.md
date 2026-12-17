# Coco's Ops Deck

A full-screen 3D office where **Coco**, a personal AI assistant, shows what she is actually doing.
When she sends a file from the phone, she walks to the Mobile Lab. When she opens a project on the PC,
she sits down and types at the Command Desk. When she needs your permission, she waits at the gate holding the
task until you approve it.

Most "agent office" projects show cartoon sprites. This one uses Coco's own rigged 3D model
(Tripo mesh + Mixamo animations) and maps every room to a real system.

![Coco's Ops Deck in daylight](docs/media/overview.jpg)

| Live: a real task in progress | Live: waiting for your approval |
|---|---|
| ![Live task](docs/media/live-mode.jpg) | ![Waiting at the gate](docs/media/live-approval.jpg) |

| Coding at the desk | Golden hour, panels hidden | Night |
|---|---|---|
| ![Sitting and typing](docs/media/coding-at-desk.jpg) | ![Full-room view](docs/media/golden-hour-full-room.jpg) | ![Night mode](docs/media/night.jpg) |

Simulated mode with station alerts:

![Simulated dashboard](docs/media/simulated-dashboard.jpg)

## Demo video

Coming soon.

## Contents

- [What it does](#what-it-does)
- [How it works](#how-it-works)
- [Prerequisites](#prerequisites)
- [Quick start (local)](#quick-start-local)
- [Run it live on a VPS](#run-it-live-on-a-vps)
- [Connect Coco: the event contract](#connect-coco-the-event-contract)
- [Add animations](#add-animations)
- [Change the model](#change-the-model)
- [Controls](#controls)
- [Project layout](#project-layout)
- [Security and privacy](#security-and-privacy)
- [Troubleshooting](#troubleshooting)
- [Roadmap](#roadmap)

## What it does

- **Live mirror of real work.** Events from Coco's permission gate move her to the matching station, with the task as a speech bubble.
- **"Now" card.** Current task, tier, how many tasks are queued and how many approvals are pending.
- **Approvals you can see.** On `approval.pending` she walks to the gate and waits. She cheers when you approve and drops the task when you deny it.
- **Brain status.** A chip shows `Brain: Muse` or `Brain: Backup`; the room dims a little on the backup brain.
- **Keeps up.** If tasks arrive faster than she can walk, she skips the ones that already finished.
- **Simulated mode.** Without a live feed, the stations run on demo data and you can give her work by hand, or switch on autopilot.
- **Swappable clips and models.** New Mixamo clips plug in by file name. New models crossfade in mid-stride.
- **Full-screen room** in Coco's colours (ivory, honey-gold, black glass), with Daylight, Golden hour and Night lighting.

### Stations

| Station | Real system | What Coco does there |
|---|---|---|
| Mobile Lab | Phone, through Linktou | Uses the phone |
| Command Desk | PC, through Windows-MCP | Sits and types |
| Server Core | VPS, n8n, scripts | Works at the racks |
| Connector Hub | Gmail, Calendar, Telegram; the permission gate | Patches links, waits for approvals |
| Vault A / Vault B | Hot storage / archive (e.g. GitHub, backup drive) | Fetches and docks files |
| Recharge Pod | Idle time | Rests (automatic after 2 idle minutes in live mode) |

## How it works

```
Coco (brain) → permission gate → tool runs → result verified
                     │  one event per action (start, end, approval)
                     ▼
        deck-server.js on your VPS (tailnet only)
          POST /emit  ← token required
          GET  /events → Server-Sent Events stream
                     │
                     ▼
   Deck in the browser: event → walk to station → animate → log line
```

The deck is a single HTML page using **three.js r128** with an orthographic isometric camera, A* pathfinding
on a walk grid, and an `AnimationMixer` that crossfades Coco's clips by what she is doing.

## Prerequisites

### To view the deck
- A desktop or laptop browser with **WebGL**: recent Chrome, Edge, Firefox or Safari. Phones work, with the panels stacked under the room.
- **Internet access** in the browser: three.js loads from cdnjs and jsDelivr, and the fonts load from Google Fonts.

### To run it live
- **Node.js 18 or newer** on the machine that serves the deck (a VPS, a home server, or your PC). The server has no npm dependencies.
- **Tailscale** (recommended) on the server and on every device you view the deck from, so the deck stays private.
- Something that can send JSON over HTTP from Coco's side:
  - **Python 3.8+** for the included `coco_events.py` helper (standard library only), or
  - **n8n**, `curl`, or any HTTP client.
- Optional: **systemd** to keep the server running.

### To convert or add models and animations
- **Node.js 18+ and npm** (the converter downloads its tools: FBX2glTF, glTF-Transform, meshoptimizer, sharp).
- Supported converter platforms: **Linux x64, macOS, Windows** (FBX2glTF ships binaries for these).
- A free **Adobe account for Mixamo** (mixamo.com) to rig the character and download animations.
- A **humanoid character model**. Coco was made with Tripo; any model Mixamo can rig works.

## Quick start (local)

```bash
git clone https://github.com/ParagJawale/coco-ops-deck.git
cd coco-ops-deck/server
DECK_TOKEN=$(openssl rand -hex 24) node deck-server.js
# → Coco deck on http://127.0.0.1:8787
```

Open http://127.0.0.1:8787. The chip under the title reads **Live**.

In a second terminal, play a sample day of events:

```bash
cd coco-ops-deck/server
DECK_TOKEN=<same token> node replay.js http://127.0.0.1:8787 1
```

Coco checks the phone, waits at the gate for an approval, opens VS Code, runs the backup, carries a file
from Vault A to Vault B and switches to the backup brain and back.

> Opening `public/index.html` straight from disk won't load the model (browsers block `file://` requests).
> Always serve it, with `deck-server.js` or any static server.

## Run it live on a VPS

```bash
scp -r coco-ops-deck you@vps:~/
ssh you@vps
cd ~/coco-ops-deck/server
export DECK_TOKEN=$(openssl rand -hex 24)        # keep it: emitters need it
DECK_TOKEN=$DECK_TOKEN node deck-server.js       # listens on 127.0.0.1:8787
sudo tailscale serve --bg 8787                   # HTTPS on your tailnet only
```

Open `https://<vps-name>.<tailnet>.ts.net/` from any device on your tailnet.

Environment variables:

| Variable | Default | Meaning |
|---|---|---|
| `DECK_TOKEN` | required, 16+ chars | Bearer token for `POST /emit` |
| `HOST` | `127.0.0.1` | Address to listen on (use localhost with `tailscale serve`, or the Tailscale IP) |
| `PORT` | `8787` | Port |
| `DECK_ROOT` | `../public` | Folder served as the deck |

Keep it running with systemd (`/etc/systemd/system/coco-deck.service`):

```ini
[Unit]
Description=Coco's Ops Deck
After=network-online.target

[Service]
WorkingDirectory=/home/you/coco-ops-deck/server
Environment=DECK_TOKEN=paste-token-here
ExecStart=/usr/bin/node deck-server.js
Restart=always
User=you

[Install]
WantedBy=multi-user.target
```

Then run `sudo systemctl enable --now coco-deck`. `GET /health` returns `{"ok":true,"decks":N}` for uptime monitors.

## Connect Coco: the event contract

Emit from the **permission gate**. Every action already passes through it, so one hook covers phone,
PC, files and approvals.

```python
from coco_events import emit, task

with task("mobile", "Sending design file to laptop", tier=1):   # task.start, then task.end (ok or failed)
    linktou.send(path)

emit("approval.pending", id=action_id, station="hub", summary="Reply to Priya", tier=2)
emit("approval.done", id=action_id, approved=True, summary="Reply to Priya")
emit("file.move", **{"from": "vaultA", "to": "vaultB"}, summary="Backup copied to archive")
emit("brain", brain="backup")                                    # from the fallback router
emit("heartbeat", cpu=41, temp=46, devices=3, devicesTotal=3)    # from Uptime Kuma or cron
```

Set `DECK_URL` (default `http://127.0.0.1:8787`) and `DECK_TOKEN` in Coco's environment. If the deck is
offline, `emit` gives up silently after 1.5 s, so Coco never stalls.

From **n8n**: HTTP Request node, `POST http://127.0.0.1:8787/emit`, header
`Authorization: Bearer <DECK_TOKEN>`, JSON body. From **curl**:

```bash
curl -X POST http://127.0.0.1:8787/emit -H "Authorization: Bearer $DECK_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"type":"task.start","id":"t1","station":"server","summary":"Running the daily backup","tier":"1"}'
```

### Event types

| `type` | Fields | Effect on the deck |
|---|---|---|
| `task.start` | `id`, `station`, `summary`, `tier` | Coco walks to the station and works |
| `task.end` | `id`, `ok`, `summary` | Work finishes; ✓ or ✕ in the log |
| `approval.pending` | `id`, `summary`, `tier` | Coco waits at the gate; hub label pulses |
| `approval.done` | `id`, `approved`, `summary` | Coco cheers or drops the task |
| `file.move` | `from`, `to`, `summary` | Coco carries a file between vaults |
| `brain` | `brain`: `muse` or `backup` | Brain chip and room light |
| `heartbeat` | `cpu`, `temp`, `devices`, `devicesTotal` | Station telemetry |

Stations: `server`, `vaultA`, `vaultB`, `mobile`, `hub`, `command`, `lounge`. `POST /emit` also accepts
an array of events. Unknown types or stations are rejected with HTTP 422.

## Add animations

Every action has a list of clip names it looks for, and the first one loaded wins. Add a clip with one of
these names and Coco uses it with no code change.

| Action | Clip names, in order of preference |
|---|---|
| Idle | `idle` |
| Walk | `walk`, `walking` |
| Hurry | `run`, `running`, `jog`, `jogging` (falls back to a faster walk) |
| Typing at the desk | `sitting_typing`, `sit_typing`, `typing`, `sit`, `sitting` |
| Resting | `sit`, `sitting`, `sitting_idle` |
| Working at the racks | `standing_typing`, `typing_standing`, then `texting` (checks diagnostics on her phone; Mixamo has no standing typing clip) |
| Fetching or docking files | `pick_up`, `pickup`, `picking_up`, `crouch` |
| Patching connectors | `kneeling`, `kneel`, `picking_up_object`, `pick_up` |
| Walking to the Mobile Lab | `texting_and_walking`, `walking_texting` (falls back to a normal walk) |
| Waving | `wave`, `waving` |
| Approved | `cheer`, `cheering`, `victory` |
| Thinking | `thinking`, `think` |
| Using the phone | `texting`, `phone`, `talking_on_phone` |
| Waiting at the gate | `waiting`, `wait` |

Actions without their own clip fall back to idle with a procedural lean. Long clips can be trimmed and sped up in `CLIPCFG` in `public/index.html` (Picking Up uses 0.7 to 4.4 s at 1.5x, cutting the bend-down-and-up out of its 6.75 s). The deck's Character panel shows
how many actions have their own animation.

1. In Mixamo, apply a clip to your character. Download **FBX Binary, 30 fps, Without Skin**. For walk and run, leave **In Place** unticked.
2. Name the file after the action, e.g. `Running.fbx` or `Sitting Typing.fbx` (names are lower-cased with spaces turned to `_`).
3. Convert, then list the file in the manifest:

```bash
cd tools && npm install
node build-coco.mjs --anims-only --out ../public/anims/extra.glb Running.fbx "Sitting Typing.fbx" "Picking Up.fbx"
echo '["anims/extra.glb"]' > ../public/anims/manifest.json
```

To try a clip without deploying, use **Character → Add .glb** in the deck, or drop the file onto the room.

## Change the model

Any Mixamo-rigged humanoid works. Clips bind by bone name (`mixamorig:*`) and are rescaled to the new
model's hip height.

```bash
cd tools && npm install
node build-coco.mjs --mesh coco_tpose.fbx --out ../public/coco.glb Idle.fbx Walking.fbx Sitting.fbx Waving.fbx
```

| Option | Default | Meaning |
|---|---|---|
| `--ratio` | `0.18` | Share of mesh detail kept (Tripo meshes are ~190k vertices; 0.18 keeps ~45k) |
| `--tex` | `1536` | Texture size in pixels |
| `--anims-only` | off | Write clips and skeleton only, no mesh (~60 KB per clip) |

To try a new model live, use **Character → Add .glb** with a skinned model. It joins the Character list
and crossfades in mid-stride.

**For smooth motion:**
- Use the same rigged character for every Mixamo download, so bone lengths match.
- Leave **In Place** off for walk and run. The deck measures each clip's stride from its root motion, then holds her in place so her feet match her ground speed.
- Export at 30 fps. The converter removes redundant keyframes.
- One-shot clips (pick up, cheer) restart from the first frame each time.

## Controls

| Input | Action |
|---|---|
| Click floor / double-click | Walk / hurry there |
| Click a station or its label | Give her that work |
| Click Coco | She waves |
| Drag / scroll | Orbit / zoom |
| WASD or arrows (Shift to hurry) | Walk her directly |
| E | Work at the nearest station |
| 1 / 2 | Wave / think |
| H | Hide or show the panels |
| F | Full screen |

## Project layout

```
coco-ops-deck/
├── public/                 # what the server serves
│   ├── index.html          # the deck (single file)
│   ├── coco.glb            # Coco: mesh + idle, walking, sitting, waving
│   └── anims/              # extra.glb clips + manifest.json listing files to load
├── server/
│   ├── deck-server.js      # static files + POST /emit + GET /events (SSE)
│   ├── replay.js           # sample day of events for testing
│   ├── coco_events.py      # emitter for the permission gate
│   ├── emit.py             # VPS-side emitter used by brain-feed/emit.sh
│   └── heartbeat.py        # VPS CPU and device-count heartbeat
├── brain-feed/             # mirrors real agent work and approvals onto the deck
│   ├── direct.py           # events for work done directly in chat
│   ├── health.py           # connections panel health probes
│   ├── emit.sh             # SSHes to the VPS so the token never leaves it
│   ├── config.py           # loads brain-feed.env (git-ignored, machine-specific)
│   └── brain-feed.env.example
├── tools/
│   ├── build-coco.mjs      # Mixamo FBX to deck-ready GLB
│   └── package.json
└── docs/media/             # screenshots (video to come)
```

## Security and privacy

- Keep the server private: bind to `127.0.0.1` and publish with `tailscale serve`, or bind to the Tailscale IP. Do not expose it to the public internet.
- `POST /emit` needs the bearer token; comparison is constant-time.
- The server forwards only known short fields: `type, id, summary (140 chars), tier, station, from, to, ok, approved, brain, cpu, temp, devices, devicesTotal`.
- **Never put message bodies, passwords or file contents in `summary`.** It is shown on screen.
- The deck is a window, not a record. Keep the real audit log in Coco's own system.
- The deck renders event text with `textContent`, never as HTML.

## Troubleshooting

| Problem | Fix |
|---|---|
| Chip says **Simulated** on your VPS | Open the deck from the server's address (not from disk), and check `/events` responds. Behind nginx, turn off buffering for `/events`. |
| "Could not load Coco's 3D model" | Serve the folder over HTTP; check `public/coco.glb` exists. |
| `401 unauthorized` from `/emit` | The token in the emitter doesn't match `DECK_TOKEN`. |
| `422` from `/emit` | Unknown `type` or `station`; see the event table. |
| She slides when walking | Re-download the walk clip with **In Place** unticked. |
| A new clip isn't used | Its name must match one in the Add animations table; check the clip list in the Character panel. |
| Full screen doesn't work | Some embedded viewers block it; press **H** to hide the panels instead. |

## Live wiring (added 10-11 Dec 2026)

The deck now mirrors Coco's real parallel work, not only PC tool calls:

- **Now box** lists every active task and pending approval with its status,
  summary and station. Live-mirrored work does not drain the energy bar.
- **Brain feed** (`brain-feed/`): a per-minute sync emits `task.start` /
  `task.end` for running agents and `approval.pending` / `approval.done` for
  pending approvals, re-emitting every minute because each on-screen pose
  caps at 90 seconds. `direct.py start|end` covers multi-step work done
  directly in chat. `emit.sh` SSHes to the VPS and runs `server/emit.py`
  there, so the deck token never leaves the VPS.
- **Heartbeat** (`server/heartbeat.py`, VPS cron every 5 minutes): real VPS
  CPU and Tailscale device counts. The server replays the last heartbeat to
  new page loads with its honest beat age, so the station cards fill in on
  refresh instead of showing a dash. No invented defaults: cards show
  "Waiting for first heartbeat" until a real beat arrives.
- **Connections panel**: 16 ecosystem connections with status dot, one-line
  detail and last-checked time, refreshed every 2 minutes by
  `brain-feed/health.py` emitting a `health` event. Green is probed OK,
  amber is degraded or stale (an OK older than 9 minutes reads amber), red
  is a failed probe, grey is configured but honestly not live-probed. The
  server validates health events defensively and replays the last one to
  new page loads, separately from the task buffer.
- **Setup on the brain machine**: machine-specific settings (VPS address and
  SSH user, SSH key and proxy, state folder, probe URLs, process names) live in
  `brain-feed/brain-feed.env`, which is git-ignored. Copy
  `brain-feed/brain-feed.env.example` to `brain-feed.env` and fill it in. The
  scripts stop with a clear message if it is missing.
- **Failures are visible**: `coco_events.emit()` returns `True`/`False` (it
  still never raises or blocks Coco), and `server/emit.py` and
  `server/heartbeat.py` exit non-zero when the deck did not accept an event, so
  `emit.sh`, `direct.py` and the sync's fail streak see real failures.
- **Stale tasks clear**: a task or approval with no update for 10 minutes (its
  end event was lost) is cleared from the Now box with a log line. Finished ids
  are forgotten after an hour so a deck left open for days stays light.
- **Layout**: the left column fits the window height, telemetry is compact,
  Connections flexes into the remaining space with internal scrolling, and
  shorter windows compact further automatically.

## Roadmap

- [ ] Demo video
- [ ] Clips for typing, picking up, texting, waiting and cheering (13/13 actions)
- [ ] Desk companion (ESP32-S3) mirrored in the room
- [ ] Optional bundled three.js for fully offline use
