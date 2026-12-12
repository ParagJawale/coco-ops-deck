#!/bin/bash
# Emit one deck event. Usage: emit.sh '{"type":"task.start","id":"...","station":"command","summary":"...","tier":2}'
# The token never leaves the VPS: this just SSHes in and runs the VPS-side emitter.
set -e
B64=$(printf '%s' "$1" | base64 -w0)
ssh -i ~/.ssh/id_ed25519 -o BatchMode=yes -o StrictHostKeyChecking=accept-new -o UserKnownHostsFile=~/workspace/vps-known-hosts -o ProxyCommand="python3 ~/workspace/vps-ssh-proxy.py %h %p" -o ConnectTimeout=25 root@100.64.242.105 "cd /root/coco-ops-deck/server && echo $B64 | base64 -d | python3 emit.py"
