"""Board data. Values and topology mirror simulation/line_out/*_v1_0.cir (single source: those netlists)."""
from .lib import Board

HV = {"HV250": (0.8, 0.5), "HV180": (0.6, 0.4), "REF1": (0.4, 0.3), "REF2": (0.4, 0.3),
      "VNEG150": (0.6, 0.4), "GND": (0.25, 0.6), "HLB_1": (0.25, 1.0), "HLB_2": (0.25, 1.0), "HOA_1": (0.25, 1.2), "HOA_2": (0.25, 1.2)}


def line_channel():
    b = Board("line_channel", "Line stage + RCA + XLR, one channel (D-026, D-025, XLR)")
    G = "GND"
    # connectors
    b.conn("J1", ["LIN", G], "conn", note="ladder output")
    b.conn("J2", ["OUT_RCA", G], "conn", note="RCA out")
    b.conn("J3", ["XA", "XB", G], "conn", note="XLR out hot/cold/shield")
    b.conn("J4", ["HV250", "HV180", "REF1", "REF2", "VNEG150", G], "conn", note="supply in", pitch=5.08)
    b.conn("J6", ["HLB_1", "HLB_2", "HOA_1", "HOA_2"], "conn", note="6.3 V AC heaters: line/tone group B, output group A")
    b.conn("J7", ["+12V", "COIL_DIR"], "conn", note="DIRECT relay coil")
    b.conn("J5", ["TB", "BW", "BB", "TT", "TO", "TL"], "conn", note="front-panel pots: bass ends TB/BB wiper BW, treble ends TT/TL wiper TO")
    # volume buffer E88CC section 1
    b.C("LIN", "VG", "2.2u", pitch=7.5, group="input", ref="Cvol", note="blocks ladder from +80 V grid bias")
    b.R("VG", "REF1", "50k", group="input", ref="Rterm")
    b.tube("V1", "JJ E88CC", {"A1": "HV180", "G1": "VG", "K1": "KB", "H1": "HLB_1", "HCT": "HLB_2"}, "buffer")
    b.R("KB", G, "6.8k", group="buffer", ref="Rkb")
    b.C("KB", "TI", "22u", pitch=7.5, polar=True, group="buffer", ref="Cb")
    # tone network (flat reference values)
    b.R("TIN", "TB", "10k", group="tone", ref="Rt1")
    b.C("TB", "BW", "51n", pitch=7.5, group="tone", ref="Ct1")
    b.C("BB", "BW", "51n", pitch=7.5, group="tone", ref="Ct2")
    b.R("BB", G, "10k", group="tone", ref="Rt3")
    b.R("BW", "TO", "680", group="tone", ref="Rt4")
    b.R("TO", G, "1.5Meg", group="tone", ref="Rt5")
    b.C("TIN", "TT", "2n", pitch=7.5, group="tone", ref="Ct3")
    b.C("TL", G, "2n", pitch=7.5, group="tone", ref="Ct4")
    b.relay("KD", "+12V", "COIL_DIR", "TX", "DP", "TO", "TI", None, "TIN", group="tone",
            note="DIRECT: pole1 selects tone out (NC) or pad (NO); pole2 disconnects network input")
    b.R("TI", "DP", "10k", group="tone", ref="Rd1", note="DIRECT pad series")
    b.R("DP", G, "9.09k", group="tone", ref="Rd2", note="DIRECT pad shunt")
    # D-026: V2 = ECC83S sections U1(1) U2(2); V3 = ECC83S section U3 (1)
    b.C("TX", "G1", "0.47u", pitch=10, group="d026", ref="Cin")
    b.R("G1", G, "1Meg", group="d026", ref="Rg1")
    b.R("HV250", "P1", "68k", group="d026", ref="Rp1")
    b.R("K1", G, "2.26k", group="d026", ref="Rk1")
    b.C("P1", "G2", "0.47u", pitch=10, group="d026", ref="Cc1")
    b.R("G2", G, "1Meg", group="d026", ref="Rg2")
    b.R("HV250", "P2", "68k", group="d026", ref="Rp2")
    b.R("K2", G, "2.26k", group="d026", ref="Rk2")
    b.C("P2", "G2", "5p", pitch=5.08, group="d026", ref="Ccomp")
    b.tube("V2", "JJ ECC83S", {"A1": "P1", "G1": "G1", "K1": "K1", "A2": "P2", "G2": "G2", "K2": "K2",
                               "H1": "HLB_1", "HCT": "HLB_2"}, "d026")
    b.C("P2", "G3", "0.47u", pitch=10, group="d026", ref="Cc2")
    b.R("G3", "REF1", "1Meg", group="d026", ref="Rg3")
    b.R("K3", G, "40.2k", group="d026", ref="Rk3")
    b.tube("V3", "JJ ECC83S", {"A1": "HV250", "G1": "G3", "K1": "K3", "H1": "HLB_1", "HCT": "HLB_2"}, "d026")
    b.C("K3", "O26", "220u", pitch=7.5, polar=True, group="d026", ref="Cout3")
    b.R("O26", G, "1Meg", group="d026", ref="Rleak")
    b.R("O26", "FB", "30k", group="d026", ref="Rfb")
    b.C("FB", "K1", "22u", pitch=7.5, polar=True, group="d026", ref="Cfb")
    # D-025 RCA follower: ECC99 both sections parallel
    b.C("O26", "G4", "1u", pitch=10, group="rca", ref="Cc3")
    b.R("G4", "REF2", "1.95Meg", group="rca", ref="Rg4")
    b.tube("V4", "JJ ECC99", {"A1": "HV250", "G1": "G4", "K1": "KA", "A2": "HV250", "G2": "G4", "K2": "KB2",
                              "H1": "HOA_1", "HCT": "HOA_2"}, "rca")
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
                              "H1": "HOA_1", "HCT": "HOA_2"}, "xlr")
    b.tube("V6", "JJ E88CC", {"A1": "KT", "G1": "GC", "K1": "KC2", "H1": "HOA_1", "HCT": "HOA_2"}, "xlr")
    b.R("KC2", "VNEG150", "6.07k", group="xlr", ref="Rkcc")
    b.R("GC", G, "1Meg", group="xlr", ref="RgcBias", note="CCS grid bias network: set -50 V tap from VNEG150 divider")
    b.R("GC", "VNEG150", "2.0Meg", group="xlr", ref="RgcDiv")
    b.tube("V7", "JJ E88CC", {"A1": "HV180", "G1": "PA", "K1": "KA2", "A2": "HV180", "G2": "PB", "K2": "KB3",
                              "H1": "HOA_1", "HCT": "HOA_2"}, "xlr")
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


