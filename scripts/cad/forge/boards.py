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


BOARDS = {"line_channel": (line_channel, HV, 280)}
