#!/usr/bin/env python3
"""Aggregate BOM from all generated boards (x build quantity)."""
import csv
import sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from forge.boards import BOARDS
from forge.lib import get_fp
from system import QTY

out = Path(sys.argv[1] if len(sys.argv) > 1 else "hardware/bom/BOM_cad_v1.0.csv")
rows = defaultdict(lambda: [0, set(), set()])
per_board = {}
for name, (make, *_r) in BOARDS.items():
    b = make()
    per_board[name] = len(b.parts)
    for p in b.parts:
        if p.ref.startswith("J") and p.ptype == "CONN" and p.group in ("conn", "mains_side", "out", "inputs", "ctrl", "power", "coils", "ui") and not p.value.endswith("header"):
            kind = "connector"
        else:
            kind = {"R": "resistor", "C": "capacitor", "CP": "capacitor (polar)", "TUBE": "tube", "TUBE8": "tube/octal",
                    "CONN": "connector", "RELAY": "relay", "Q": "semiconductor", "IC": "IC/module", "XFMR": "transformer"}[p.ptype]
        if p.ptype == "R" and p.value in ("1N4007", "1N4148", "150V zener 5W"):
            kind = "diode"
        if p.ptype == "R" and p.value == "0":
            kind = "link (0 ohm)"
        if p.ptype == "R" and str(p.value).startswith("TRIM"):
            kind = "trimmer"
        fp = get_fp(p.fp)["name"]
        key = (kind, p.value, fp)
        rows[key][0] += QTY[name]
        rows[key][1].add(f"{name}:{p.ref}")
out.parent.mkdir(parents=True, exist_ok=True)
with open(out, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["kind", "value", "footprint", "qty_total", "boards_refs"])
    for (kind, val, fp), (q, refs, _) in sorted(rows.items(), key=lambda kv: (kv[0][0], str(kv[0][1]))):
        r = sorted(refs)
        w.writerow([kind, val, fp, q, " ".join(r[:12]) + (" ..." if len(r) > 12 else "")])
tubes = defaultdict(int)
for (kind, val, fp), (q, *_x) in rows.items():
    if kind.startswith("tube"):
        tubes[val] += q
print("tubes:", dict(tubes))
print("part types", len(rows), "board parts", per_board)