def _bridge(b, ac_a, ac_b, pos, neg, group, prefix):
    """Four-diode bridge. Diode = 2-pad axial: pad1 anode, pad2 cathode."""
    b.R(ac_a, pos, "1N4007", group=group, ref=prefix + "1", note="diode")
    b.R(ac_b, pos, "1N4007", group=group, ref=prefix + "2", note="diode")
    b.R(neg, ac_a, "1N4007", group=group, ref=prefix + "3", note="diode")
    b.R(neg, ac_b, "1N4007", group=group, ref=prefix + "4", note="diode")


def psu():
    b = Board("psu", "Power supply: GZ34S raw B+, 250 V/180 V MOSFET regulators, -150 V, 12 V, phono DC heater, +30 V heater elevation")
    G = "GND"
    b.conn("J1", ["HVAC_A", "HVAC_CT", "HVAC_B"], "mains_side", note="300-0-300 V AC", pitch=7.62)
    b.conn("J2", ["RECT_H1", "RECT_H2"], "mains_side", note="GZ34S heater 5 V")
    b.conn("J3", ["NEGAC_A", "NEGAC_B"], "mains_side", note="130 V AC, 0.1 A")
    b.conn("J4", ["V12AC_A", "V12AC_B"], "mains_side", note="12 V AC, 1 A")
    b.conn("J5", ["HEAT8_A", "HEAT8_B"], "mains_side", note="8 V AC for phono DC heater")
    b.conn("J6", ["HV250", "HV180", "REF1", "REF2", "VNEG150", "+12V", G], "out", note="DC rails to boards")
    b.conn("J7", ["HEATDC_P", "HEATDC_N", "ELEV"], "out", note="phono DC heater (floating, return elevated +30 V); ELEV reference for 6E5 board")
    b.conn("J8", ["HEATA_1", "HEATA_CT", "HEATA_2", "HEATB_1", "HEATB_CT", "HEATB_2"], "mains_side",
           note="6.3 V AC windings A (output) and B (line/tone/6E5) from transformer; CT elevated here")
    b.conn("J9", ["HEATA_1", "HEATA_2", "HEATB_1", "HEATB_2"], "out", note="heaters to boards (pass-through)")
    b.octal_tube("V1", "JJ GZ34S", {"P2": "RECT_H1", "P8": "RECT_H2", "P4": "HVAC_A", "P6": "HVAC_B"}, "rect",
                 note="PLACEHOLDER octal pin map; cathode = filament")
    b.R("RECT_H2", "HVRAW", "0", group="rect", ref="Rjump", note="cathode/filament tie: 0 ohm link")
    b.R("HVAC_CT", G, "0", group="rect", ref="Rct", note="centre tap to GND (0 ohm link)")
    b.C("HVRAW", G, "47u", pitch=10, dia=18, polar=True, group="filter", ref="C1", note="450 V, <=60 uF limit")
    b.R("HVRAW", "HVX", "150", pitch=20.32, group="filter", ref="R1", note="25 W")
    b.C("HVX", G, "470u", pitch=10, dia=25, polar=True, group="filter", ref="C2", note="450 V")
    b.R("HVRAW", G, "68k", pitch=20.32, group="filter", ref="Rbl1", note="3 W bleeder")
    b.R("HVX", G, "68k", pitch=20.32, group="filter", ref="Rbl2", note="3 W bleeder")
    b.R("HVX", "ZG1", "47k", pitch=15.24, group="reg250", ref="Rz1")
    b.C("ZG1", G, "1u", pitch=7.5, group="reg250", ref="Cz1")
    b.R("ZG1", "ZG1c", "56k", group="reg250", ref="Rzz", note="reference string ~256 V (200 V + 56 V zeners); trim at bring-up")
    b.R("ZG1c", G, "1k", group="reg250", ref="Rzs")
    b.mosfet("Q1", "IRF830 type, 500 V, heatsink", "ZG1", "HVX", "HV250", "reg250")
    b.R("HV250", G, "820k", group="reg250", ref="Rl1", note="min load")
    b.C("HV250", G, "47u", pitch=7.5, polar=True, group="reg250", ref="C3")
    b.R("HV250", "ZG2", "47k", pitch=15.24, group="reg180", ref="Rz2")
    b.R("ZG2", G, "1k", group="reg180", ref="Rzs2", note="reference string ~185 V; trim at bring-up")
    b.C("ZG2", G, "1u", pitch=7.5, group="reg180", ref="Cz2")
    b.mosfet("Q2", "IRF830 type, heatsink", "ZG2", "HV250", "HV180", "reg180")
    b.R("HV180", G, "820k", group="reg180", ref="Rl2")
    b.C("HV180", G, "47u", pitch=7.5, polar=True, group="reg180", ref="C4")
    b.R("HV250", "HV250_PH", "1k", group="islands", ref="Ri1")
    b.C("HV250_PH", G, "470u", pitch=7.5, dia=16, polar=True, group="islands", ref="Ci1")
    b.R("HV250", "REF1", "100k", group="refs", ref="Rr1a")
    b.R("REF1", G, "47k", group="refs", ref="Rr1b", note="~80 V")
    b.C("REF1", G, "10u", pitch=5.08, polar=True, group="refs", ref="Cr1")
    b.R("HV250", "REF2", "100k", group="refs", ref="Rr2a")
    b.R("REF2", G, "63k", group="refs", ref="Rr2b", note="~96.4 V: trim")
    b.C("REF2", G, "10u", pitch=5.08, polar=True, group="refs", ref="Cr2")
    # heater elevation +30 V
    b.R("HV250", "ELEV", "220k", group="elev", ref="Re1")
    b.R("ELEV", G, "30k", group="elev", ref="Re2", note="+30 V divider")
    b.C("ELEV", G, "47u", pitch=5.08, polar=True, group="elev", ref="Ce1", note="63 V")
    b.R("HEATA_CT", "ELEV", "0", group="elev", ref="Rea", note="CT of winding A")
    b.R("HEATB_CT", "ELEV", "0", group="elev", ref="Reb", note="CT of winding B")
    # -150 V: bridge from 130 V AC, series resistor + 150 V shunt zener stack
    _bridge(b, "NEGAC_A", "NEGAC_B", G, "NEGRAW", "neg", "Dn")
    b.C(G, "NEGRAW", "100u", pitch=7.5, polar=True, group="neg", ref="C5", note="250 V; + at GND (negative rail)")
    b.R("NEGRAW", "VNEG150", "560", pitch=15.24, group="neg", ref="Rneg1", note="2 W series")
    b.R("VNEG150", G, "150V zener 5W", group="neg", ref="ZDneg", note="zener: pad1 anode (VNEG150), pad2 cathode (GND)")
    b.C(G, "VNEG150", "10u", pitch=5.08, polar=True, group="neg", ref="C5b", note="250 V; + at GND")
    # 12 V control supply
    _bridge(b, "V12AC_A", "V12AC_B", "V12RAW", G, "v12", "Dc")
    b.C("V12RAW", G, "1000u", pitch=7.5, dia=13, polar=True, group="v12", ref="C6")
    b._add("U1", "Q", "L7812 type", [("GND", 1, G), ("OUT", 2, "+12V"), ("IN", 3, "V12RAW")], ("to220",), "v12", "")
    b.C("+12V", G, "100u", pitch=5.08, polar=True, group="v12", ref="C7")
    # phono DC heater
    _bridge(b, "HEAT8_A", "HEAT8_B", "H8RAW", "H8N", "heat", "Dh")
    b.C("H8RAW", "H8N", "4700u", pitch=7.5, dia=16, polar=True, group="heat", ref="C8")
    b._add("U2", "Q", "LM338 type low-dropout, heatsink", [("ADJ", 1, "HADJ"), ("OUT", 2, "HEATDC_P"), ("IN", 3, "H8RAW")], ("to220",), "heat", "")
    b.R("HEATDC_P", "HADJ", "240", group="heat", ref="Rh1")
    b.R("HADJ", "H8N", "1.0k", group="heat", ref="Rh2", note="trim for 6.3 V")
    b.R("H8N", "ELEV", "0", group="heat", ref="Rh3", note="DC heater return elevated +30 V")
    b.R("H8N", "HEATDC_N", "0", group="heat", ref="Rh4", note="return link")
    return b


