"""KiCad file writers: native .kicad_sch (net labels), .kicad_pcb, project, library tables."""
import json
from pathlib import Path
from .lib import uid, get_fp

FONT = "(effects (font (size 1.27 1.27)))"


# ------------------------------------------------------------------ schematic
def _sym_key(p):
    return p.ptype + "_" + "_".join(n for n, _, _ in p.pins) if p.ptype in ("TUBE", "TUBE8", "IC", "CONN", "RELAY", "Q") else p.ptype


def _sym_name(p):
    if p.ptype in ("R", "C", "CP"):
        return p.ptype
    return f"{p.ptype}_{len(p.pins)}_{abs(hash(tuple(n for n, _, _ in p.pins))) % 10**6}"


def _layout(p):
    """Return (half_w, half_h, pin_positions{padnum:(x,y,angle)}, body rect)."""
    n = len(p.pins)
    if p.ptype in ("R", "C", "CP"):
        return (2.54, 1.0, {1: (-5.08, 0, 0), 2: (5.08, 0, 180)}, (-2.54, 1.0, 2.54, -1.0))
    left = (n + 1) // 2
    right = n - left
    h = max(left, right) * 2.54 / 2 + 1.27
    pos = {}
    for i, (name, num, net) in enumerate(p.pins):
        if i < left:
            pos[num] = (-10.16, (left - 1) * 1.27 - i * 2.54, 0)
        else:
            j = i - left
            pos[num] = (10.16, (right - 1) * 1.27 - j * 2.54, 180)
    return (7.62, h, pos, (-7.62, h, 7.62, -h))


def lib_symbol(p, name, prefix=""):
    hw, hh, pos, (x1, y1, x2, y2) = _layout(p)
    ref = {"R": "R", "C": "C", "CP": "C", "TUBE": "V", "TUBE8": "V", "CONN": "J",
           "RELAY": "K", "Q": "Q", "IC": "U", "XFMR": "T"}[p.ptype]
    full = prefix + name
    out = [f'    (symbol "{full}" (pin_names (offset 0)) (exclude_from_sim no) (in_bom yes) (on_board yes)',
           f'      (property "Reference" "{ref}" (at 0 {y1 + 2.5:.2f} 0) {FONT})',
           f'      (property "Value" "{name}" (at 0 {-y1 - 2.5:.2f} 0) {FONT})',
           f'      (property "Footprint" "TAF:{get_fp(p.fp)["name"]}" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))',
           '      (property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))',
           f'      (symbol "{name}_0_1"',
           f'        (rectangle (start {x1} {y1}) (end {x2} {y2}) (stroke (width 0) (type default)) (fill (type background))))',
           f'      (symbol "{name}_1_1"']
    for pname, num, net in p.pins:
        px, py, ang = pos[num]
        length = abs(px) - abs(x1)
        out.append(f'        (pin passive line (at {px} {py:.3f} {ang}) (length {length:.3f})'
                   f' (name "{pname}" {FONT}) (number "{num}" {FONT}))')
    out += ["      )", "    )"]
    return out


