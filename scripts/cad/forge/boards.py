"""Board data. Values and topology mirror simulation/line_out/*_v1_0.cir (single source: those netlists)."""
from .lib import Board

HV = {"HV250": (0.8, 0.5), "HV180": (0.6, 0.4), "REF1": (0.4, 0.3), "REF2": (0.4, 0.3),
      "VNEG150": (0.6, 0.4), "GND": (0.25, 0.6), "HEAT_A": (0.25, 0.6), "HEAT_B": (0.25, 0.6)}


def line_channel():
    b = Board("line_channel", "Line stage + RCA + XLR, one channel (D-026, D-025, XLR)")
    G = "GND"
    # connectors
    b.conn("J1", ["LIN", G], "conn", note="line input from ladder/selector")
    b.conn("J2", ["OUT_RCA", G], "conn", note="RCA out")
    b.conn("J3", ["XA", "XB", G], "conn", note="XLR out hot/cold/shield")
    b.conn("J4", ["HV250", "HV180", "REF1", "REF2", "VNEG150", G, "HEAT_A", "HEAT_B"], "conn", note="supply in", pitch=5.08)
    # volume buffer E88CC section 1
    b.R("S1", G, "100k", group="input", note="Rin")
    b.C("S1", "LIN", "2.2u", pitch=7.5, group="input", ref="Cin0")
    b.R("LIN", "VG", "50k", group="input", ref="Rvol")
    b.R("VG", "REF1", "50k", group="input", ref="Rterm")
    b.tube("V1", "JJ E88CC", {"A1": "HV180", "G1": "VG", "K1": "KB", "H1": "HEAT_A", "HCT": "HEAT_B"}, "buffer")
    b.R("KB", G, "6.8k", group="buffer", ref="Rkb")
    b.C("KB", "TI", "22u", pitch=7.5, polar=True, group="buffer", ref="Cb")
    # tone network (flat reference values)
    b.R("TI", "TB", "10k", group="tone", ref="Rt1")
    b.R("TB", "BW", "10k", group="tone", ref="RbT")
    b.R("BW", "BB", "10k", group="tone", ref="RbB")
    b.C("TB", "BW", "51n", pitch=7.5, group="tone", ref="Ct1")
    b.C("BB", "BW", "51n", pitch=7.5, group="tone", ref="Ct2")
    b.R("BB", G, "10k", group="tone", ref="Rt3")
    b.R("BW", "TO", "680", group="tone", ref="Rt4")
    b.R("TO", G, "1.5Meg", group="tone", ref="Rt5")
    b.C("TI", "TT", "2n", pitch=7.5, group="tone", ref="Ct3")
    b.R("TT", "TO", "10k", group="tone", ref="RtT")
    b.R("TO", "TL", "10k", group="tone", ref="RtB")
    b.C("TL", G, "2n", pitch=7.5, group="tone", ref="Ct4")
    # D-026: V2 = ECC83S sections U1(1) U2(2); V3 = ECC83S section U3 (1)
    b.C("TO", "G1", "0.47u", pitch=10, group="d026", ref="Cin")
    b.R("G1", G, "1Meg", group="d026", ref="Rg1")
    b.R("HV250", "P1", "68k", group="d026", ref="Rp1")
    b.R("K1", G, "2.26k", group="d026", ref="Rk1")
    b.C("P1", "G2", "0.47u", pitch=10, group="d026", ref="Cc1")
    b.R("G2", G, "1Meg", group="d026", ref="Rg2")
    b.R("HV250", "P2", "68k", group="d026", ref="Rp2")
    b.R("K2", G, "2.26k", group="d026", ref="Rk2")
    b.C("P2", "G2", "5p", pitch=5.08, group="d026", ref="Ccomp")
    b.tube("V2", "JJ ECC83S", {"A1": "P1", "G1": "G1", "K1": "K1", "A2": "P2", "G2": "G2", "K2": "K2",
                               "H1": "HEAT_A", "HCT": "HEAT_B"}, "d026")
    b.C("P2", "G3", "0.47u", pitch=10, group="d026", ref="Cc2")
    b.R("G3", "REF1", "1Meg", group="d026", ref="Rg3")
    b.R("K3", G, "40.2k", group="d026", ref="Rk3")
    b.tube("V3", "JJ ECC83S", {"A1": "HV250", "G1": "G3", "K1": "K3", "H1": "HEAT_A", "HCT": "HEAT_B"}, "d026")
    b.C("K3", "O26", "220u", pitch=7.5, polar=True, group="d026", ref="Cout3")
    b.R("O26", G, "1Meg", group="d026", ref="Rleak")
    b.R("O26", "FB", "30k", group="d026", ref="Rfb")
    b.C("FB", "K1", "22u", pitch=7.5, polar=True, group="d026", ref="Cfb")
    # D-025 RCA follower: ECC99 both sections parallel
    b.C("O26", "G4", "1u", pitch=10, group="rca", ref="Cc3")
    b.R("G4", "REF2", "1.95Meg", group="rca", ref="Rg4")
    b.tube("V4", "JJ ECC99", {"A1": "HV250", "G1": "G4", "K1": "KA", "A2": "HV250", "G2": "G4", "K2": "KB2",
                              "H1": "HEAT_A", "HCT": "HEAT_B"}, "rca")
    b.R("KA", "KC", "22", group="rca", ref="Rbal1")
    b.R("KB2", "KC", "22", group="rca", ref="Rbal2")
    b.R("KC", G, "2.8k", group="rca", ref="Rkc")
    b.C("KC", "OUT_RCA", "220u", pitch=7.5, polar=True, group="rca", ref="Cout")
    # XLR: differential TA/TB with E88CC CCS tail, followers FA/FB
    b.C("OUT_RCA", "PI", "4.7u", pitch=10, group="xlr", ref="Cx")
    b.R("PI", "GA", "10k", group="xlr", ref="Rin1")
    b.R("HV180", "PA", "10k", group="xlr", ref="RpA")
    b.R("HV180", "PB", "10k", group="xlr", ref="RpB")
    b.tube("V5", "JJ E88CC", {"A1": "PA", "G1": "GA", "K1": "KT", "A2": "PB", "G2": "GB", "K2": "KT",
                              "H1": "HEAT_A", "HCT": "HEAT_B"}, "xlr")
    b.tube("V6", "JJ E88CC", {"A1": "KT", "G1": "GC", "K1": "KC2", "H1": "HEAT_A", "HCT": "HEAT_B"}, "xlr")
    b.R("KC2", "VNEG150", "6.07k", group="xlr", ref="Rkcc")
    b.R("GC", G, "1Meg", group="xlr", ref="RgcBias", note="CCS grid bias network: set -50 V tap from VNEG150 divider")
    b.R("GC", "VNEG150", "2.0Meg", group="xlr", ref="RgcDiv")
    b.tube("V7", "JJ E88CC", {"A1": "HV180", "G1": "PA", "K1": "KA2", "A2": "HV180", "G2": "PB", "K2": "KB3",
                              "H1": "HEAT_A", "HCT": "HEAT_B"}, "xlr")
    b.R("KA2", G, "10k", group="xlr", ref="RkXA")
    b.R("KB3", G, "10k", group="xlr", ref="RkXB")
    b.C("KA2", "XA", "470u", pitch=7.5, polar=True, group="xlr", ref="CoA")
    b.C("KB3", "XB", "470u", pitch=7.5, polar=True, group="xlr", ref="CoB")
    b.R("XA", G, "1Meg", group="xlr", ref="RdA")
    b.R("XB", G, "1Meg", group="xlr", ref="RdB")
    b.R("XB", "GB", "11k", group="xlr", ref="Rfb2")
    b.R("GB", G, "10k", group="xlr", ref="Rgb")
    b.R("XA", "GA", "11k", group="xlr", ref="RfA")
    return b




