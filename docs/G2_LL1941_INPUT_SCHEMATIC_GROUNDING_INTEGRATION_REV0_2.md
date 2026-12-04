# G2 — LL1941 1:16 MC Input Schematic and Grounding Integration

**Revision:** 0.2  
**Recorded:** 2026-12-03  
**Status:** Pin-level functional net schedule corrected against Lundahl R101123; CAD/footprint release and system bond point remain HOLD  
**Affected requirements:** IN-003, IN-006, PH-002, PH-003, PH-004; G2 OPEN  
**Supersedes:** `docs/archive/G2_LL1941_INPUT_SCHEMATIC_GROUNDING_INTEGRATION_REV0_1.md`

## 1. Objective and scope

Define the actual LL1941 1:16 terminal connections and integrate them with the existing shared MM/RIAA input and corrected secondary-load network. This is the pin-level electrical connection schedule for CAD capture; it is not a fabricated KiCad file, PCB layout, or release-ready construction package.

The project has confirmed unbalanced RCA phono inputs and manual relay input selection. The LL1941 1:16 ratio and 100 Ω E96 network remain working candidates under proposed D-028, not approved topology/load decisions. No requirement or gate is changed.

## 2. Manufacturer pin map and exact 1:16 wiring

**Primary source:** Lundahl Transformers, LL1941 datasheet R101123, “Pin layout (viewed from component side) and winding schematics,” and “Serial-serial connection 1:16” drawing: https://www.lundahltransformers.com/wp-content/uploads/datasheets/1941.pdf

The following is transcribed from the manufacturer's 1:16 drawing, not inferred from winding names or lead colours.

### Pin-to-net schedule

| LL1941 pin | Manufacturer function / 1:16 connection | Project net |
|---:|---|---|
| 1 | Primary winding terminal; linked to pin 4 | T1_PRI_CT |
| 2 | Primary winding terminal; coax cartridge ground connection | IGND_IN / J_MC shell |
| 4 | Primary winding terminal; linked to pin 1 | T1_PRI_CT |
| 5 | Primary winding terminal; cartridge signal input | J_MC centre |
| 6 | Secondary positive output | T1_SEC_HOT |
| 7 | Secondary winding terminal; linked to pin 10 | T1_SEC_SERIES_LINK |
| 8 | Can + core | IGND_IN |
| 9 | Secondary negative output | IGND_IN |
| 10 | Secondary winding terminal; linked to pin 7 | T1_SEC_SERIES_LINK |

**Required winding links:**
- Primary series connection: **pin 1 ↔ pin 4**.
- Secondary series connection: **pin 10 ↔ pin 7**.
- Primary input: pin 5 = cartridge hot; pin 2 = unbalanced coax cartridge return.
- Secondary output: pin 6 = hot/positive; pin 9 = cold/negative.
- Pin 8 is the can/core terminal.

**Unbalanced RCA grounding instructions from Lundahl:**
- Connect pins **9 and 8** to the phono preamplifier input ground.
- For an unbalanced/coaxial cartridge cable, ground the cartridge through **pin 2**, not through pins **1+4**.
- Therefore, in this project's coaxial RCA implementation, pin 2 and the RCA shell connect to IGND_IN. Pins 1 and 4 remain linked as the primary series connection but are **not additionally grounded**. Do not apply a balanced-cartridge centre-tap grounding arrangement to this coaxial case.

The polarity is the manufacturer's marked 1:16 orientation: pin 5 is the cartridge signal terminal; pin 6 is the secondary positive output. Verify the CAD symbol pin numbers and footprint orientation against the component-side drawing before PCB release.

## 3. Complete signal/load connection

```text
J_MC RCA centre ─────────────────────────────── T1 pin 5
J_MC RCA shell ────────────────┐                T1 pin 2
                               │
                               ├────────────── IGND_IN
                               │
T1 pin 1 ─────┐                │
              ├── T1_PRI_CT   │   (NOT bonded to IGND_IN for coax input)
T1 pin 4 ─────┘                │

T1 pin 10 ────┐                │
              ├── series link │
T1 pin 7 ─────┘                │

T1 pin 6 (secondary +) ── K_SRC_MC ──┐
MM RCA centre ─────────── K_SRC_MM ──┴── INPUT_NODE
T1 pin 9 (secondary −) ────────────────┐
T1 pin 8 (can + core) ─────────────────┤
J_MC shell / T1 pin 2 ─────────────────┤
J_MM shell ────────────────────────────┤
                                       └── IGND_IN

INPUT_NODE ── R49 = 49.3 kΩ ── IGND_IN
INPUT_NODE ── CSH = 50 pF (model allowance) ── IGND_IN
INPUT_NODE ── selected MC load branch ── IGND_IN
INPUT_NODE ── C_IN = 2.2 µF ── MM grid node
MM grid node ── 1 MΩ ── IGND_IN
MM grid node ── existing E88CC input stage / existing N1 RIAA chain
```

The MC transformer secondary negative terminal and can/core are grounded per the manufacturer unbalanced-input note. The primary coax return is grounded through pin 2 per the coax exception. These connections meet at the designated local input-ground node; the primary series link pins 1+4 are not grounded in the coax implementation.

### Secondary load relay states

| Mode | K_SRC | K49.3 (NC) | K12 (NO) | K59 (NO) | K147 (NO) |
|---|---|---|---|---|---|
| Power-off / default | MM or defined source-safe state | closed | open | open | open |
| MM | MM | closed | open | open | open |
| MC nominal 40 Ω | MC / T1 pin 6 | closed | closed | open | open |
| MC nominal 100 Ω | MC / T1 pin 6 | closed | open | closed | open |
| MC nominal 500 Ω | MC / T1 pin 6 | open | open | open | closed |

