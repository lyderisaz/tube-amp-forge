# G2 — LL1941 1:16 Input Schematic and Grounding Integration

**Revision:** 0.1  
**Date:** 2026-12-02  
**Status:** Functional input-sheet definition; pin-level PCB release HOLD  
**Affected requirements:** IN-003, PH-002, PH-003, PH-004; G2 OPEN  
**Basis:** Lundahl LL1941 datasheet R101123; existing MM input and LL1941 load-switching proposal

## 1. Design boundary

This sheet integrates the LL1941 as the 1:16 MC source into the existing shared MM/RIAA input. It does not change the MM tube stages, RIAA network, gain target, or requirements baseline. The 1:16 ratio and 100 Ω E96 network remain working candidates, not approved decisions; PH-003 load options remain proposed.

**Transformer connection:** use the manufacturer's complete serial-primary / serial-secondary 1:16 connection drawing (R101123) as the internal T1 pin-level wiring definition, viewed from the component side. Do not redraw or infer winding pin links from a bottom-view footprint. The drawing is the controlled pin map for this revision.

## 2. Functional schematic

The following is the complete external signal/load topology. T1's internal winding connections and numbered terminals are exactly those in the manufacturer 1:16 drawing, not a substitute guessed pin map.

```text
MC INPUT (RCA/coax)                         SHARED PHONO INPUT
J_MC centre ─────── T1 primary, 1:16 ───── T1 secondary ───┐
J_MC shell ──────── manufacturer coax-ground connection   │
                                                           ├── K_SRC (MC position)
MM INPUT (RCA) ────────────────────────────────────────────┘
                                                               │
                                                    INPUT_NODE (IN+)
                                                               │
                  ┌────────────────────────────────────────────┼───────────────┐
                  │                                            │               │
             R49 = 49.3 kΩ                                CSH = 50 pF       K_LOAD bank
                  │                                            │               │
                  └──────────────────────── IGND_IN ───────────┴───────────────┘
                                                               │
                                                     C_IN = 2.2 µF
                                                               │
                                                     MM input grid node
                                                               │
                                              existing 1 MΩ grid-return branch
                                              and existing E88CC MM input stage
                                                               │
                                                        existing N1 RIAA chain

K_LOAD branches (all resistor returns to the designated input return):
  K12  ─ R12  = 12.1 kΩ  (40 Ω nominal cartridge-load state)
  K59  ─ R59  = 59.0 kΩ  (100 Ω nominal cartridge-load state)
  K147 ─ R147 = 147 kΩ   (500 Ω nominal cartridge-load state)
  K49.3 disconnects R49 only in the 500 Ω state.
```

The drawing is functional, not a PCB netlist. K_SRC selects one cartridge source only; it must not parallel the MM cartridge and T1 secondary. The single 49.3 kΩ resistor and the shared input capacitance belong to the selected source node and must not be duplicated in the MC path.

## 3. Source and load truth table

| Mode | K_SRC | K49.3 | K12 | K59 | K147 |
|---|---|---|---|---|---|
| MM | MM | closed | open | open | open |
| MC 40 Ω | LL1941 | closed | closed | open | open |
| MC 100 Ω | LL1941 | closed | open | closed | open |
| MC 500 Ω | LL1941 | open | open | open | closed |

Only one of K12/K59/K147 may be closed. The 40 Ω state is not for the Denon DL-103. The 500 Ω state is optional and carries higher downstream level/overload demand. The 100 Ω state is the working common candidate, not an approved PH-003 value.

Use a muted, break-before-make transition. For transitions to 500 Ω, open K12/K59 before changing K49.3/K147. For transitions from 500 Ω, restore K49.3 before removing K147. Do not release relay part numbers, coil drive, control truth logic or failure-state claims until the actual components are selected and checked.

## 4. Grounding and shield integration

Define a local low-level input-ground node **IGND_IN** adjacent to the input connector/T1/load network. Keep the following conductors explicit and separate in the drawing and layout:

