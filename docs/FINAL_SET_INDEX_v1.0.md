# Final design set v1.0: index

Status: complete generated set (system schematic, nine boards, wiring list, BOM). **Simulated/ERC/DRC-checked only; not built, not measured, no human layout or safety review (G5/G6 open).**

## 1. Documents
| Item | Where |
|---|---|
| System schematic (board interconnect, panel parts, transformer) | `hardware/system/system.kicad_sch`, `system-sch.pdf` |
| Block diagram (signal, control, supply) | `hardware/system/system_block_diagram_v1.0.pdf/.svg` |
| Wiring list (every system net with endpoints) | `hardware/system/wiring_list_v1.0.csv`, renames `net_renames_v1.0.csv` |
| Design book / SPICE / PSU / ladder | `docs/DESIGN_BOOK_v1.0.md`, `docs/SPICE_VERIFICATION_v1.0.md`, `docs/G5_POWER_SUPPLY_DESIGN_v1.0.md` |
| BOM (generated from boards x quantity) | `hardware/bom/BOM_cad_v1.0.csv` (earlier hand BOM: `BOM_v1.0.csv`) |
| Build, bring-up and test plan | `docs/BUILD_BRING_UP_AND_TEST_PLAN_v1.0.md` |

## 2. Boards (each: `.kicad_sch`, `.kicad_pcb`, gerbers in `fab/`, ERC/DRC reports, PDFs)
| Board | Qty | Parts | Function |
|---|---|---|---|
| `psu` | 1 | 68 | GZ34S raw B+, 250 V / 180 V MOSFET regulators, references, -150 V, 12 V, phono DC heater, +30 V heater elevation |
| `mc_input` | 1 | 20 | 2x LL1941 1:16, selectable 40/100/500 ohm load |
| `phono_channel` | 2 | 29 | E88CC, RIAA, ECC83S per channel |
| `selector` | 1 | 20 | 5 DPDT relays, grounding of unselected inputs, Bluetooth in |
| `ladder` | 1 | 60 | 7-bit relay T-pad, ULN2803 driver |
| `line_channel` | 2 | 67 | buffer, tone/DIRECT, D-026, ECC99 RCA, XLR stage |
| `output_mute` | 1 | 65 | output relays, mute, 6-bus DC-fault monitor |
| `control` | 1 | 21 | RP2040-class module, 2x MCP23017, 2x ULN2803, 5 V |
| `indicators` | 1 | 34 | 2x 6E5 with detectors, 0D3 reference |

## 3. Automatic checks (KiCad 10.0.8 in CI)
All nine boards: 0 DRC clearance errors, 0 shorts, 0 unconnected pads, 0 unrouted nets; remaining DRC items are warnings (footprints not in a KiCad library; unused tube sections). ERC: 0 errors on all boards and the system sheet. System wiring: every one of 97 system nets has at least two endpoints.

## 4. Known deviations and open items
- **E88CC count 10, not 9** (design book): one XLR current-source tube per channel.
- **Selector relay 5 is a spare input**; MM/MC is chosen by cabling (MM jack or MC step-up output to the phono input), because MM and MC share one phono chain.
- **Ladder** now has a 2.2 uF coupling capacitor to the buffer grid (80 V DC) so the shunt resistors do not load the bias; the SPICE model had a 50 k stand-in. Re-simulate with the real ladder if desired.
- **Tone pots** are off-board (front panel, 20 k linear each), DIRECT is a relay on the line board.
- **Unsimulated**: PSU regulators (zener/divider references are first-pass), 6E5 detector chain, DC monitor, control logic, crosstalk, MC path.
- **Control**: `TRIP_N` is pulled up to 12 V on the output board; needs a level clamp to 3.3 V on the control board before the MCU (the control board has only a 3.3 V pull-up). Fix before building.
- **Placeholders** (verify against datasheets): relay, GZ34S/0D3/6E5 octal pin maps, LL1941 pins, electrolytic sizes, heatsinks, transformer winding data.
- **Layout**: auto-placed and auto-routed, 0.8 mm clearance on HV (467 V peak needs human creepage review); no hum, grounding or heater-routing review.
- **Safety**: G5/G6 review not done; mains and 450 V work needs a qualified person.