Only one of K12/K59/K147 may close at a time. The 40 Ω state is not for DL-103. The 500 Ω state is optional and its higher signal/overload demand must be retained in the downstream level budget. The 100 Ω state remains the working common candidate, not an approved PH-003 requirement.

The load network remains the corrected existing implementation:
- 40 Ω label: 12.1 kΩ in parallel with the physical 49.3 kΩ connector resistor and the coupled 1 MΩ grid-return branch.
- 100 Ω label: 59.0 kΩ in parallel with the physical 49.3 kΩ connector resistor and the coupled 1 MΩ grid-return branch.
- 500 Ω label: 49.3 kΩ branch disconnected; 147 kΩ branch selected, with the coupled 1 MΩ grid-return branch retained.

At 1 kHz, the complete-interface model gives 40.005 − j0.185 Ω, 104.571 − j1.364 Ω and 500.915 − j32.616 Ω cartridge-referred respectively. These are calculations from the current model, not measured loads.

## 4. Grounding and chassis integration

### 4.1 Local signal-ground node

Create a dedicated low-level **IGND_IN** copper node at the phono input boundary. Connect to it:
- MM RCA shell and MC RCA shell (with the MC shell returning to T1 pin 2);
- LL1941 pin 9 (secondary cold);
- LL1941 pin 8 (can + core);
- 49.3 kΩ termination return and selectable load-resistor returns;
- 50 pF input-capacitance allowance return;
- 1 MΩ MM grid-return branch;
- the existing MM input-stage signal reference, through the defined phono signal-ground trunk.

Keep the primary series midpoint T1_PRI_CT (pins 1+4) separate from IGND_IN for the coaxial cartridge connection. Do not add a second, undocumented connection through the connector shell, transformer can, mounting screws or chassis.

### 4.2 Chassis and protective earth

The existing G6 safety architecture requires PE to bond directly and mechanically to the metal chassis at the mains entry; PE is never switched, lifted, fused as an audio return, or used to cure hum.

The inspected G1/G6 records do **not** establish an approved system-wide signal-ground-to-chassis bond location or network. Therefore:
- IGND_IN connects to the project signal-ground trunk, not to an arbitrary local chassis point.
- Do not create a local IGND_IN-to-chassis bond at the LL1941/input connector unless the complete system current-loop review explicitly selects it.
- Insulate RCA connector shells and the LL1941 can/mounting arrangement from incidental chassis contact where necessary to prevent an unintended second bond; the final mechanical method must be checked against the actual connector/transformer hardware and qualified safety/EMC review.
- The final signal-ground-to-chassis bond remains a system-level G6/G7 dependency. This is an explicit HOLD, not a missing wire to be guessed.

### 4.3 Layout and current paths

- Place the LL1941 at the rear input boundary, away from mains transformer leakage field, rectifier charging loops, heater wiring, relay coils and Bluetooth/RF circuitry.
- Keep the MC primary pair short and closely coupled; route the secondary/load loop and 2.2 µF coupling connection short.
- Keep the input termination/load return local to IGND_IN; do not route phono return current through relay-coil, indicator, digital or output-stage returns.
- Keep left/right input geometry and ground-return routing symmetrical.
- Ensure the can/core connection reaches IGND_IN only through pin 8; avoid unintended can-to-chassis contact until the complete bond strategy is established.

## 5. Electrical and implementation checks

The following checks are required during CAD capture and review:
1. Compare every T1 pin number and winding link in the CAD symbol against Lundahl R101123 component-side pin layout and 1:16 drawing.
2. Check continuity: pin 1–4, pin 10–7, pin 9–IGND_IN, pin 8–IGND_IN, pin 2–J_MC shell/IGND_IN, pin 5–J_MC centre, pin 6–K_SRC_MC.
3. Check there is no unintended net tie between T1_PRI_CT (pins 1+4) and IGND_IN in the coaxial input configuration.
4. Check K_SRC is break-before-make and load-bank mutual exclusion is enforced; verify default/power-loss states and mute sequencing against selected relay datasheets.
5. Check R49 and load-resistor returns terminate at IGND_IN, not a separate chassis or relay-coil return.
6. Verify physical pin numbering and footprint orientation using the manufacturer's component-side view; bottom-view mirroring errors are a known risk.
7. Reconcile IGND_IN/signal-ground trunk/chassis bond with the complete system ground-current plan before PCB release.
8. Replace the estimated 50 pF fixed shunt and 31.24 pF E88CC Miller contribution with final connector, cable, relay, PCB and tube-input capacitances.

## 6. Sources, limitations and release state

**Primary source:** Lundahl Transformers, LL1941 datasheet R101123, manufacturer pin layout, winding schematics and connection alternatives. The manufacturer's 1:16 drawing explicitly shows primary pins 1+4 linked, secondary pins 10+7 linked, input at pins 5 and 2, output at pins 6 and 9, pin 8 as can/core, and the grounding instructions above. Source: https://www.lundahltransformers.com/wp-content/uploads/datasheets/1941.pdf

The datasheet's 10 Hz–100 kHz ±1 dB statement applies to serial connection with a 10 Ω source and open secondary; it is not loaded-system performance. The stated winding/core isolation figures are component specifications, not system safety certification.

**Release state:** the terminal-level electrical schedule is now sufficiently explicit for CAD capture. CAD capture, footprint assignment, electrical-rule/netlist check, final relay part selection, final mechanical isolation and complete signal-ground/chassis bond review have not been performed. No PCB is released. No physical LL1941 measurement, SPICE simulation, hum test or safety validation is claimed. G2 remains OPEN.