def selector():
    b = Board("selector", "Input selector: 5 DPDT relays, unselected inputs grounded, 100k / 2.2u coupling, Bluetooth in")
    G = "GND"
    srcs = [("LINE1", "LINE1_L", "LINE1_R"), ("LINE2", "LINE2_L", "LINE2_R"), ("PHONO", "PH_L", "PH_R"),
            ("BT", "BTX_L", "BTX_R"), ("SPARE", "SP_L", "SP_R")]
    b.conn("J1", ["LINE1_L", "LINE1_R", G], "inputs", note="LINE 1 RCA")
    b.conn("J2", ["LINE2_L", "LINE2_R", G], "inputs", note="LINE 2 RCA")
    b.conn("J3", ["PH_L", "PH_R", G], "inputs", note="from phono boards")
    b.conn("J4", ["BT_L", "BT_R", G], "inputs", note="Bluetooth module analogue out")
    b.conn("J5", ["SP_L", "SP_R", G], "inputs", note="spare input (relay 5)")
    b.conn("J6", ["L_IN", "R_IN", G], "out", note="to ladder")
    b.conn("J7", ["+12V", "COIL_SEL0", "COIL_SEL1", "COIL_SEL2", "COIL_SEL3", "COIL_SEL4", G], "ctrl", note="relay coils")
    for ch in ("L", "R"):
        b.R(f"BT_{ch}", f"BTX_{ch}", "1k", group="bt", ref=f"Rbt{ch}1")
        b.R(f"BTX_{ch}", G, "100k", group="bt", ref=f"Rbt{ch}2")
        b.R(f"{ch}_SEL", G, "100k", group="out", ref=f"Rin{ch}")
        b.C(f"{ch}_SEL", f"{ch}_IN", "2.2u", pitch=7.5, group="out", ref=f"Cin{ch}", note="film")
    for i, (nm, l, r) in enumerate(srcs):
        b.relay(f"K{i+1}", "+12V", f"COIL_SEL{i}", l, "L_SEL", G, r, "R_SEL", G, group="relays", note=nm)
    return b