def write_schematic(board, outdir, project, paper="A0"):
    outdir = Path(outdir); outdir.mkdir(parents=True, exist_ok=True)
    root = uid("root", board.name)
    syms, placed = {}, []
    # layout: groups in column blocks
    groups = {}
    for p in board.parts:
        groups.setdefault(p.group, []).append(p)
    gx = 15.0
    for gname, parts in groups.items():
        y = 25.0; colw = 0; x = gx
        placed.append(f'  (text "== {gname} ==" (exclude_from_sim no) (at {x:.2f} {y - 8:.2f} 0) {FONT} (uuid "{uid("g", board.name, gname)}"))')
        for p in parts:
            name = _sym_name(p)
            syms.setdefault(name, p)
            hw, hh, pos, _ = _layout(p)
            if y + 2 * hh + 6 > 790:
                y = 25.0; x += 50; 
            cx, cy = x + 15, y + hh + 3
            props = (f' (property "Reference" "{p.ref}" (at {cx - 6:.2f} {cy - hh - 2:.2f} 0) {FONT})'
                     f' (property "Value" "{p.value}" (at {cx - 6:.2f} {cy + hh + 2:.2f} 0) {FONT})'
                     f' (property "Footprint" "TAF:{get_fp(p.fp)["name"]}" (at {cx} {cy} 0) (effects (font (size 1.27 1.27)) (hide yes)))'
                     f' (property "Datasheet" "" (at {cx} {cy} 0) (effects (font (size 1.27 1.27)) (hide yes)))')
            pinsx = "".join(f' (pin "{num}" (uuid "{uid("pin", board.name, p.ref, num)}"))' for _, num, _ in p.pins)
            placed.append(f'  (symbol (lib_id "TAF:{name}") (at {cx:.2f} {cy:.2f} 0) (unit 1) (exclude_from_sim no) (in_bom yes)'
                          f' (on_board yes) (dnp no) (uuid "{uid("sym", board.name, p.ref)}"){props}{pinsx}'
                          f' (instances (project "{project}" (path "/{root}" (reference "{p.ref}") (unit 1)))))')
            for pname, num, net in p.pins:
                px, py, ang = pos[num]
                ex, ey = cx + px, cy - py
                if net is None:
                    placed.append(f'  (no_connect (at {ex:.3f} {ey:.3f}) (uuid "{uid("nc", board.name, p.ref, num)}"))')
                else:
                    placed.append(f'  (label "{net}" (at {ex:.3f} {ey:.3f} {0 if ang == 0 else 180}) (fields_autoplaced yes) {FONT}'
                                  f' (uuid "{uid("lbl", board.name, p.ref, num)}"))')
            y += 2 * hh + 6
        gx = x + 55
    header = [f'(kicad_sch (version 20250114) (generator "tube_amp_forge") (generator_version "1.0")',
              f'  (uuid "{root}")', f'  (paper "{paper}")',
              '  (title_block', f'    (title "{board.title}")', '    (date "2026-12-05")', '    (rev "1.0")',
              '    (company "Tube Amp Forge")',
              '    (comment 1 "Generated from scripts/cad/forge board data; values follow docs/DESIGN_BOOK_v1.0.md")',
              '    (comment 2 "Not reviewed for manufacture; placeholder footprints are named PLACEHOLDER in the PCB")',
              '  )', '  (lib_symbols']
    body = []
    for name, p in syms.items():
        body += lib_symbol(p, name, "TAF:")
    text = "\n".join(header + body + ["  )"] + placed + ['  (sheet_instances (path "/" (page "1")))', '  (embedded_fonts no)', ')']) + "\n"
    (outdir / f"{project}.kicad_sch").write_text(text, encoding="utf-8")
    lib = ['(kicad_symbol_lib (version 20250114) (generator "tube_amp_forge") (generator_version "1.0")']
    for name, p in syms.items():
        lib += [l[2:] if l.startswith("    ") else l for l in lib_symbol(p, name, "")]
    lib.append(")")
    (outdir / "TAF.kicad_sym").write_text("\n".join(lib) + "\n", encoding="utf-8")
    (outdir / "sym-lib-table").write_text(
        '(sym_lib_table (version 7)\n  (lib (name "TAF")(type "KiCad")(uri "${KIPRJMOD}/TAF.kicad_sym")(options "")(descr "Tube Amp Forge generated symbols"))\n)\n',
        encoding="utf-8")
    return len(board.parts)


