#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "replays"
OUT = ROOT / "ANALYSIS.md"

rows = []
for json_file in sorted(ROOT.rglob("*.json")):
    try:
        data = json.loads(json_file.read_text(encoding="utf-8"))
        if data.get("kind") != "tds-maze-replay":
            continue
        slot = json_file.parent.name
        world = data.get("world", {})
        handle = data.get("player", {}).get("handle", "unknown")
        events = data.get("events", [])
        scores = [e[4] for e in events if len(e) >= 5 and e[1] in ("score", "group") and isinstance(e[4], (int, float))]
        final_score = scores[-1] if scores else 0
        traps = sum(1 for e in events if len(e) >= 2 and e[1] == "trap")
        rows.append((slot, world.get("title", world.get("id", "")), handle, f"{world.get('w')}x{world.get('h')}", final_score, traps, json_file.name))
    except Exception as exc:
        print(f"Skipping {json_file}: {exc}")

lines = [
    "# Consolidated Maze Replay Telemetry",
    "",
    f"Total valid JSON replays analyzed: **{len(rows)}**",
    "",
    "| Slot Folder | Maze Title | Handle | Grid | Final Score | Traps Hit | File |",
    "| :--- | :--- | :--- | :--- | :---: | :---: | :--- |",
]
for r in rows:
    lines.append(f"| `{r[0]}` | {r[1]} | `{r[2]}` | {r[3]} | **{r[4]}** | {r[5]} | `{r[6]}` |")

OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Wrote {OUT} with {len(rows)} replays.")