def phono_channel():
    b = Board("phono_channel", "MM phono channel (E88CC, RIAA, ECC83S), one channel; MC step-up off-board")
    G = "GND"
    b.conn("J1", ["PH_IN", G], "conn", note="cartridge / MC transformer secondary")
    b.conn("J2", ["PH_OUT", G], "conn", note="to line selector")
    b.conn("J3", ["HV250", "HV180", "REF1", G, "HEATDC_P", "HEATDC_N"], "conn", note="supply in: DC heater for phono")
    b.R("PH_IN", G, "49.3k", group="input", ref="Rload")
    b.C("PH_IN", G, "50p", pitch=5.08, group="input", ref="Cinput")
    b.C("PH_IN", "G1", "2.2u", pitch=7.5, group="input", ref="Cic")
    b.R("G1", G, "1Meg", group="input", ref="Rgrid1")
    b.R("HV250", "P1", "100k", group="s1", ref="Rplate1")
    b.R("K1", G, "1.5k", group="s1", ref="Rk1")
    b.tube("V1", "JJ E88CC", {"A1": "P1", "G1": "G1", "K1": "K1", "A2": "HV180", "G2": "G2", "K2": "K2",
                              "H1": "HEATDC_P", "HCT": "HEATDC_N"}, "s1")
    b.C("P1", "G2", "22u", pitch=7.5, polar=True, group="s1", ref="Ccouple1")
    b.R("G2", "REF1", "1Meg", group="s1", ref="Rgrid2")
    b.R("K2", G, "6.8k", group="s1", ref="Rk2")
    b.C("K2", "RIAA_IN", "22u", pitch=7.5, polar=True, group="riaa", ref="Ccouple2")
    b.R("RIAA_IN", "RIAA_OUT", "10.2k", group="riaa", ref="Rr1")
    b.R("RIAA_OUT", "RIAA_MID", "806", group="riaa", ref="Rr2")
    b.C("RIAA_OUT", "RIAA_MID", "100n", pitch=7.5, group="riaa", ref="Cr2")
    b.C("RIAA_MID", G, "293n", pitch=10, group="riaa", ref="Cr1", note="E12/E24 pair to trim to 293n")
    b.C("RIAA_OUT", "G3", "2.2u", pitch=7.5, group="s2", ref="Cout")
    b.R("G3", G, "1Meg", group="s2", ref="Rgrid3")
    b.R("HV250", "P3", "180k", group="s2", ref="Rplate3")
    b.R("K3", G, "1.5k", group="s2", ref="Rk3")
    b.C("K3", G, "470u", pitch=5.08, polar=True, group="s2", ref="Ck3")
    b.tube("V2", "JJ ECC83S", {"A1": "P3", "G1": "G3", "K1": "K3", "A2": "HV250", "G2": "G4", "K2": "K4",
                               "H1": "HEATDC_P", "HCT": "HEATDC_N"}, "s2")
    b.C("P3", "G4", "22u", pitch=7.5, polar=True, group="s2", ref="Ccouple3")
    b.R("G4", "REF1", "1Meg", group="s2", ref="Rgrid4")
    b.R("K4", G, "40.2k", group="s2", ref="Rk4")
    b.C("K4", "PH_OUT", "22u", pitch=7.5, polar=True, group="s2", ref="Cout_phono")
    b.R("PH_OUT", G, "100k", group="s2", ref="Rload_out")
    return b