def output_mute():
    b = Board("output_mute", "Output relays, mute and DC-fault monitor (6 buses)")
    G = "GND"
    buses = ["RCA_L", "RCA_R", "XA_L", "XB_L", "XA_R", "XB_R"]
    b.conn("J1", buses + [G], "conn", note="internal buses from line boards")
    b.conn("J2", ["RCA_L_OUT", "RCA_R_OUT", G], "conn", note="RCA out")
    b.conn("J3", ["XL_H", "XL_C", G], "conn", note="XLR left")
    b.conn("J4", ["XR_H", "XR_C", G], "conn", note="XLR right")
    b.conn("J5", ["+12V", "COIL_RCA", "COIL_XL", "COIL_XR", "COIL_MUTE", "TRIP_N", G], "conn", note="control")
    b.relay("K1", "+12V", "COIL_RCA", "RCA_L", "RCA_L_OUT", G, "RCA_R", "RCA_R_OUT", G, group="relays", note="RCA select; NC shorts to ground (mute)")
    b.relay("K2", "+12V", "COIL_XL", "XA_L", "XL_H", G, "XB_L", "XL_C", G, group="relays", note="XLR L select; NC to ground")
    b.relay("K3", "+12V", "COIL_XR", "XA_R", "XR_H", G, "XB_R", "XR_C", G, group="relays", note="XLR R select; NC to ground")
    b.relay("K4", "+12V", "COIL_MUTE", "RCA_L", None, G, "RCA_R", None, G, group="relays", note="redundant bus mute: NC shorts RCA buses")
    # reference chain: +12V - Ra - HIREF - Rm - MIDN - Rm - LOREF - Ra - GND ; MID buffered
    b.R("+12V", "HIREF", "59k", group="refs", ref="Rref1")
    b.R("HIREF", "MIDN", "1k", group="refs", ref="Rref2")
    b.R("MIDN", "LOREF", "1k", group="refs", ref="Rref3")
    b.R("LOREF", G, "59k", group="refs", ref="Rref4")
    b.C("MIDN", G, "10u", pitch=5.08, polar=True, group="refs", ref="Cref")
    b.ic("UM", "dual op-amp (MID buffer)", [("OUTA", "MID"), ("INA-", "MID"), ("INA+", "MIDN"), ("V-", G), ("INB+", "MIDN"),
                                            ("INB-", "MIDB"), ("OUTB", "MIDB"), ("V+", "+12V")], group="refs")
    b.R("+12V", "TRIP_N", "10k", group="refs", ref="Rtrip")
    b.C("+12V", G, "100n", pitch=5.08, group="refs", ref="Cdec0")
    for i, bus in enumerate(buses):
        n = i + 1
        M, P1, B1, P2, B2 = f"M{n}", f"P1_{n}", f"B1_{n}", f"P2_{n}", f"B2_{n}"
        b.R(bus, M, "900k", group=f"mon{n}", ref=f"Rd{n}a")
        b.R(M, "MID", "100k", group=f"mon{n}", ref=f"Rd{n}b")
        b.R(M, P1, "160k", group=f"mon{n}", ref=f"Rf{n}a")
        b.C(P1, "MID", "1u", pitch=5.08, group=f"mon{n}", ref=f"Cf{n}a")
        b.R(B1, P2, "160k", group=f"mon{n}", ref=f"Rf{n}b")
        b.C(P2, "MID", "1u", pitch=5.08, group=f"mon{n}", ref=f"Cf{n}b")
        b.ic(f"UA{n}", "dual op-amp (two buffered poles)", [("OUTA", B1), ("INA-", B1), ("INA+", P1), ("V-", G), ("INB+", P2),
                                                           ("INB-", B2), ("OUTB", B2), ("V+", "+12V")], group=f"mon{n}")
        b.ic(f"UC{n}", "LM393 window comparator", [("OUTA", "TRIP_N"), ("INA-", B2), ("INA+", "HIREF"), ("V-", G), ("INB+", B2),
                                                  ("INB-", "LOREF"), ("OUTB", "TRIP_N"), ("V+", "+12V")], group=f"mon{n}")
    return b


