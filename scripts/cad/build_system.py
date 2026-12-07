#!/usr/bin/env python3
"""Build the system-level schematic (board connectors + panel parts), wiring list and block diagram."""
import csv
import subprocess
import sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from forge.boards import BOARDS
from forge.lib import Board
from forge.emit import write_schematic
from system import HARNESS, PANEL, QTY

out = Path(sys.argv[1] if len(sys.argv) > 1 else "hardware/system")
out.mkdir(parents=True, exist_ok=True)
sysb = Board("system", "Tube preamplifier: system schematic (board interconnect, panel, transformer)")
ends = defaultdict(list)       # system net -> endpoints
rows = []
# mains-side nets of PSU: connect to transformer symbol T1
psu = BOARDS["psu"][0]()
mains = [p for p in psu.parts if p.group == "mains_side"]
harness = list(HARNESS)
tx_pins = []
for c in mains:
    nets = [n for _, _, n in c.pins]
    harness.append(("PSU", "psu", c.ref, nets))
    for n in nets:
        if n not in [x for x in tx_pins]:
            tx_pins.append(n)
done = set()
for inst, board, cref, nets in harness:
    b = BOARDS[board][0]()
    c = [p for p in b.parts if p.ref == cref][0]
    local = [n for _, _, n in c.pins]
    ref = f"{inst}_{cref}"
    assert ref not in done, ref
    done.add(ref)
    pins = [(l if l else f"p{i}", i + 1, n) for i, (l, n) in enumerate(zip(local, nets))]
    # PIN names: local net name (duplicates made unique by suffix)
    seen = {}
    named = []
    for (nm, num, n) in pins:
        k = seen.get(nm, 0); seen[nm] = k + 1
        named.append((nm if k == 0 else f"{nm}.{k}", num, n))
    sysb._add(ref, "IC", f"{board} {cref}", named, ("header", len(named), 2.54, 1), inst, c.note)
    for l, n in zip(local, nets):
        ends[n].append(f"{inst}.{cref}[{l}]")
        if l != n:
            rows.append((inst, board, cref, l, n))
for pref, desc, nets in PANEL:
    if pref == "P_TXFMR":
        nets = tx_pins
    if not nets:
        continue
    sysb._add(pref, "CONN" if pref != "P_TXFMR" else "IC", desc[:40], [(n, i + 1, n) for i, n in enumerate(nets)],
              ("terminal", len(nets), 5.08) if pref != "P_TXFMR" else ("header", len(nets), 2.54, 1), "panel", desc)
    for n in nets:
        ends[n].append(f"{pref}[{n}]")
write_schematic(sysb, out, "system", paper="A0")
# wiring list
with open(out / "wiring_list_v1.0.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["system_net", "endpoints", "count", "note"])
    for n in sorted(ends):
        e = ends[n]
        note = "" if len(e) > 1 else "SINGLE ENDED: check"
        w.writerow([n, " ; ".join(e), len(e), note])
single = [n for n in ends if len(ends[n]) < 2]
with open(out / "net_renames_v1.0.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["instance", "board", "connector", "board_local_net", "system_net"])
    w.writerows(rows)
print(f"system: {len(sysb.parts)} connector parts, {len(ends)} system nets, single-ended {len(single)}: {single}")
# block diagram
dot = ["digraph G {", "rankdir=LR; ranksep=1.3; nodesep=0.35; splines=true; node [shape=box, style=rounded, fontname=Helvetica]; edge [fontname=Helvetica, fontsize=9];"]
insts = {}
for inst, board, *_ in harness:
    insts[inst] = board
for inst, board in insts.items():
    dot.append(f'"{inst}" [label="{inst}\\n({board})"];')
for pref, desc, nets in PANEL:
    dot.append(f'"{pref}" [shape=ellipse, label="{desc[:34]}"];')
SUPPLY = {"HV250", "HV180", "REF1", "REF2", "VNEG150", "+12V", "ELEV", "HEATA_1", "HEATA_2", "HEATB_1", "HEATB_2",
          "HEATDC_P", "HEATDC_N", "+5V", "+3V3", "GND"}
CONTROL = lambda n: n.startswith("COIL_") or n.startswith("CTL") or n in ("TRIP_N",)
pairs = defaultdict(set)
sup = defaultdict(set)
for n, e in ends.items():
    owners = sorted({x.split(".")[0].split("[")[0] for x in e})
    if n == "GND":
        continue
    if n in SUPPLY:
        hub = "PSU" if n not in ("+5V", "+3V3") else "CTRL"
        for o in owners:
            if o != hub and not o.startswith("P_"):
                sup[(hub, o)].add(n)
        continue
    for i in range(len(owners)):
        for j in range(i + 1, len(owners)):
            pairs[(owners[i], owners[j])].add(n)
for (a, b2), ns in sup.items():
    dot.append(f'"{a}" -> "{b2}" [dir=none, style=dashed, color=gray50, label="DC/heaters", fontcolor=gray40];')
for (a, b2), ns in pairs.items():
    lab = ", ".join(sorted(ns)[:4]) + (" +%d" % (len(ns) - 4) if len(ns) > 4 else "")
    col = "firebrick" if all(CONTROL(n) for n in ns) else "black"
    dot.append(f'"{a}" -> "{b2}" [dir=none, color={col}, label="{lab}"];')
dot.append("}")
(out / "system_block_diagram_v1.0.dot").write_text("\n".join(dot))
subprocess.run(["dot", "-Tsvg", str(out / "system_block_diagram_v1.0.dot"), "-o", str(out / "system_block_diagram_v1.0.svg")], check=False)
subprocess.run(["dot", "-Tpdf", str(out / "system_block_diagram_v1.0.dot"), "-o", str(out / "system_block_diagram_v1.0.pdf")], check=False)