LADDER = [(0.5, "1.43k", "866k"), (1, "2.87k", "432k"), (2, "5.76k", "215k"), (4, "11.3k", "105k"),
          (8, "21.5k", "47.5k"), (16, "36.5k", "16.2k"), (32, "47.5k", "2.52k")]


def ladder():
    b = Board("ladder", "Stereo relay binary T-pad volume ladder, 7 bits, ULN2803 coil driver")
    G = "GND"
    b.hdr("J1", ["CTL0", "CTL1", "CTL2", "CTL3", "CTL4", "CTL5", "CTL6", "+12V", G], "conn", note="control")
    b.conn("J2", ["L_IN", "R_IN", G], "conn", note="line in")
    b.conn("J3", ["L_OUT", "R_OUT", G], "conn", note="to line stage / buffer")
    b.ic("U1", "ULN2803A", [("IN1", "CTL0"), ("IN2", "CTL1"), ("IN3", "CTL2"), ("IN4", "CTL3"), ("IN5", "CTL4"),
                            ("IN6", "CTL5"), ("IN7", "CTL6"), ("IN8", G), ("GND", G), ("COM", "+12V"),
                            ("O8", None), ("O7", "COIL6"), ("O6", "COIL5"), ("O5", "COIL4"), ("O4", "COIL3"),
                            ("O3", "COIL2"), ("O2", "COIL1"), ("O1", "COIL0")], "driver",
         note="DIP-18 pin order per datasheet: 1-8 inputs, 9 GND, 10 COM, 11-18 outputs (O8..O1)")
    for ch in ("L", "R"):
        prev = f"{ch}_IN"
        for i, (db, rs, rsh) in enumerate(LADDER):
            nxt = f"{ch}_OUT" if i == len(LADDER) - 1 else f"{ch}_S{i}"
            byp = f"{ch}_BYP{i}"
            pa, pb, mid = f"{ch}_PA{i}", f"{ch}_PB{i}", f"{ch}_M{i}"
            b.relay(f"K{ch}{i}", "+12V", f"COIL{i}", prev, pa, byp, nxt, pb, byp, group=f"relays_{ch}",
                    note=f"{db} dB stage")
            b.R(pa, mid, rs, group=f"pads_{ch}", ref=f"R{ch}s{i}a")
            b.R(mid, pb, rs, group=f"pads_{ch}", ref=f"R{ch}s{i}b")
            b.R(mid, G, rsh, group=f"pads_{ch}", ref=f"R{ch}h{i}")
            prev = nxt
    return b


