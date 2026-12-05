#!/usr/bin/env python3
"""Generate KiCad schematic + PCB for a named board. Usage: build_board.py <board> [outdir]"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from forge.boards import BOARDS
from forge.emit import write_schematic, write_pcb
from forge.route import place, route

name = sys.argv[1]
out = Path(sys.argv[2] if len(sys.argv) > 2 else f"hardware/{name}")
make, classes, width = BOARDS[name]
b = make()
outline = place(b, width)
print(f"{name}: {len(b.parts)} parts, {len(b.nets())} nets, board {outline[2]:.0f} x {outline[3]:.0f} mm")
tracks, vias, failed = route(b, outline, classes, verbose=False)
print(f"tracks {len(tracks)} vias {len(vias)} failed {len(failed)}")
for f in failed:
    print("  UNROUTED:", f)
ncl = {}
for n, (c, w) in classes.items():
    if c >= 0.6:
        ncl.setdefault(f"HV{c:g}", (c, w, []))[2].append(n)
write_schematic(b, out, name)
write_pcb(b, out, name, outline, tracks, vias, ncl)
(out / "UNROUTED.txt").write_text("\n".join(f"{n} near {p}" for n, p in failed) + "\n")