- cartridge primary return, following the LL1941 1:16 manufacturer connection;
- LL1941 secondary/load return;
- T1 can/core connection;
- MM input/grid-return reference;
- system signal-ground trunk;
- chassis and protective earth (PE).

For the manufacturer's unbalanced-input instruction, connect LL1941 pins **9 and 8** to the designated input-ground node. Pin 8 is identified by Lundahl as **can + core**. For an unbalanced coaxial cartridge cable, follow the manufacturer's specific exception: ground the cartridge through **pin 2**, not through pins **1+4**. Preserve the 1:16 primary centre-tap arrangement exactly as drawn by Lundahl; do not apply the 1:32 “primary cold” grounding instruction to this 1:16 design.

These are connection instructions for the transformer, not permission to bond IGND_IN to chassis or PE at an arbitrary point. The project does not yet have an approved complete-system signal-ground/chassis-bond implementation in the inspected decision record. Therefore the IGND_IN-to-system-ground/chassis bond point remains a system-level HOLD pending reconciliation with the full grounding plan. Protective earth remains continuous; it must never be lifted or used as a signal-return workaround.

Do not use the mu-metal can, transformer mounting screws, PCB mounting hardware or chassis as an undocumented signal-current path. Route the cartridge primary as a short, symmetric, shielded/twisted low-level loop away from mains transformer flux, rectifier charging loops and heater wiring. Keep secondary, load and 2.2 µF coupling loops short. Mirror the complete topology and grounding geometry between channels.

## 5. Nominal loading and retained assumptions

- R49 = 49.3 kΩ is the physical connector termination; in conjunction with the 1 MΩ grid-return branch through 2.2 µF it gives approximately 47 kΩ effective real termination at 1 kHz.
- The 50 pF fixed shunt and 31.24 pF estimated E88CC Miller contribution give 81.24 pF before cable, connector, relay and PCB parasitics.
- The 2.2 µF coupling capacitor and 1 MΩ grid-return branch remain as in the corrected complete-MM-interface model.
- The corrected 1:16 / 100 Ω network is 59 kΩ in parallel with 49.3 kΩ on the secondary side. The current model gives 104.571 − j1.364 Ω cartridge-referred at 1 kHz.
- Actual cartridge/cable capacitance, final relay/PCB capacitance, final input-stage capacitance and transformer loaded response remain unmeasured.

## 6. Release checks and explicit HOLD items

This is not a PCB-release schematic. Before pin-level release:
1. Transcribe the R101123 1:16 component-side drawing into the project's chosen schematic CAD symbol/footprint and independently compare every numbered terminal and winding polarity against the PDF.
2. Run an electrical-rule/continuity review of the resulting schematic netlist, including pin 9, pin 8, pin 2 and the pins 1+4 coax exception.
3. Reconcile IGND_IN and the MM grid-return node with the complete project signal-ground/chassis/PE plan; no bond point is assumed here.
4. Select actual relay components and verify contact material for dry-circuit use, parasitic capacitance, contact resistance, power-off state, interlocking and mute timing.
5. Replace the estimated 50 pF/31.24 pF input-capacitance model with the final connector, cable, relay, PCB and tube input values.
6. Recalculate loading/noise/overload for the final load states and obtain actual LL1941 loaded-response evidence.

No physical transformer measurement, SPICE simulation, PCB implementation, relay test, hum test or safety validation is claimed. G2 remains OPEN.

## 7. Primary source

Lundahl Transformers, **LL1941 datasheet R101123**, one-page manufacturer drawing, “Pin layout (viewed from component side) and winding schematics,” serial-serial 1:16 connection and grounding notes: https://www.lundahltransformers.com/wp-content/uploads/datasheets/1941.pdf

The datasheet states 1 + 1 : 16 + 16 turns, primary winding resistance 0.8 Ω each, secondary winding resistance 105 Ω each, 1:16 serial-connection response 10 Hz–100 kHz ±1 dB under 10 Ω source/open-secondary conditions, and winding/core isolation data. Those are component specifications under stated conditions, not loaded-system performance or safety certification.
