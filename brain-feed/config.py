"""Loads brain-feed/brain-feed.env, the machine-specific settings for the brain feed.

Hostnames, addresses, paths and SSH details live in that file, which is git-ignored, so the
repo can go public without them. Copy brain-feed.env.example to brain-feed.env and fill it in.
"""
import os, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENV = HERE / "brain-feed.env"

def load():
    if not ENV.exists():
        sys.exit(f"Missing {ENV}. Copy brain-feed.env.example to brain-feed.env and fill it in.")
    cfg = {}
    for line in ENV.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, _, v = line.partition("=")
        v = v.strip().strip('"').strip("'")
        cfg[k.strip()] = re.sub(r"(?<![\w/])~(?=/|$)", str(Path.home()), v)   # ~ anywhere, e.g. in a proxy command
    return cfg

def ssh_base(cfg):
    """ssh command prefix for the VPS, built from the config."""
    cmd = ["ssh", "-i", cfg["SSH_KEY"], "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=accept-new",
           "-o", "UserKnownHostsFile=" + cfg["SSH_KNOWN_HOSTS"], "-o", "ConnectTimeout=" + cfg.get("SSH_TIMEOUT", "20")]
    if cfg.get("SSH_PROXY_COMMAND"):
        cmd += ["-o", "ProxyCommand=" + cfg["SSH_PROXY_COMMAND"]]
    return cmd + [f'{cfg["VPS_USER"]}@{cfg["VPS_HOST"]}']
