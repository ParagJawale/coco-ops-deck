#!/bin/bash
# Emit one deck event. Usage: emit.sh '{"type":"task.start","id":"...","station":"command","summary":"...","tier":2}'
# The token never leaves the VPS: this SSHes in and runs the VPS-side emitter.
# Exit code is non-zero when the deck did not accept the event.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
[ -f "$HERE/brain-feed.env" ] || { echo "Missing $HERE/brain-feed.env (copy brain-feed.env.example)" >&2; exit 2; }
set -a; . "$HERE/brain-feed.env"; set +a
expand() { eval echo "$1"; }
OPTS=(-i "$(expand "$SSH_KEY")" -o BatchMode=yes -o StrictHostKeyChecking=accept-new -o "UserKnownHostsFile=$(expand "$SSH_KNOWN_HOSTS")" -o "ConnectTimeout=${SSH_TIMEOUT:-20}")
[ -n "$SSH_PROXY_COMMAND" ] && OPTS+=(-o "ProxyCommand=$(expand "$SSH_PROXY_COMMAND")")
B64=$(printf '%s' "$1" | base64 -w0)
ssh "${OPTS[@]}" "$VPS_USER@$VPS_HOST" "cd '$VPS_DECK_DIR/server' && echo $B64 | base64 -d | python3 emit.py"
