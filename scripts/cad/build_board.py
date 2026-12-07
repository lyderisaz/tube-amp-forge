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
make, classes, width, *rest = BOARDS[name]
spacing = rest[0] if rest else 1.5
b = make()
best_all = None
for extra in (0.0, 2.0, 4.0, 6.0):
    outline = place(b, width, spacing=spacing + extra)
    print(f"{name}: {len(b.parts)} parts, {len(b.nets())} nets, board {outline[2]:.0f} x {outline[3]:.0f} mm (spacing {spacing + extra})")
    first = set()
    best = None
    for attempt in range(5):
        tracks, vias, failed = route(b, outline, classes, verbose=False, first=first)
        if best is None or len(failed) < len(best[2]):
            best = (tracks, vias, failed)
        if not failed:
            break
        first |= {n for n, _ in failed}
        print(f"  pass {attempt+1}: {len(failed)} failed; retrying with {len(first)} priority nets")
    if best_all is None or len(best[2]) < len(best_all[3]):
        best_all = (tracks_o := best[0], best[1], outline, best[2], [(p_.x, p_.y) for p_ in b.parts])
    if not best[2]:
        break
tracks, vias, outline, failed, pos = best_all
for p_, (x_, y_) in zip(b.parts, pos):
    p_.x, p_.y = x_, y_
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