# ------------------------------------------------------------------ PCB
def write_pcb(board, outdir, project, outline, tracks, vias, netclasses):
    """outline: (x1,y1,x2,y2) mm. tracks: list of (x1,y1,x2,y2,w,layer,net). vias: list of (x,y,net)."""
    outdir = Path(outdir)
    nets = [""] + board.nets()
    nid = {n: i for i, n in enumerate(nets)}
    nm = lambda n: ("/" + n) if n else n
    o = ['(kicad_pcb (version 20241229) (generator "tube_amp_forge") (generator_version "1.0")',
         '  (general (thickness 1.6) (legacy_teardrops no))', '  (paper "A3")',
         '  (layers (0 "F.Cu" signal) (2 "B.Cu" signal) (9 "F.Adhes" user "F.Adhesive") (11 "B.Adhes" user "B.Adhesive")'
         ' (13 "F.Paste" user) (15 "B.Paste" user) (5 "F.SilkS" user "F.Silkscreen") (7 "B.SilkS" user "B.Silkscreen")'
         ' (1 "F.Mask" user) (3 "B.Mask" user) (17 "Dwgs.User" user "User.Drawings") (19 "Cmts.User" user "User.Comments")'
         ' (25 "Edge.Cuts" user) (27 "Margin" user) (31 "F.CrtYd" user "F.Courtyard") (29 "B.CrtYd" user "B.Courtyard")'
         ' (35 "F.Fab" user) (33 "B.Fab" user))',
         '  (setup (pad_to_mask_clearance 0.05) (allow_soldermask_bridges_in_footprints no)'
         ' (pcbplotparams (layerselection 0x00010fc_ffffffff) (plot_on_all_layers_selection 0x0000000_00000000) (outputformat 1)))']
    for n, i in nid.items():
        o.append(f'  (net {i} "{nm(n)}")')
    for p in board.parts:
        fp = get_fp(p.fp)
        name = "TAF:" + fp["name"]
        o.append(f'  (footprint "{name}" (layer "F.Cu") (uuid "{uid("fp", board.name, p.ref)}") (at {p.x:.3f} {p.y:.3f} {p.rot})')
        o.append(f'    (property "Reference" "{p.ref}" (at 0 {-fp["hh"] - 1:.2f} 0) (layer "F.SilkS") (uuid "{uid("fpr", board.name, p.ref)}") (effects (font (size 1 1) (thickness 0.15))))')
        o.append(f'    (property "Value" "{p.value}" (at 0 {fp["hh"] + 1:.2f} 0) (layer "F.Fab") (uuid "{uid("fpv", board.name, p.ref)}") (effects (font (size 1 1) (thickness 0.15))))')
        hw, hh = fp["hw"], fp["hh"]
        o.append(f'    (fp_rect (start {-hw:.3f} {-hh:.3f}) (end {hw:.3f} {hh:.3f}) (stroke (width 0.05) (type default)) (fill no) (layer "F.CrtYd") (uuid "{uid("crt", board.name, p.ref)}"))')
        by_num = {num: net for _, num, net in p.pins}
        for pad in fp["pads"]:
            net = by_num.get(int(pad["n"]))
            netpart = f' (net {nid[net]} "{nm(net)}")' if net else ""
            o.append(f'    (pad "{pad["n"]}" thru_hole {pad["shape"]} (at {pad["x"]:.3f} {pad["y"]:.3f}) (size {pad["w"]} {pad["h"]})'
                     f' (drill {pad["drill"]}) (layers "*.Cu" "*.Mask"){netpart} (uuid "{uid("pad", board.name, p.ref, pad["n"])}"))')
        o.append("    )")
    x1, y1, x2, y2 = outline
    o.append(f'  (gr_rect (start {x1:.2f} {y1:.2f}) (end {x2:.2f} {y2:.2f}) (stroke (width 0.1) (type default)) (fill no) (layer "Edge.Cuts") (uuid "{uid("edge", board.name)}"))')
    for k, (ax, ay, bx, by, w, layer, net) in enumerate(tracks):
        o.append(f'  (segment (start {ax:.3f} {ay:.3f}) (end {bx:.3f} {by:.3f}) (width {w}) (layer "{layer}") (net {nid[net]}) (uuid "{uid("seg", board.name, k)}"))')
    for k, (x, y, net) in enumerate(vias):
        o.append(f'  (via (at {x:.3f} {y:.3f}) (size 0.9) (drill 0.5) (layers "F.Cu" "B.Cu") (net {nid[net]}) (uuid "{uid("via", board.name, k)}"))')
    o.append(")")
    (outdir / f"{project}.kicad_pcb").write_text("\n".join(o) + "\n", encoding="utf-8")
    # project file with net classes + custom rule for the HV clearance
    classes = [{"name": "Default", "clearance": 0.25, "track_width": 0.3, "via_diameter": 0.9, "via_drill": 0.5,
                "diff_pair_gap": 0.25, "diff_pair_via_gap": 0.25, "diff_pair_width": 0.2, "microvia_diameter": 0.3,
                "microvia_drill": 0.1, "wire_width": 6, "bus_width": 12, "line_style": 0, "pcb_color": "rgba(0, 0, 0, 0.000)",
                "schematic_color": "rgba(0, 0, 0, 0.000)"}]
    pats = []
    for cname, (clr, width, nets_) in netclasses.items():
        d = dict(classes[0]); d.update(name=cname, clearance=clr, track_width=width)
        classes.append(d)
        pats += [{"netclass": cname, "pattern": "/" + n} for n in nets_]
    pro = {"meta": {"filename": f"{project}.kicad_pro", "version": 3},
           "net_settings": {"classes": classes, "meta": {"version": 3}, "net_colors": None,
                            "netclass_assignments": None, "netclass_patterns": pats},
           "board": {"design_settings": {"rules": {"min_clearance": 0.2, "min_track_width": 0.2,
                                                    "min_via_diameter": 0.6, "min_through_hole_diameter": 0.3}}}}
    (outdir / f"{project}.kicad_pro").write_text(json.dumps(pro, indent=2) + "\n", encoding="utf-8")
    rules = ["(version 1)"]
    for cname, (clr, width, nets_) in netclasses.items():
        if clr > 0.25:
            rules.append(f'(rule "{cname}_clearance" (condition "A.NetClass == \'{cname}\' || B.NetClass == \'{cname}\'") (constraint clearance (min {clr}mm)))')
    (outdir / f"{project}.kicad_dru").write_text("\n".join(rules) + "\n", encoding="utf-8")