def control():
    b = Board("control", "Control: RP2040-class module, 2x MCP23017, 2x ULN2803, encoder, IR, switches, 5 V supply")
    G = "GND"
    b.conn("J1", ["+12V", G], "power", note="12 V from PSU")
    b.conn("J2", ["COIL_SEL0", "COIL_SEL1", "COIL_SEL2", "COIL_SEL3", "COIL_SEL4", "+12V", G], "coils", note="to selector")
    b.conn("J3", ["COIL_DIR_L", "COIL_DIR_R", "+12V", G], "coils", note="to line boards DIRECT relays")
    b.conn("J4", ["COIL_RCA", "COIL_XL", "COIL_XR", "COIL_MUTE", "TRIP_N", "+12V", G], "coils", note="to output board")
    b.hdr("J5", [f"CTL{i}" for i in range(7)] + ["+12V", G], "coils", note="to ladder board logic inputs and coil supply")
    b.hdr("J6", ["ENC_A", "ENC_B", "ENC_SW", "+3V3", G], "ui", note="rotary encoder")
    b.hdr("J7", ["IR_OUT", G, "+3V3"], "ui", note="IR receiver")
    b.hdr("J8", ["SW_DIRECT", G], "ui", note="DIRECT switch")
    b.hdr("J9", ["+5V", G], "ui", note="Bluetooth module power")
    b._add("U1", "Q", "L7805 type", [("GND", 1, G), ("OUT", 2, "+5V"), ("IN", 3, "+12V")], ("to220",), "power", "")
    b.C("+12V", G, "100u", pitch=5.08, polar=True, group="power", ref="C1")
    b.C("+5V", G, "100u", pitch=5.08, polar=True, group="power", ref="C2")
    # MCU module header (Pico-style, 40 pin, rows) with named signal nets, unused pins unconnected
    mcu = [("VSYS", "+5V"), ("3V3", "+3V3"), ("GND", G), ("SDA", "SDA"), ("SCL", "SCL"), ("ENC_A", "ENC_A"), ("ENC_B", "ENC_B"),
           ("ENC_SW", "ENC_SW"), ("IR", "IR_OUT"), ("DIRECT_SW", "SW_DIRECT"), ("TRIP", "TRIP_N"), ("MCP_RST", "MCP_RST")]
    b._add("A1", "IC", "RP2040 module (placeholder header)", [(n, i + 1, net) for i, (n, net) in enumerate(mcu)],
           ("header", len(mcu), 2.54, 2), "mcu", "module mounts on header; pin map to confirm for chosen module")
    b.R("SDA", "+3V3", "4.7k", group="mcu", ref="Rsda")
    b.R("SCL", "+3V3", "4.7k", group="mcu", ref="Rscl")
    b.R("MCP_RST", "+3V3", "10k", group="mcu", ref="Rrst")
    b.R("TRIP_N", "+3V3", "10k", group="mcu", ref="Rtp", note="TRIP_N is open-collector, pulled up to 12 V at output board: need level clamp")
    for u, (a0, a1, a2) in {"U2": (0, 0, 0), "U3": (1, 0, 0)}.items():
        if u == "U2":
            pa = [f"CTL{k}" if k < 7 else None for k in range(8)]
            pb = [f"U4IN{k}" for k in range(8)]
        else:
            pa = [f"U5IN{k}" for k in range(8)]
            pb = [None] * 8
        pins = [(f"GPB{k}", pb[k]) for k in range(8)] + [("VDD", "+3V3"), ("VSS", G), ("NC1", None),
                ("SCL", "SCL"), ("SDA", "SDA"), ("NC2", None), ("A0", "+3V3" if a0 else G), ("A1", "+3V3" if a1 else G),
                ("A2", "+3V3" if a2 else G), ("RESET", "MCP_RST"), ("INTB", None), ("INTA", None)] + [(f"GPA{k}", pa[k]) for k in range(8)]
        b.ic(u, "MCP23017", pins, group="io")
    u4o = ["COIL_SEL0", "COIL_SEL1", "COIL_SEL2", "COIL_SEL3", "COIL_SEL4", "COIL_DIR_L", "COIL_DIR_R", None]
    u5o = ["COIL_RCA", "COIL_XL", "COIL_XR", "COIL_MUTE", None, None, None, None]
    for u, ins, outs in (("U4", "U4IN", u4o), ("U5", "U5IN", u5o)):
        pins = [(f"IN{k+1}", f"{ins}{k}") for k in range(8)] + [("GND", G), ("COM", "+12V")]
        pins += [(f"O{8-k}", outs[7 - k]) for k in range(8)]
        b.ic(u, "ULN2803A", pins, group="drivers")
    for u in ("U4", "U5"):
        pass
    return b


