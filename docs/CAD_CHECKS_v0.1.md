# Stereo phono input CAD checks v0.1

Acceptance criteria for `hardware/phono_input/`, enforced by `.github/workflows/phono-input-cad-v2.yml`.

## Source and generation
- Source of truth: `scripts/cad/generate_stereo_phono_input.py` (placements in mil, converted to mm).
- Outputs: `stereo_phono_input.kicad_sch`, `TAF.kicad_sym`, `sym-lib-table`, `stereo_phono_input.kicad_pro`.
- Tool: KiCad 10.0.8, pinned in the workflow.

## Gates (job fails if any fails)
1. **Netlist pin schedule.** `scripts/cad/check_stereo_phono_netlist.py` verifies every LL1941 pin map, source selection, load network, MM/RIAA interface and the isolated IGND_IN / PHONO_SIG_GND_TRUNK boundary against the exported netlist.
2. **ERC errors = 0.** `kicad-cli sch erc --severity-error --exit-code-violations`.

## Reported, not gated
- ERC warnings are printed in full in the job log and committed as `stereo_phono_input-erc.rpt`.
- Footprints are intentionally unassigned (see the schematic comments). Footprint warnings are expected until mechanical reconciliation.

## Accepted warnings
- `isolated_pin_label` on `PHONO_SIG_GND_TRUNK`: the net is deliberately exposed at `J_GND_BOUNDARY` for the external connection. It is accepted as-is and is not a connectivity error.

## Not covered by these checks
- Electrical values, SPICE behaviour, mechanical fit, and safety (G5/G6). These remain governed by `project/STATUS.md`.
