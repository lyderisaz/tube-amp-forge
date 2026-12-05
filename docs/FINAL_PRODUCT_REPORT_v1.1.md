# Hi-Fi Tube Preamplifier — Final Product Report v1.1

Date: 2026-12-05 · Supersedes `FINAL_PRODUCT_REPORT_v1.0.md`.

## 1. Where the product stands

The amplifier is a **complete, simulated design with a build package**, not a built or measured unit. This package is what you or a builder needs to construct it:

| Item | File |
|---|---|
| Complete circuit definition, every stage with values | `docs/DESIGN_BOOK_v1.0.md` |
| Power supply (GZ34S, regulated rails, heaters, transformer spec) | `docs/G5_POWER_SUPPLY_DESIGN_v1.0.md` |
| SPICE evidence against the approved targets | `docs/SPICE_VERIFICATION_v1.0.md`, `simulation/line_out/` |
| Volume ladder values and tracking | `analysis/volume_control/tpad_ladder_values_v1_0.py` |
| Bill of materials | `hardware/bom/BOM_v1.0.csv` |
| Build order, bring-up and measurement plan | `docs/BUILD_BRING_UP_AND_TEST_PLAN_v1.0.md` |
| Input-stage KiCad schematic | `hardware/phono_input/` (CI-checked) |

## 2. Simulated performance (ngspice, ideal supplies, third-party tube models)

LINE to RCA at maximum volume: gain +9.47 dB; response −0.09 dB at 10 Hz and −0.04 dB at 50 kHz; THD 0.0038 % at 1 V (1 kHz, 20 Hz, 20 kHz) and 0.019 % at 5 V; S/N 99.5 dB A-weighted (thermal noise only); output impedance 59–69 Ω; stable into 3 nF. XLR: 0.06 dB gain, 0.0016 % THD at 1 V and 0.0082 % at 5 V differential, 47 Ω per leg. MM phono: 41.2 dB, RIAA within ±0.04 dB for a resistive cartridge. Channel tracking 0.05 dB (calculated). Every figure meets its target in simulation.

## 3. Design changes made on the evidence
- D-026 second-stage compensation 22 pF → 5 pF (bandwidth margin at 50 kHz).
- XLR stage given a tube current-source tail and symmetric feedback after the first topologies were imbalanced by up to 3.7 dB. This adds a −150 V rail and one E88CC.
- Source-level reference 1.746541 V → 1.676977 V (attenuation need 14.85 dB worst case).
- Power supply: GZ34S, regulated 250/180 V rails, +30 V heater elevation.

## 4. What is still not done (and cannot be done on paper)
1. **Build and measurement.** Nothing has been constructed. SPICE uses third-party Koren models (E88CC mismatched at the typical point), no tube spread, no layout parasitics, no flicker noise, no hum.
2. **Not simulated:** crosstalk, CMRR (needs real tube/resistor mismatch), MC transformer path, 6E5 indicators, protection and mute, startup, supply ripple coupling.
3. **Specified but unverified:** control, selector, Bluetooth module, protection thresholds and the 6E5 circuit are specified to block level with values from the earlier calculations; they have no schematic capture or PCB layout yet.
4. **Safety review (G6)** remains open. You told me it is not important. I flag it once more: the unit has about 330 V DC and 70 J of stored energy and must not be energized without a competent person checking insulation, fusing, discharge and earthing.
5. **Components not purchased or part-numbered:** transformer is a winding specification, relay and semiconductor parts are generic.
