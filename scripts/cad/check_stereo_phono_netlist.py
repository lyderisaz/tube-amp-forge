#!/usr/bin/env python3
"""Check the KiCad-exported XML netlist against the LL1941 pin schedule."""
import sys
import xml.etree.ElementTree as ET

root=ET.parse(sys.argv[1]).getroot()
nets={}
for net in root.findall(".//nets/net"):
    # KiCad prefixes root-sheet net names with "/"; the schedule uses bare names.
    name=(net.get("name") or "").lstrip("/")
    nets[name]={(n.get("ref"),n.get("pin")) for n in net.findall("node")}
print(f"Exported {len(nets)} nets")
def require(net, *nodes):
    actual=nets.get(net,set())
    missing=set(nodes)-actual
    if missing:
        raise SystemExit(f"FAIL {net}: missing {sorted(missing)}; got {sorted(actual)}")
def exact(net, *nodes):
    actual=nets.get(net,set())
    expected=set(nodes)
    if actual != expected:
        raise SystemExit(f"FAIL {net}: expected exactly {sorted(expected)}; got {sorted(actual)}")
for ref,ch in (("T1","L"),("T2","R")):
    exact(f"T1_PRI_CT_{ch}",(ref,"1"),(ref,"4"))
    exact(f"T1_SEC_HOT_{ch}",(ref,"6"),("K_SRC_"+ch,"2"))
    exact(f"T1_SEC_LINK_{ch}",(ref,"7"),(ref,"10"))
    exact(f"MC_HOT_{ch}",(f"J_MC_{ch}","1"),(ref,"5"))
    exact(f"MM_HOT_{ch}",(f"J_MM_{ch}","1"),(f"K_SRC_{ch}","3"))
    exact(f"INPUT_NODE_{ch}",("K_SRC_"+ch,"1"),("R49_"+ch,"1"),
          ("R12_"+ch,"1"),("R59_"+ch,"1"),("R147_"+ch,"1"),
          ("C_SH_"+ch,"1"),("C_IN_"+ch,"1"))
    require(f"PHONO_RIAA_IN_{ch}",("C_IN_"+ch,"2"),("R_GRID_"+ch,"1"),("J_RIAA_"+ch,"1"))
    exact(f"R49_SW_{ch}",("R49_"+ch,"2"),("K49_"+ch,"1"))
    require("IGND_IN",("K49_"+ch,"2"),("C_SH_"+ch,"2"),("R_GRID_"+ch,"2"),
            ("J_MC_"+ch,"2"),("J_MM_"+ch,"2"),("J_RIAA_"+ch,"2"))
    for resistor, relay in (("R12_","K12_"),("R59_","K59_"),("R147_","K147_")):
        branch=f"{resistor}{ch}"
        exact(f"{branch}_SW", (branch,"2"),(f"{relay}{ch}","1"))
    exact(f"PHONO_RIAA_IN_{ch}",("C_IN_"+ch,"2"),("R_GRID_"+ch,"1"),("J_RIAA_"+ch,"1"))
expected_ground={("J_GND_BOUNDARY","1")}
for ref,ch in (("T1","L"),("T2","R")):
    expected_ground.update({
        (ref,"2"),(ref,"8"),(ref,"9"),
        (f"J_MC_{ch}","2"),(f"J_MM_{ch}","2"),
        (f"K49_{ch}","2"),(f"K12_{ch}","2"),(f"K59_{ch}","2"),(f"K147_{ch}","2"),
        (f"C_SH_{ch}","2"),(f"R_GRID_{ch}","2"),(f"J_RIAA_{ch}","2"),
    })
exact("IGND_IN",*expected_ground)
exact("PHONO_SIG_GND_TRUNK",("J_GND_BOUNDARY","2"))
if nets.get("IGND_IN",set()) & nets.get("PHONO_SIG_GND_TRUNK",set()):
    raise SystemExit("FAIL: IGND_IN is shorted to PHONO_SIG_GND_TRUNK at the boundary")
for name in nets:
    if "CHASSIS" in name.upper() or name.upper() in ("PE","PROTECTIVE_EARTH"):
        raise SystemExit(f"FAIL: forbidden local bond net present: {name}")
print(f"PASS: {len(nets)} named nets; LL1941 pin maps, source selection, load network, MM/RIAA interfaces and isolated ground boundary checked.")
