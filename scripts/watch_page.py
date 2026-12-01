#!/usr/bin/env python3
import hashlib
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

URL = os.environ.get("WATCH_URL", "").strip()
STATE_PATH = Path("replays/watcher_state.json")

if not URL:
    print("WATCH_URL is empty; skipping.")
    sys.exit(0)

req = urllib.request.Request(
    URL,
    headers={"User-Agent": "Mozilla/5.0 (compatible; MazeWatcher/1.0)"},
)
with urllib.request.urlopen(req, timeout=20) as resp:
    html = resp.read().decode("utf-8", errors="replace")

# Strip dynamic whitespace/scripts so minor formatting noise doesn't spam alerts
cleaned = re.sub(r"<script\b[^>]*>.*?</script>", "", html, flags=re.S | re.I)
text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", cleaned)).strip()
digest = hashlib.sha256(text.encode("utf-8")).hexdigest()

prev = {}
if STATE_PATH.exists():
    prev = json.loads(STATE_PATH.read_text(encoding="utf-8"))

changed = prev.get("hash") not in (None, digest)
STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
STATE_PATH.write_text(
    json.dumps({"url": URL, "hash": digest, "snippet": text[:400]}, indent=2) + "\n",
    encoding="utf-8",
)

out_file = os.environ.get("GITHUB_OUTPUT")
if out_file:
    with open(out_file, "a", encoding="utf-8") as fh:
        fh.write(f"changed={'true' if changed else 'false'}\n")
        fh.write(f"hash={digest}\n")

print(f"URL={URL} changed={changed} hash={digest[:12]}")