def mc_input():
    b = Board("mc_input", "MC step-up: 2x Lundahl LL1941 1:16 (series/series) with selectable secondary load 40/100/500 ohm")
    G = "GND"
    for ch in ("L", "R"):
        b.conn(f"J{ch}1", [f"MC_{ch}", f"MCG_{ch}"], "conn", note="cartridge in")
        b.conn(f"J{ch}2", [f"MM_{ch}", G], "conn", note="to phono input")
        b._add(f"T{ch}", "XFMR", "LL1941 1:16 (placeholder footprint)",
               [("P1", 1, f"MC_{ch}"), ("P2", 2, f"MCG_{ch}"), ("S1", 3, f"MM_{ch}"), ("S2", 4, f"SG_{ch}")],
               ("header", 4, 5.08, 2), f"xfmr_{ch}", "verify winding pins and strapping from datasheet (series primary/series secondary)")
        b.R(f"SG_{ch}", G, "0", group=f"xfmr_{ch}", ref=f"Rsg{ch}", note="secondary cold end to ground: star point at phono input")
        for k, v in enumerate(["40.2", "100", "499"]):
            b.R(f"MM_{ch}", f"LD{ch}{k}", v, group=f"load_{ch}", ref=f"Rld{ch}{k}")
            b.hdr(f"JP{ch}{k}", [f"LD{ch}{k}", f"SG_{ch}"], f"load_{ch}", note="fit jumper to select this load")
    return b


