# CAD boards v1.0 (generated KiCad schematics and PCBs)

Generator: `scripts/cad/build_board.py <board>` (data in `scripts/cad/forge/boards.py`; values follow `simulation/**/*.cir`, `docs/G5_POWER_SUPPLY_DESIGN_v1.0.md`, `docs/G3_VOLUME_LADDER_VALUES_OUTPUT_v1.0.txt`). CI: `.github/workflows/amp-boards-cad-v1.yml` (KiCad 10.0.8: netlist, ERC gate, DRC, gerbers, PDFs).

| Board | Path | Parts | Size mm | ERC errors | DRC clearance | Unconnected |
|---|---|---|---|---|---|---|
| Line/RCA/XLR channel (x2) | hardware/line_channel | 67 | 280x162 | 0 | 0 | 0 |
| MM phono channel (x2) | hardware/phono_channel | 29 | 220x94 | 0 | 0 | 0 |
| Relay ladder (stereo) | hardware/ladder | 60 | 240x129 | 0 | 0 | 0 |
| PSU | hardware/psu | 53 | 300x203 | 0 | 0 | 0 |

## Not done / must be verified before manufacture
- Footprints are generic through-hole; relay, octal tube bases (GZ34S), transformer, electrolytic sizes and heatsinks are placeholders.
- PSU regulator reference strings (zeners/dividers), heater elevation +30 V network and heater return are first-pass and unsimulated; trim at bring-up.
- Not included: MC step-up (LL1941, off-board), selector, control logic, 6E5 indicators, 0D3, mute/protection boards.
- Auto-placed (shelf) and auto-routed with a simple grid router: no hum/grounding/layout review. HV creepage for 467 V peak needs human review (clearances used: 0.8 mm).
- G5/G6 safety review still open.
