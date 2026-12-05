# SPICE Verification v1.0 (ngspice 42)

Date: 2026-12-05. Netlists: `simulation/line_out/`. Models: `simulation/models/JJ_Triodes_Koren_ngspice.lib` (identical Koren parameters; `PWRS` rewritten as `sgn()*PWR()` for ngspice). Harness: `analysis/spice/spice_run.py`.

**Limits of this evidence.** Third-party Koren tube models (the E88CC model has a documented typical-point mismatch), ideal power rails, no tube spread, no layout parasitics, no cable except where stated, resistor thermal noise only (tube noise as 2.5/gm grid resistors, no flicker noise). This is simulation, not measurement.

| ID | Target | Result | Where | Verdict |
|---|---|---|---|---|
| PERF-011 | gain 6–12 dB | +9.47 dB (LINE in to RCA out, max volume, tone flat) | `line_path_full_v1_0.cir` | meets |
| PERF-001 | 10 Hz–50 kHz, +0/−0.5 dB | −0.087 dB at 10 Hz, −0.037 dB at 50 kHz | same | meets |
| PERF-002 | THD ≤0.01 % at 1 kHz, 1 V | 0.0038 % | same | meets |
| PERF-003/004 | THD ≤0.03 % at 20 Hz and 20 kHz | 0.0038 % / 0.0038 % | same | meets |
| PERF-005 | ≥5 V at ≤0.1 % THD, 10 kΩ | 5.00 V at 0.0191 % | same | meets |
| PERF-006 | S/N ≥95 dB A-weighted re 2 V | 99.5 dB (21.1 µV A-weighted; thermal noise only, no hum or flicker) | same, `.noise` | meets in simulation; not conclusive |
| PERF-007 (RCA) | ≤150 Ω, 20 Hz–20 kHz | 59–69 Ω | `line_d026_ecc99_v1_0.cir` | meets |
| PERF-007 (XLR) | design target 60 Ω/leg, 120 Ω diff. | 47 Ω per leg, 14 Ω differential | `xlr_stage_v1_0.cir` | meets target |
| Load stability | no peaking into cable capacitance | no peaking with 3 nF on the RCA output (Ccomp = 5 pF) | `line_d026_ecc99_v1_0.cir` | meets |
| XLR | 0 dB differential gain, balanced | +0.06 dB; leg amplitude ratio 0.986 (0.12 dB) | `xlr_stage_v1_0.cir` | meets |
| XLR THD | PERF-002/005 on the differential output | 0.0016 % (1 V, all three frequencies); 0.0082 % at 5 V; 0.0123 % at 7.5 V | same | meets |
| MM phono | RIAA accuracy, 41 dB gain | gain 41.18 dB; RIAA deviation within ±0.04 dB, 20 Hz–50 kHz, with a resistive 1.3 kΩ cartridge; a 500 mH cartridge inductance adds −0.32 dB at 10 kHz and −2.55 dB at 20 kHz (cartridge-electrical, not an amplifier error) | `simulation/phono/mm_phono_candidate.cir` | meets with resistive source |
| PERF-009 | channel balance ≤0.5 dB | 0.05 dB worst-case ladder tracking (0.1 % resistors) | `tpad_ladder_values_v1_0.py` | meets (calculation) |

The compensation capacitor in the D-026 second stage was changed from 22 pF to **5 pF** on SPICE evidence: at 22 pF the line stage alone used 0.41 dB of the 0.5 dB budget at 50 kHz.

**Not simulated or not demonstrable here:** crosstalk (PERF-008), CMRR (the simulated pair is perfectly matched), the MC step-up transformer path, 6E5 indicator, mute and protection circuits, power-supply ripple and heater hum, flicker noise, startup transients, tube spread and ageing, and anything with real layout or wiring.