def indicators():
    b = Board("indicators", "6E5 level indicators x2 with detectors, 0D3 reference, 150 V target rail")
    G = "GND"
    b.conn("J1", ["IND_L", "IND_R", G], "conn", note="pickup after mute relays")
    b.conn("J2", ["HV250", "+12V", G], "conn", note="supply")
    b.conn("J3", ["HEB_1", "HEB_2", "ELEV"], "conn", note="6.3 V AC heater B (+30 V CT elevation)")
    b.R("HV250", "T150", "2.61k", pitch=15.24, group="ref", ref="Rs1", note="10 W")
    b.R("T150", "T150b", "2.61k", pitch=15.24, group="ref", ref="Rs2", note="10 W")
    b.octal_tube("V0", "JJ 0D3 / VR150", {"P1": "T150b", "P2": G}, "ref", note="PLACEHOLDER pin map (anode/cathode) to verify")
    b.C("T150b", G, "0.1u", pitch=7.5, group="ref", ref="Cr")
    b.R("+12V", "MIDN", "10k", group="ref", ref="Rm1")
    b.R("MIDN", G, "10k", group="ref", ref="Rm2")
    b.C("MIDN", G, "10u", pitch=5.08, polar=True, group="ref", ref="Cm")
    for ch in ("L", "R"):
        g = f"ind{ch}"
        b.R(f"IND_{ch}", f"IN_{ch}", "1Meg", group=g, ref=f"Rb{ch}0")
        b.C(f"IN_{ch}", f"INB_{ch}", "1u", pitch=5.08, group=g, ref=f"Ci{ch}")
        b.R(f"INB_{ch}", "MIDN", "1Meg", group=g, ref=f"Rb{ch}1")
        # precision peak detector (single supply, referenced to MID); op-amp A = ideal diode, op-amp B = buffer to cathode
        b.R(f"HO_{ch}", f"HD_{ch}", "1N4148", group=g, ref=f"Dh{ch}", note="diode: pad1 anode (op-amp A out), pad2 cathode")
        b.ic(f"U{ch}", "dual op-amp (ideal diode + buffer)", [("OUTA", f"HO_{ch}"), ("INA-", f"HD_{ch}"), ("INA+", f"INB_{ch}"), ("V-", G),
                                                       ("INB+", f"ATT_{ch}"), ("INB-", f"KD_{ch}"), ("OUTB", f"KD_{ch}"), ("V+", "+12V")], group=g)
        b.R(f"HD_{ch}", f"ATT_{ch}", "1k", group=g, ref=f"Ra{ch}", note="attack")
        b.C(f"ATT_{ch}", "MIDN", "10u", pitch=5.08, polar=True, group=g, ref=f"Cd{ch}", note="detector storage")
        b.R(f"ATT_{ch}", "MIDN", "30k", group=g, ref=f"Rr{ch}", note="release")
        b.R(f"KD_{ch}", f"K6_{ch}", "TRIM 10k", group=g, ref=f"Rt{ch}", note="calibration trim (set at commissioning)")
        b.octal_tube(f"V{ch}", "6E5 magic eye", {"P2": "HEB_1", "P7": "HEB_2", "P3": f"PL_{ch}", "P4": f"T150b", "P5": f"K6_{ch}", "P6": f"GR_{ch}"},
                     g, note="PLACEHOLDER pin map: verify 6E5 base (heaters, plate, target, cathode, grid)")
        b.R(f"GR_{ch}", G, "1Meg", group=g, ref=f"Rg{ch}")
        b.R("T150b", f"PL_{ch}", "1Meg", group=g, ref=f"Rp{ch}", note="plate resistor")
    return b


