#!/usr/bin/env python3
"""Generate the stereo LL1941/MM input schematic in native KiCad format.

Writes hardware/phono_input/stereo_phono_input.kicad_sch with the symbol
definitions embedded (no external library lookup), so kicad-cli can export a
netlist and run ERC headlessly. Coordinates are authored in mils, as in the
original design, and converted to millimetres.

Pin numbering follows Lundahl LL1941 datasheet R101123. Footprints are
intentionally blank: the manufacturer's mechanical drawing must be reconciled
to the selected mounting/connector hardware before PCB assignment.
"""
import uuid
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "hardware" / "phono_input"
OUT.mkdir(parents=True, exist_ok=True)
PROJECT = "stereo_phono_input"
ROOT = uuid.uuid5(uuid.NAMESPACE_URL, "tube-amp-forge/stereo_phono_input")
MIL = 0.0254


def mm(value):
    return round(value * MIL, 4)


def uid(*parts):
    return str(uuid.uuid5(ROOT, "/".join(str(p) for p in parts)))


# name: (reference prefix, pins [(number, name, x, y, side)], body (x1, y1, x2, y2)); mil, y up
LIB = {
    "LL1941_10PIN": ("T",
        [(str(i), f"P{i}", -700, 200 - (i - 1) * 100, "R") for i in range(1, 6)]
        + [(str(i), f"P{i}", 700, 200 - (i - 6) * 100, "L") for i in range(6, 11)],
        (-500, 300, 500, -300)),
    "Terminal2": ("J",
        [("1", "1", -300, 100, "R"), ("2", "2", -300, -100, "R")],
        (-100, 200, 300, -200)),
    "R2": ("R",
        [("1", "1", -300, 0, "R"), ("2", "2", 300, 0, "L")],
        (-200, 100, 200, -100)),
    "C2": ("C",
        [("1", "1", -300, 0, "R"), ("2", "2", 300, 0, "L")],
        (-100, 200, 100, -200)),
    "RelaySPDT": ("K",
        [("1", "COM", 500, 0, "L"), ("2", "MC", -500, 150, "R"), ("3", "MM", -500, -150, "R")],
        (-300, 300, 300, -300)),
    "RelayContact": ("K",
        [("1", "1", -300, 0, "R"), ("2", "2", 300, 0, "L")],
        (-100, 100, 100, -100)),
}


def font():
    return "(effects (font (size 1.27 1.27)))"


def lib_symbol(name, prefix="TAF:"):
    ref, pins, (x1, y1, x2, y2) = LIB[name]
    full = f"{prefix}{name}"
    out = [
        f'    (symbol "{full}" (pin_names (offset 0)) (exclude_from_sim no) (in_bom yes) (on_board yes)',
        f'      (property "Reference" "{ref}" (at 0 {mm(350)} 0) {font()})',
        f'      (property "Value" "{name}" (at 0 {mm(-350)} 0) {font()})',
        f'      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))',
        f'      (property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))',
        f'      (symbol "{name}_0_1"',
        f'        (rectangle (start {mm(x1)} {mm(y1)}) (end {mm(x2)} {mm(y2)})'
        f' (stroke (width 0) (type default)) (fill (type background))))',
        f'      (symbol "{name}_1_1"',
    ]
    for number, pname, px, py, side in pins:
        edge = x1 if px < 0 else x2
        length = mm(abs(px) - abs(edge))
        angle = 0 if side == "R" else 180
        out.append(
            f'        (pin passive line (at {mm(px)} {mm(py)} {angle}) (length {length})'
            f' (name "{pname}" {font()}) (number "{number}" {font()}))'
        )
    out.append("      )")
    out.append("    )")
    return out


placed = []
counter = 0


