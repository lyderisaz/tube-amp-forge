"""Tube Amp Forge CAD library: footprints, part types, board model.

All geometry in millimetres. Footprint origin = centre of the courtyard.
Footprints are generic through-hole geometry from standard pitches. Parts whose
mechanical data must come from a datasheet (tube sockets excepted, transformers,
relays) use clearly named placeholder footprints: see PLACEHOLDER_FOOTPRINTS.
"""
import math
import uuid

NS = uuid.uuid5(uuid.NAMESPACE_URL, "tube-amp-forge/cad")


def uid(*p):
    return str(uuid.uuid5(NS, "/".join(str(x) for x in p)))


# ---------------------------------------------------------------- footprints
def _center(pads):
    xs = [p["x"] for p in pads]; ys = [p["y"] for p in pads]
    return (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2


def _fp(name, pads, margin=1.6, extra=None):
    cx, cy = _center(pads)
    for p in pads:
        p["x"] -= cx; p["y"] -= cy
    hw = max(abs(p["x"]) + p["w"] / 2 for p in pads) + margin
    hh = max(abs(p["y"]) + p["h"] / 2 for p in pads) + margin
    if extra:
        hw, hh = max(hw, extra[0] / 2), max(hh, extra[1] / 2)
    return dict(name=name, pads=pads, hw=hw, hh=hh)


def _pad(n, x, y, d=0.8, size=1.8, shape="circle"):
    return dict(n=str(n), x=x, y=y, w=size, h=size, drill=d, shape=shape)


def axial(pitch, d=0.8, size=1.8, body=(None, None)):
    pads = [_pad(1, 0, 0, d, size), _pad(2, pitch, 0, d, size)]
    return _fp(f"AXIAL_P{pitch:g}", pads, extra=body if body[0] else None)


def radial(pitch, dia=None, d=0.8, size=1.8, tag="CAP"):
    pads = [_pad(1, 0, 0, d, size), _pad(2, pitch, 0, d, size)]
    ex = (dia, dia) if dia else None
    return _fp(f"{tag}_P{pitch:g}" + (f"_D{dia:g}" if dia else ""), pads, extra=ex)


def noval(tag="NOVAL9"):
    """B9A socket: 9 pins on 11.89 mm circle, 36 deg apart, gap between pin 9 and 1."""
    r = 11.89 / 2
    pads = []
    for k in range(9):
        a = math.radians(90 + 36 * (k + 1) + 18)    # symmetric about the key gap
        pads.append(_pad(k + 1, r * math.cos(a), -r * math.sin(a), 1.3, 2.2))
    return _fp(tag, pads, margin=3.5, extra=(22, 22))


def octal(tag="OCTAL8"):
    """Octal 8-pin base: 17.46 mm pin circle, 45 deg spacing (key between pins 8 and 1)."""
    r = 17.46 / 2
    pads = []
    for k in range(8):
        a = math.radians(90 + 45 * (k + 1) + 22.5)
        pads.append(_pad(k + 1, r * math.cos(a), -r * math.sin(a), 1.5, 2.6))
    return _fp(tag, pads, margin=4, extra=(30, 30))


def header(n, pitch=2.54, rows=1, d=1.0, size=1.8, tag=None):
    pads = []
    per = n // rows
    for i in range(n):
        r, c = divmod(i, per)
        pads.append(_pad(i + 1, c * pitch, r * pitch, d, size, "circle"))
    return _fp(tag or f"HDR_{rows}x{per}", pads)


def terminal(n, pitch=5.08, d=1.4, size=3.0, tag=None):
    pads = [_pad(i + 1, i * pitch, 0, d, size) for i in range(n)]
    return _fp(tag or f"TERM_{n}_P{pitch:g}", pads, margin=2.5)


def dip(n, pitch=2.54, row=7.62, d=0.9, size=1.6):
    half = n // 2
    pads = []
    for i in range(half):
        pads.append(_pad(i + 1, 0, i * pitch, d, size, "oval" if False else "circle"))
    for i in range(half):
        pads.append(_pad(half + i + 1, row, (half - 1 - i) * pitch, d, size))
    return _fp(f"DIP{n}", pads)


def to220():
    pads = [_pad(i + 1, i * 2.54, 0, 1.2, 2.0) for i in range(3)]
    return _fp("TO220_V", pads, margin=3, extra=(10.5, 4.6))


def relay():
    """PLACEHOLDER generic DPDT signal-relay footprint (8 pads, 7.62 x 2.54 grid).
    Replace with the selected relay's footprint before manufacture."""
    pads = []
    names = ["1", "2", "3", "4", "5", "6", "7", "8"]
    for i in range(4):
        pads.append(_pad(i + 1, 0, i * 3.81, 1.0, 2.0))
        pads.append(_pad(i + 5, 7.62, (3 - i) * 3.81, 1.0, 2.0))
    return _fp("RELAY_DPDT_PLACEHOLDER", pads, margin=2)


FOOTPRINTS = {}


def get_fp(spec):
    """spec: tuple (kind, args...)."""
    if spec in FOOTPRINTS:
        return FOOTPRINTS[spec]
    kind, *a = spec
    fp = {"axial": axial, "radial": radial, "noval": noval, "octal": octal,
          "header": header, "terminal": terminal, "dip": dip, "to220": to220,
          "relay": relay}[kind](*a)
    FOOTPRINTS[spec] = fp
    return fp


PLACEHOLDER_FOOTPRINTS = {"RELAY_DPDT_PLACEHOLDER": "select relay and replace footprint",
                          "OCTAL8": "6E5, GZ34S, 0D3 base pin mapping must be confirmed from datasheets"}

# ---------------------------------------------------------------- tube pin maps
# B9A twin triode (ECC83/ECC88/ECC99 family): pins 1-3 section 2 (a, g, k); 6-8 section 1; 4,5 heater; 9 heater CT
TUBE_B9A = {"A1": 6, "G1": 7, "K1": 8, "A2": 1, "G2": 2, "K2": 3, "H1": 4, "H1b": 5, "HCT": 9}


# ---------------------------------------------------------------- board model
class Part:
    def __init__(self, ref, ptype, value, pins, fp, group="misc", note=""):
        self.ref, self.ptype, self.value = ref, ptype, value
        self.pins = pins            # ordered list of (pinname, padnumber, net)
        self.fp, self.group, self.note = fp, group, note
        self.x = self.y = 0.0
        self.rot = 0


class Board:
    def __init__(self, name, title):
        self.name, self.title = name, title
        self.parts = []
        self.count = {}
        self.netclass = {}          # net -> class name
        self.groups = []

    def _ref(self, prefix):
        self.count[prefix] = self.count.get(prefix, 0) + 1
        return f"{prefix}{self.count[prefix]}"

    # generic constructors
    def R(self, a, b, value, pitch=10.16, group="misc", ref=None, note=""):
        return self._add(ref or self._ref("R"), "R", value, [("1", 1, a), ("2", 2, b)],
                         ("axial", pitch), group, note)

    def C(self, a, b, value, pitch=5.08, dia=None, polar=False, group="misc", ref=None, note=""):
        ptype = "CP" if polar else "C"
        return self._add(ref or self._ref("C"), ptype, value, [("1", 1, a), ("2", 2, b)],
                         ("radial", pitch, dia, 0.8, 1.8, "CAP"), group, note)

    def _add(self, ref, ptype, value, pins, fp, group, note):
        p = Part(ref, ptype, value, pins, fp, group, note)
        self.parts.append(p)
        return p

    def tube(self, ref, ttype, nets, group="tubes", note=""):
        """nets: dict of pin function -> net (A1,G1,K1,A2,G2,K2,H1,HCT). Unused sections: omit."""
        pins = []
        for name, num in TUBE_B9A.items():
            net = nets.get(name)
            if name == "H1b":
                net = nets.get("H1")
            pins.append((name, num, net))
        return self._add(ref, "TUBE", ttype, pins, ("noval",), group, note)

    def octal_tube(self, ref, ttype, nets, group="tubes", note=""):
        pins = [(n, i + 1, nets.get(n)) for i, n in enumerate(["P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8"])]
        return self._add(ref, "TUBE8", ttype, pins, ("octal",), group, note)

    def conn(self, ref, nets, group="conn", pitch=5.08, note="", value=None):
        pins = [(str(i + 1), i + 1, n) for i, n in enumerate(nets)]
        return self._add(ref, "CONN", value or f"{len(nets)}-pin", pins,
                         ("terminal", len(nets), pitch), group, note)

    def hdr(self, ref, nets, group="conn", note="", value=None, rows=1):
        pins = [(str(i + 1), i + 1, n) for i, n in enumerate(nets)]
        return self._add(ref, "CONN", value or f"{len(nets)}-pin header", pins,
                         ("header", len(nets), 2.54, rows), group, note)

    def relay(self, ref, coil_p, coil_n, com1, no1, nc1, com2, no2, nc2, group="relays", note=""):
        # pad numbering of the placeholder: 1..4 left column top->bottom, 5..8 right column bottom->top
        pins = [("COIL+", 1, coil_p), ("COIL-", 2, coil_n), ("COM1", 3, com1), ("NO1", 4, no1),
                ("NC1", 8, nc1), ("COM2", 7, com2), ("NO2", 6, no2), ("NC2", 5, nc2)]
        return self._add(ref, "RELAY", "DPDT signal relay", pins, ("relay",), group, note)

    def mosfet(self, ref, value, g, d, s, group="psu", note=""):
        return self._add(ref, "Q", value, [("G", 1, g), ("D", 2, d), ("S", 3, s)], ("to220",), group, note)

    def ic(self, ref, value, names_nets, group="misc", note=""):
        n = len(names_nets)
        pins = [(nm, i + 1, net) for i, (nm, net) in enumerate(names_nets)]
        return self._add(ref, "IC", value, pins, ("dip", n), group, note)

    # derived
    def nets(self):
        s = []
        for p in self.parts:
            for _, _, n in p.pins:
                if n and n not in s:
                    s.append(n)
        return s