def psu():
    b = Board("psu", "Power supply: GZ34S raw B+, 250 V/180 V MOSFET regulators, -150 V, 12 V, phono DC heater")
    G = "GND"
    b.conn("J1", ["HVAC_A", "HVAC_CT", "HVAC_B"], "mains_side", note="300-0-300 V AC", pitch=7.62)
    b.conn("J2", ["RECT_H1", "RECT_H2"], "mains_side", note="GZ34S heater 5 V")
    b.conn("J3", ["NEGAC_A", "NEGAC_B"], "mains_side", note="130 V AC, 0.1 A")
    b.conn("J4", ["V12AC_A", "V12AC_B"], "mains_side", note="12 V AC, 1 A")
    b.conn("J5", ["HEAT8_A", "HEAT8_B"], "mains_side", note="8 V AC for phono DC heater")
    b.conn("J6", ["HV250", "HV180", "REF1", "REF2", "VNEG150", "+12V", G, "HEATDC_P", "HEATDC_N"], "out", note="to boards")
    b.octal_tube("V1", "JJ GZ34S", {"P2": "RECT_H1", "P8": "RECT_H2", "P4": "HVAC_A", "P6": "HVAC_B"}, "rect",
                 note="octal pin map from rectifier datasheet to verify; cathode = filament; HVRAW from RECT_H2")
    b.R("RECT_H2", "HVRAW", "0", group="rect", ref="Rjump", note="cathode/filament tie: 0 ohm link")
    b.C("HVRAW", G, "47u", pitch=10, dia=18, polar=True, group="filter", ref="C1", note="450 V, <=60 uF limit")
    b.R("HVRAW", "HVX", "150", pitch=20.32, group="filter", ref="R1", note="25 W")
    b.C("HVX", G, "470u", pitch=10, dia=25, polar=True, group="filter", ref="C2", note="450 V")
    b.R("HVRAW", G, "68k", pitch=20.32, group="filter", ref="Rbl1", note="3 W bleeder")
    b.R("HVX", G, "68k", pitch=20.32, group="filter", ref="Rbl2", note="3 W bleeder")
    # 250 V source-follower regulator
    b.R("HVX", "ZG1", "47k", pitch=15.24, group="reg250", ref="Rz1")
    b.R("ZG1", "ZG1b", "1Meg", group="reg250", ref="Rz1b", note="gate bias filter")
    b.C("ZG1", G, "1u", pitch=7.5, group="reg250", ref="Cz1")
    b.R("ZG1", "ZG1c", "56k", group="reg250", ref="Rzz", note="zener string: 200 V + 56 V reference ~256 V; trim at bring-up")
    b.R("ZG1c", G, "1k", group="reg250", ref="Rzs")
    b.mosfet("Q1", "IRF830 type, 500 V, heatsink", "ZG1", "HVX", "HV250", "reg250")
    b.R("HV250", G, "820k", group="reg250", ref="Rl1", note="min load")
    b.C("HV250", G, "47u", pitch=7.5, polar=True, group="reg250", ref="C3")
    # 180 V regulator from 250 V
    b.R("HV250", "ZG2", "47k", pitch=15.24, group="reg180", ref="Rz2")
    b.R("ZG2", G, "1k", group="reg180", ref="Rzs2", note="ref string ~185 V: zener 180 V + 5 V; trim at bring-up")
    b.C("ZG2", G, "1u", pitch=7.5, group="reg180", ref="Cz2")
    b.mosfet("Q2", "IRF830 type, heatsink", "ZG2", "HV250", "HV180", "reg180")
    b.R("HV180", G, "820k", group="reg180", ref="Rl2")
    b.C("HV180", G, "47u", pitch=7.5, polar=True, group="reg180", ref="C4")
    # island decoupling for phono
    b.R("HV250", "HV250_PH", "1k", group="islands", ref="Ri1")
    b.C("HV250_PH", G, "470u", pitch=7.5, dia=16, polar=True, group="islands", ref="Ci1")
    # reference rails
    b.R("HV250", "REF1", "100k", group="refs", ref="Rr1a")
    b.R("REF1", G, "47k", group="refs", ref="Rr1b", note="~80 V")
    b.C("REF1", G, "10u", pitch=5.08, polar=True, group="refs", ref="Cr1")
    b.R("HV250", "REF2", "100k", group="refs", ref="Rr2a")
    b.R("REF2", G, "63k", group="refs", ref="Rr2b", note="~96.4 V: trim")
    b.C("REF2", G, "10u", pitch=5.08, polar=True, group="refs", ref="Cr2")
    # -150 V bridge
    for k, (a, c, ref) in enumerate([("NEGAC_A", "NEGRAW", "D1"), ("NEGAC_B", "NEGRAW", "D2"),
                                     (G, "NEGAC_A", "D3"), (G, "NEGAC_B", "D4")]):
        b.R(a, c, "1N4007", pitch=10.16, group="neg", ref=ref, note="diode: pad1 anode, pad2 cathode (axial placeholder)")
    b.C("NEGRAW", "VNEG150", "100u", pitch=7.5, polar=True, group="neg", ref="C5", note="note polarity: negative rail, see bring-up")
    b.R("VNEG150", G, "1.5Meg", group="neg", ref="Rneg")
    # 12 V control
    b.R("V12AC_A", "V12RAW", "1N4007", pitch=10.16, group="v12", ref="D5")
    b.R("V12AC_B", "V12RAW", "1N4007", pitch=10.16, group="v12", ref="D6")
    b.C("V12RAW", G, "1000u", pitch=7.5, dia=13, polar=True, group="v12", ref="C6")
    b._add("U1", "Q", "L7812 type", [("ADJ", 1, G), ("OUT", 2, "+12V"), ("IN", 3, "V12RAW")], ("to220",), "v12", "")
    b.C("+12V", G, "100u", pitch=5.08, polar=True, group="v12", ref="C7")
    # phono DC heater
    b.R("HEAT8_A", "H8RAW", "1N4007", pitch=10.16, group="heat", ref="D7")
    b.R("HEAT8_B", "H8RAW", "1N4007", pitch=10.16, group="heat", ref="D8")
    b.C("H8RAW", G, "4700u", pitch=7.5, dia=16, polar=True, group="heat", ref="C8")
    b._add("U2", "Q", "LM338 type low-dropout, heatsink", [("ADJ", 1, "HADJ"), ("OUT", 2, "HEATDC_P"), ("IN", 3, "H8RAW")], ("to220",), "heat", "")
    b.R("HEATDC_P", "HADJ", "240", group="heat", ref="Rh1")
    b.R("HADJ", G, "1.0k", group="heat", ref="Rh2", note="trim for 6.3 V")
    b.R("HEATDC_N", G, "0", group="heat", ref="Rh3", note="heater return; heater elevation +30 V per DESIGN_BOOK to be applied by 30 V divider on bring-up")
    return b


HV_PSU = {"HVRAW": (1.5, 0.6), "HVX": (0.8, 0.6), "HV250": (0.8, 0.5), "HV180": (0.8, 0.5), "ZG1": (0.8, 0.4),
          "ZG1b": (0.8, 0.4), "ZG1c": (0.8, 0.4), "ZG2": (0.8, 0.4), "HVAC_A": (1.5, 0.6), "HVAC_B": (1.5, 0.6),
          "HVAC_CT": (1.5, 0.6), "HV250_PH": (0.8, 0.5), "REF1": (0.4, 0.3), "REF2": (0.4, 0.3),
          "NEGRAW": (0.8, 0.5), "VNEG150": (0.8, 0.5), "NEGAC_A": (0.8, 0.5), "NEGAC_B": (0.8, 0.5),
          "GND": (0.25, 0.8)}
HV_PHONO = {"HV250": (0.8, 0.5), "HV180": (0.6, 0.4), "REF1": (0.4, 0.3), "GND": (0.25, 0.6)}

BOARDS = {"line_channel": (line_channel, HV, 280), "phono_channel": (phono_channel, HV_PHONO, 220),
          "ladder": (ladder, {"GND": (0.25, 0.6)}, 240), "psu": (psu, HV_PSU, 300)}