def add(ref, lib, value, x, y, nets, coords):
    """Place a symbol at legacy (x, y) mil and attach net labels at each pin end."""
    global counter
    counter += 1
    _, pins, _ = LIB[lib]
    placed.append(
        f'  (symbol (lib_id "TAF:{lib}") (at {mm(x)} {mm(y)} 0) (unit 1)'
        f' (exclude_from_sim no) (in_bom yes) (on_board yes) (dnp no)'
        f' (uuid "{uid("sym", ref, counter)}")'
        f' (property "Reference" "{ref}" (at {mm(x + 100)} {mm(y - 250)} 0) {font()})'
        f' (property "Value" "{value}" (at {mm(x + 100)} {mm(y - 150)} 0) {font()})'
        f' (property "Footprint" "" (at {mm(x)} {mm(y)} 0) (effects (font (size 1.27 1.27)) (hide yes)))'
        f' (property "Datasheet" "" (at {mm(x)} {mm(y)} 0) (effects (font (size 1.27 1.27)) (hide yes)))'
        + "".join(f' (pin "{p[0]}" (uuid "{uid("pin", ref, p[0])}"))' for p in pins)
        + f' (instances (project "{PROJECT}" (path "/{ROOT}" (reference "{ref}") (unit 1)))))'
    )
    for pin in pins:
        number = pin[0]
        px, py = coords[number]
        xx, yy = mm(x + px), mm(y - py)
        net = nets[number]
        if net is None:
            placed.append(f'  (no_connect (at {xx} {yy}) (uuid "{uid("nc", ref, number)}"))')
        else:
            placed.append(
                f'  (label "{net}" (at {xx} {yy} 0) (fields_autoplaced yes)'
                f' {font()} (uuid "{uid("label", ref, number)}"))'
            )


TWO_PIN = {"1": (-300, 0), "2": (300, 0)}
TERM_PIN = {"1": (-300, 100), "2": (-300, -100)}

for channel, origin in (("L", 500), ("R", 8000)):
    add("J_MC_" + channel, "Terminal2", "MC RCA input", origin, 1800,
        {"1": "MC_HOT_" + channel, "2": "IGND_IN"}, TERM_PIN)
    add("T" + ("1" if channel == "L" else "2"), "LL1941_10PIN", "LL1941 1:16", origin + 1800, 1800,
        {"1": "T1_PRI_CT_" + channel, "2": "IGND_IN", "3": None, "4": "T1_PRI_CT_" + channel,
         "5": "MC_HOT_" + channel, "6": "T1_SEC_HOT_" + channel, "7": "T1_SEC_LINK_" + channel,
         "8": "IGND_IN", "9": "IGND_IN", "10": "T1_SEC_LINK_" + channel},
        {str(i): ((-700, 200 - (i - 1) * 100) if i <= 5 else (700, 200 - (i - 6) * 100))
         for i in range(1, 11)})
    add("J_MM_" + channel, "Terminal2", "MM RCA input", origin, 3300,
        {"1": "MM_HOT_" + channel, "2": "IGND_IN"}, TERM_PIN)
    add("K_SRC_" + channel, "RelaySPDT", "MM / MC break-before-make", origin + 3500, 2500,
        {"1": "INPUT_NODE_" + channel, "2": "T1_SEC_HOT_" + channel, "3": "MM_HOT_" + channel},
        {"1": (500, 0), "2": (-500, 150), "3": (-500, -150)})
    add("R49_" + channel, "R2", "49.3k", origin + 5000, 1800,
        {"1": "INPUT_NODE_" + channel, "2": "R49_SW_" + channel}, TWO_PIN)
    add("K49_" + channel, "RelayContact", "NC", origin + 6000, 1800,
        {"1": "R49_SW_" + channel, "2": "IGND_IN"}, TWO_PIN)
    for ref, value, kref, y in (("R12_" + channel, "12.1k", "K12_" + channel, 2600),
                                ("R59_" + channel, "59.0k", "K59_" + channel, 3000),
                                ("R147_" + channel, "147k", "K147_" + channel, 3400)):
        add(ref, "R2", value, origin + 5000, y,
            {"1": "INPUT_NODE_" + channel, "2": ref + "_SW"}, TWO_PIN)
        add(kref, "RelayContact", "NO", origin + 6000, y,
            {"1": ref + "_SW", "2": "IGND_IN"}, TWO_PIN)
    add("C_SH_" + channel, "C2", "50pF model allowance", origin + 5000, 4100,
        {"1": "INPUT_NODE_" + channel, "2": "IGND_IN"}, TWO_PIN)
    add("C_IN_" + channel, "C2", "2.2uF", origin + 5000, 4700,
        {"1": "INPUT_NODE_" + channel, "2": "PHONO_RIAA_IN_" + channel}, TWO_PIN)
    add("R_GRID_" + channel, "R2", "1M", origin + 6000, 4700,
        {"1": "PHONO_RIAA_IN_" + channel, "2": "IGND_IN"}, TWO_PIN)
    add("J_RIAA_" + channel, "Terminal2", "To existing E88CC MM / RIAA input", origin + 7200, 4700,
        {"1": "PHONO_RIAA_IN_" + channel, "2": "IGND_IN"}, TERM_PIN)

