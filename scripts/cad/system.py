"""System-level harness definition: board instances, connector-to-system-net mapping."""
G = "GND"
# (instance, board, connector ref, [system nets in connector pin order])
HARNESS = [
    # --- power
    ("PSU", "psu", "J6", ["HV250", "HV180", "REF1", "REF2", "VNEG150", "+12V", G]),
    ("PSU", "psu", "J7", ["HEATDC_P", "HEATDC_N", "ELEV"]),
    ("PSU", "psu", "J9", ["HEATA_1", "HEATA_2", "HEATB_1", "HEATB_2"]),
    # --- MC step-up (optional front end)
    ("MC", "mc_input", "JL1", ["MC_L", "MCG_L"]), ("MC", "mc_input", "JR1", ["MC_R", "MCG_R"]),
    ("MC", "mc_input", "JL2", ["PHIN_L", G]), ("MC", "mc_input", "JR2", ["PHIN_R", G]),
    # --- phono
    ("PHONO_L", "phono_channel", "J1", ["PHIN_L", G]), ("PHONO_L", "phono_channel", "J2", ["PHO_L", G]),
    ("PHONO_L", "phono_channel", "J3", ["HV250", "HV180", "REF1", G, "HEATDC_P", "HEATDC_N"]),
    ("PHONO_R", "phono_channel", "J1", ["PHIN_R", G]), ("PHONO_R", "phono_channel", "J2", ["PHO_R", G]),
    ("PHONO_R", "phono_channel", "J3", ["HV250", "HV180", "REF1", G, "HEATDC_P", "HEATDC_N"]),
    # --- selector, ladder
    ("SEL", "selector", "J1", ["LINE1_L", "LINE1_R", G]), ("SEL", "selector", "J2", ["LINE2_L", "LINE2_R", G]),
    ("SEL", "selector", "J3", ["PHO_L", "PHO_R", G]), ("SEL", "selector", "J4", ["BT_L", "BT_R", G]),
    ("SEL", "selector", "J5", ["SP_L", "SP_R", G]), ("SEL", "selector", "J6", ["LAD_IN_L", "LAD_IN_R", G]),
    ("SEL", "selector", "J7", ["+12V", "COIL_SEL0", "COIL_SEL1", "COIL_SEL2", "COIL_SEL3", "COIL_SEL4", G]),
    ("LAD", "ladder", "J1", ["CTL0", "CTL1", "CTL2", "CTL3", "CTL4", "CTL5", "CTL6", "+12V", G]),
    ("LAD", "ladder", "J2", ["LAD_IN_L", "LAD_IN_R", G]), ("LAD", "ladder", "J3", ["LAD_OUT_L", "LAD_OUT_R", G]),
    # --- line channels
    ("LINE_L", "line_channel", "J1", ["LAD_OUT_L", G]), ("LINE_L", "line_channel", "J2", ["RCA_L", G]),
    ("LINE_L", "line_channel", "J3", ["XA_L", "XB_L", G]),
    ("LINE_L", "line_channel", "J4", ["HV250", "HV180", "REF1", "REF2", "VNEG150", G]),
    ("LINE_L", "line_channel", "J6", ["HEATB_1", "HEATB_2", "HEATA_1", "HEATA_2"]),
    ("LINE_L", "line_channel", "J7", ["+12V", "COIL_DIR_L"]),
    ("LINE_L", "line_channel", "J5", ["TB_L", "BW_L", "BB_L", "TT_L", "TO_L", "TL_L"]),
    ("LINE_R", "line_channel", "J1", ["LAD_OUT_R", G]), ("LINE_R", "line_channel", "J2", ["RCA_R", G]),
    ("LINE_R", "line_channel", "J3", ["XA_R", "XB_R", G]),
    ("LINE_R", "line_channel", "J4", ["HV250", "HV180", "REF1", "REF2", "VNEG150", G]),
    ("LINE_R", "line_channel", "J6", ["HEATB_1", "HEATB_2", "HEATA_1", "HEATA_2"]),
    ("LINE_R", "line_channel", "J7", ["+12V", "COIL_DIR_R"]),
    ("LINE_R", "line_channel", "J5", ["TB_R", "BW_R", "BB_R", "TT_R", "TO_R", "TL_R"]),
    # --- output / mute / monitor
    ("OUT", "output_mute", "J1", ["RCA_L", "RCA_R", "XA_L", "XB_L", "XA_R", "XB_R", G]),
    ("OUT", "output_mute", "J2", ["OUT_RCA_L", "OUT_RCA_R", G]), ("OUT", "output_mute", "J3", ["OUT_XL_H", "OUT_XL_C", G]),
    ("OUT", "output_mute", "J4", ["OUT_XR_H", "OUT_XR_C", G]),
    ("OUT", "output_mute", "J5", ["+12V", "COIL_RCA", "COIL_XL", "COIL_XR", "COIL_MUTE", "TRIP_N", G]),
    # --- control
    ("CTRL", "control", "J1", ["+12V", G]),
    ("CTRL", "control", "J2", ["COIL_SEL0", "COIL_SEL1", "COIL_SEL2", "COIL_SEL3", "COIL_SEL4", "+12V", G]),
    ("CTRL", "control", "J3", ["COIL_DIR_L", "COIL_DIR_R", "+12V", G]),
    ("CTRL", "control", "J4", ["COIL_RCA", "COIL_XL", "COIL_XR", "COIL_MUTE", "TRIP_N", "+12V", G]),
    ("CTRL", "control", "J5", ["CTL0", "CTL1", "CTL2", "CTL3", "CTL4", "CTL5", "CTL6", "+12V", G]),
    ("CTRL", "control", "J6", ["ENC_A", "ENC_B", "ENC_SW", "+3V3", G]), ("CTRL", "control", "J7", ["IR_OUT", G, "+3V3"]),
    ("CTRL", "control", "J8", ["SW_DIRECT", G]), ("CTRL", "control", "J9", ["+5V", G]),
    # --- indicators
    ("IND", "indicators", "J1", ["OUT_RCA_L", "OUT_RCA_R", G]), ("IND", "indicators", "J2", ["HV250", "+12V", G]),
    ("IND", "indicators", "J3", ["HEATB_1", "HEATB_2", "ELEV"]),
]
# front/rear panel and chassis parts (external to boards): (ref, description, [system nets])
PANEL = [
    ("P_LINE1", "Rear RCA LINE 1 (stereo)", ["LINE1_L", "LINE1_R", G]),
    ("P_LINE2", "Rear RCA LINE 2 (stereo)", ["LINE2_L", "LINE2_R", G]),
    ("P_MM", "Rear RCA MM phono in (use instead of MC)", ["PHIN_L", "PHIN_R", G]),
    ("P_MC", "Rear MC phono in (to MC step-up)", ["MC_L", "MCG_L", "MC_R", "MCG_R"]),
    ("P_SPARE", "Rear spare input", ["SP_L", "SP_R", G]),
    ("P_BT", "Bluetooth module audio out", ["BT_L", "BT_R", G]),
    ("P_BTPWR", "Bluetooth module power", ["+5V", G]),
    ("P_OUTRCA", "Rear RCA outputs", ["OUT_RCA_L", "OUT_RCA_R", G]),
    ("P_OUTXL", "Rear XLR left", ["OUT_XL_H", "OUT_XL_C", G]),
    ("P_OUTXR", "Rear XLR right", ["OUT_XR_H", "OUT_XR_C", G]),
    ("P_TONE_L", "Front pots L: bass 20k, treble 20k", ["TB_L", "BW_L", "BB_L", "TT_L", "TO_L", "TL_L"]),
    ("P_TONE_R", "Front pots R: bass 20k, treble 20k", ["TB_R", "BW_R", "BB_R", "TT_R", "TO_R", "TL_R"]),
    ("P_ENC", "Front rotary encoder", ["ENC_A", "ENC_B", "ENC_SW", "+3V3", G]),
    ("P_IR", "Front IR receiver", ["IR_OUT", G, "+3V3"]),
    ("P_DIRECT", "Front DIRECT switch", ["SW_DIRECT", G]),
    ("P_TXFMR", "Mains transformer secondaries -> PSU mains-side connectors (J1-J5, J8)", []),
]
# multiplicity of each board type in the build
QTY = {"psu": 1, "mc_input": 1, "phono_channel": 2, "selector": 1, "ladder": 1, "line_channel": 2,
       "output_mute": 1, "control": 1, "indicators": 1}