HV_PSU = {"HVRAW": (1.5, 0.6), "HVX": (0.8, 0.6), "HV250": (0.8, 0.5), "HV180": (0.8, 0.5), "ZG1": (0.8, 0.4),
          "ZG1b": (0.8, 0.4), "ZG1c": (0.8, 0.4), "ZG2": (0.8, 0.4), "HVAC_A": (1.5, 0.6), "HVAC_B": (1.5, 0.6),
          "HVAC_CT": (1.5, 0.6), "HV250_PH": (0.8, 0.5), "REF1": (0.4, 0.3), "REF2": (0.4, 0.3),
          "NEGRAW": (0.8, 0.5), "VNEG150": (0.8, 0.5), "NEGAC_A": (0.8, 0.5), "NEGAC_B": (0.8, 0.5),
          "GND": (0.25, 0.8), "HEATA_1": (0.25, 1.5), "HEATA_2": (0.25, 1.5), "HEATB_1": (0.25, 1.5), "HEATB_2": (0.25, 1.5),
          "HEATDC_P": (0.25, 1.2), "HEATDC_N": (0.25, 1.2), "H8RAW": (0.25, 1.2), "H8N": (0.25, 1.2)}
HV_PHONO = {"HV250": (0.8, 0.5), "HV180": (0.6, 0.4), "REF1": (0.4, 0.3), "GND": (0.25, 0.6), "HEATDC_P": (0.25, 1.0), "HEATDC_N": (0.25, 1.0)}
HV_IND = {"HV250": (0.8, 0.5), "T150": (0.8, 0.4), "T150b": (0.8, 0.4), "GND": (0.25, 0.6)}
HV_OUT = {"GND": (0.25, 0.6)}

BOARDS = {"line_channel": (line_channel, HV, 280), "phono_channel": (phono_channel, HV_PHONO, 220),
          "ladder": (ladder, {"GND": (0.25, 0.6)}, 240), "psu": (psu, HV_PSU, 300),
          "selector": (selector, {"GND": (0.25, 0.6)}, 200), "output_mute": (output_mute, HV_OUT, 260),
          "control": (control, {"GND": (0.25, 0.4)}, 300, 6.0), "mc_input": (mc_input, {"GND": (0.25, 0.6)}, 160),
          "indicators": (indicators, HV_IND, 240)}