add("J_GND_BOUNDARY", "Terminal2", "IGND_IN / PHONO_SIG_GND_TRUNK separate terminals", 7800, 6500,
    {"1": "IGND_IN", "2": "PHONO_SIG_GND_TRUNK"}, TERM_PIN)

NOTES = [
    (7600, "STEREO INPUT / SIGNAL-GROUND INTERFACE"),
    (7900, "LL1941 per channel: pins 1-4 series link; pins 10-7 series link; pin 5 cartridge hot; pin 2 coax return; pin 6 secondary hot."),
    (8200, "Pins 8 (can/core) and 9 (secondary cold) return to IGND_IN. Pins 1+4 are NOT grounded. Pin 3 is NC."),
    (8500, "K_SRC is break-before-make. K49 NC; K12/K59/K147 NO and mutually exclusive."),
    (8800, "40 ohm label: K49 + K12. 100 ohm label: K49 + K59. 500 ohm label: K147 only (K49 open)."),
    (9100, "R49=49.3k; CSH=50pF model allowance; CIN=2.2uF; MM grid return=1M. Values remain candidate."),
    (9400, "J_GND_BOUNDARY exposes IGND_IN and PHONO_SIG_GND_TRUNK as separate terminals; no local link, chassis or PE connection is made."),
    (9700, "Transformer/connector footprints intentionally blank. Verify mechanical pin pitch/orientation before PCB assignment."),
    (10000, "MM mode: K49 closed; K12/K59/K147 open. This preserves the compensated 47k input termination."),
]
for index, (y, note) in enumerate(NOTES):
    placed.append(
        f'  (text "{note}" (exclude_from_sim no) (at {mm(1000)} {mm(y)} 0) {font()}'
        f' (uuid "{uid("note", index)}"))'
    )

header = [
    f'(kicad_sch (version 20250114) (generator "tube_amp_forge") (generator_version "1.0")',
    f'  (uuid "{ROOT}")',
    '  (paper "A3")',
    '  (title_block',
    '    (title "Tube Amp Forge — Stereo MM/MC Phono Input and LL1941 1:16")',
    '    (date "2026-12-03")',
    '    (rev "0.1")',
    '    (company "Tube Amp Forge")',
    '    (comment 1 "Functional stereo input capture; footprints intentionally unassigned pending hardware verification")',
    '    (comment 2 "IGND_IN isolated from PHONO_SIG_GND_TRUNK, chassis and PE at this boundary")',
    '    (comment 3 "Relay contacts are functional abstractions; coil/control implementation is outside this sheet")',
    '    (comment 4 "LL1941 pin numbers follow Lundahl R101123 component-side view")',
    '  )',
    '  (lib_symbols',
]
body = []
for name in LIB:
    body.extend(lib_symbol(name))
footer = [
    '  )',
    '  (sheet_instances (path "/" (page "1")))',
    '  (embedded_fonts no)',
    ')',
]
text = "\n".join(header + body + footer[:1] + placed + footer[1:]) + "\n"
(OUT / "stereo_phono_input.kicad_sch").write_text(text, encoding="utf-8")

# Native project library and project files, so ERC resolves the TAF symbols
# from the project instead of reporting a missing library.
lib_text = "\n".join(
    ['(kicad_symbol_lib (version 20250114) (generator "tube_amp_forge") (generator_version "1.0")']
    + [line[2:] if line.startswith("    ") else line for name in LIB for line in lib_symbol(name, prefix="")]
    + [")"]
) + "\n"
(OUT / "TAF.kicad_sym").write_text(lib_text, encoding="utf-8")
(OUT / "sym-lib-table").write_text(
    '(sym_lib_table (version 7)\n'
    '  (lib (name "TAF")(type "KiCad")(uri "${KIPRJMOD}/TAF.kicad_sym")(options "")'
    '(descr "Tube Amp Forge project symbols"))\n)\n', encoding="utf-8")
(OUT / f"{PROJECT}.kicad_pro").write_text(
    '{\n  "meta": {"filename": "stereo_phono_input.kicad_pro", "version": 3}\n}\n', encoding="utf-8")
print(f"Generated {OUT / 'stereo_phono_input.kicad_sch'}: {counter} symbols, 2 LL1941 channels")
