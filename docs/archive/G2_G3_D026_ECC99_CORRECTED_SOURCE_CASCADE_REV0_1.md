# G2/G3 — Corrected D-026/ECC99 Cascade at Phono Source Levels

**Date:** 2026-12-02  
**Status:** Analytical quasi-static calculation; three cases solved, one numerical no-solution  
**Affected interface:** PH-003 / PERF-003 / PERF-011; G2/G3/G4 boundary  
**Calculation:** `analysis/phono/d026_ecc99_corrected_source_cascade.py`

## 1. Objective

Rerun the four D-026/ECC99 nonlinear cascade cases whose source levels changed after correcting the LL1941 complete-MM-interface termination from the superseded 47 kΩ assumption to the actual 49.3 kΩ connector resistor plus the coupled 1 MΩ grid return.

The earlier cascade rows for these four cases are superseded. No ratio/load approval or gate closure is implied.

## 2. Inputs and method

Corrected 5x phono outputs at 1 kHz, from the corrected four-triode phono full-chain calculation:

| Case | Cartridge / ratio / load | Source (V RMS) |
|---|---|---:|
| C1 | DL-103 / 1:16 / 100 Ω | 1.9951 |
| C2 | Quintet Red / 1:16 / 40 Ω | 3.7624 |
| C3 | Quintet Red / 1:16 / 100 Ω | 4.3080 |
| C4 | Quintet Red / 1:32 / 40 Ω | 7.8854 |

The source-to-D-026 input gain is the existing 1 kHz maximum-volume / flat-tone reference ratio:

`G = 0.395661/1.746541 = 0.2265398 V/V`.

For each case, the D-026 ECC83 waveform is solved phase by phase with the existing third-party JJ ECC83S Koren parameters. The resulting distorted waveform, with its DC component removed by the existing 220 µF coupling-capacitor assumption, drives the existing parallel-ECC99 Koren solver. ECC99 load is 10 kΩ, common cathode resistor 2.8 kΩ, individual cathode ballast 22 Ω, and grid reference +96.4099 V. The nonlinear cascade uses the existing 1 MΩ D-026 output load.

The calculation was independently transcribed and executed in the analysis runtime, then checked against the repository reference case. The committed reproducibility script calls the existing repository modules and provides the repeatable project calculation path.

## 3. Results

| Case | D-026 input (V RMS) | D-026 output (V RMS) | RCA output (V RMS) | H2–H10 RCA THD |
|---|---:|---:|---:|---:|
| C1 | 0.451969 | 6.128746 | 5.711469 | 0.02132883% |
| C2 | 0.852333 | 11.556643 | 10.768658 | 0.04086479% |
| C3 | 0.975933 | 13.231953 | 12.329159 | 0.04713973% |
| C4 | — | — | **No solution** | **Not calculated** |

C1–C3 were each repeated at 2048 samples after 1024 samples. Differences were below 3×10⁻⁹ V RMS in RCA output and 1×10⁻⁸ percentage points in THD at the displayed precision.

For C1–C3, ECC99 per-section average plate dissipation was 2.664 W, 2.645 W and 2.636 W respectively. The maximum instantaneous values were 2.788 W, 2.866 W and 2.885 W. These are model outputs, not thermal validation.

### C4 solver disposition

At 7.8854 V RMS source, the D-026 phase solver failed at one or more phases. In the independent 1024-phase run, its first gain-stage cathode variable reached the 0.1 V lower bound with residual 8.31×10⁻⁵, above the 1×10⁻⁸ acceptance threshold. No ECC99 cascade output is available for this case.

This is a numerical failure within the existing bounded quasi-static model, not proof of physical clipping, unsafe operation or hardware failure. A different solver/domain or model may produce a different boundary.

## 4. Baseline regression

At the original 1.746541 V RMS source reference, the independent run produced:
- D-026 input: 0.395661 V RMS;
- D-026 output: 5.365242 V RMS;
- RCA output: 4.999996 V RMS;
- cascaded H2–H10 THD: 0.01864562%.

This reproduces the existing 5 V RCA reference to numerical precision.

## 5. Level-budget implication

All three solved corrected cases produce more than 5 V RMS RCA output at maximum volume and flat tone. This is a consequence of applying the existing linear 1 kHz source-to-D-026 gain to the corrected source levels; it is not an approved overload criterion.

The scalar attenuation needed to return each corrected phono source to the previously characterized 1.746541 V RMS source reference is:

| Case | Attenuation to reference |
|---|---:|
| C1 | 1.16 dB |
| C2 | 6.67 dB |
| C3 | 7.84 dB |
| C4 | 13.09 dB |

These are level-budget values only. They do not validate volume-control code accuracy, switching transients, full-band overload, clipping recovery or performance at intermediate volume settings.

## 6. Limitations

- Third-party Koren models; no validation across the complete trajectory.
- Quasi-static 1 kHz phase-domain calculation, not SPICE or transient analysis.
- No positive-grid current law, tube spread, section mismatch, aging or production variation.
- No coupling-capacitor dynamics, interelectrode capacitance in the nonlinear solver, wiring/relay parasitics, PSU/heater coupling or channel interaction.
- Tone/T-pad/E88CC path is represented by the existing scalar 1 kHz transfer.
- No physical transformer measurement, hardware test, performance verification or safety validation.

**Disposition:** the four corrected source cases have been rerun. C1–C3 have converged analytical results; C4 remains a numerical no-solution. G2 remains OPEN.
