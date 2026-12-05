# G2/G3 — Phono-to-Line Maximum-Volume Source-Level Interface Screen

**Revision:** 0.1  
**Recorded:** 2026-12-02  
**Status:** Cross-stage analytical level comparison; proposal only  
**Affected requirements:** PH-003, PERF-003, PERF-011; G2/G3 interface  
**Calculation:** `analysis/phono/phono_to_line_source_level_interface.py`

## 1. Objective

Determine whether the corrected E96-load 5× phono overload outputs exceed the source level used in the existing D-026 + ECC99 RCA nonlinear cascade's 5 V RMS output characterization. Quantify the volume attenuation required to bring each phono output back to that previously characterized source level at maximum-volume / flat-tone conditions.

This is an interface-level comparison, not a new line-stage overload limit or a claim that higher input levels necessarily cause a specific failure.

## 2. Reference and method

The existing `docs/G1_G4_D026_ECC99_NONLINEAR_CASCADE_REV0_1.md` reports:
- 5.000 V RMS RCA output into 10 kΩ;
- required external source input at maximum volume / flat tone: 1.746541 V RMS;
- this source input includes the candidate T-pad maximum-volume gain of 0.5, E88CC buffer gain 0.959813 and flat-tone transfer.

The corrected E96-load phono 5× outputs are taken from `docs/G2_MM_FULL_CHAIN_SELECTABLE_LOAD_1KHZ_SCREEN_REV0_1.md`. The required attenuation is:

`Amin = 20 log10(Vphono,5x / 1.746541 V)`

This only brings the source level down to the previously characterized 5 V RCA source point. It does not establish a safe line-stage overload threshold, and it assumes the volume control is upstream of the tone network as in the documented candidate architecture.

## 3. Results

| Cartridge | Ratio | Load | Phono output at 5× (V RMS) | Minimum attenuation to 5 V RCA reference (dB) |
|---|---:|---:|---:|---:|
| DL-103 | 1:16 | 100 Ω | 1.9801 | 1.09 |
| DL-103 | 1:16 | 500 Ω | 2.6029 | 3.47 |
| DL-103 | 1:32 | 100 Ω | 4.0326 | 7.27 |
| DL-103 | 1:32 | 500 Ω | 5.2503 | 9.56 |
| Quintet Red | 1:16 | 40 Ω | 3.7553 | 6.65 |
| Quintet Red | 1:16 | 100 Ω | 4.2986 | 7.82 |
| Quintet Red | 1:16 | 500 Ω | 4.6182 | 8.45 |
| Quintet Red | 1:32 | 40 Ω | 7.8856 | 13.09 |
| Quintet Red | 1:32 | 100 Ω | 8.7495 | 14.00 |
| Quintet Red | 1:32 | 500 Ω | 9.2737 | 14.50 |

DL-103 40 Ω settings are excluded because they violate its ≥100 Ω recommended load.

## 4. Engineering interpretation

1. At the 5× stress point, all evaluated phono outputs exceed the source level used for the existing 5 V RCA characterization.
2. The largest demand is Quintet Red / 1:32 / 500 Ω: at least 14.50 dB attenuation is needed to bring the source down to 1.746541 V RMS.
3. The 1:16 DL-103 / 100 Ω case is closest to the characterized source level, requiring 1.09 dB attenuation. The 1:16 Quintet Red cases require 6.65–8.45 dB.
4. The volume attenuator's candidate range (0–63.5 dB) is sufficient in nominal range, but this does not verify its maximum-volume state, switching transients, source impedance, or overload behavior.
5. The 1:32 ratio and high-load settings increase both phono output and the downstream attenuation required. This reinforces the 1:16 default-candidate rationale pending transformer measurement.

## 5. Limitations

- The 5× multiplier is an engineering stress assumption, not an approved maximum groove-velocity specification.
- The 1.746541 V reference comes from a candidate D-026 + ECC99 RCA cascade, not an approved or physically validated line-stage limit.
- No D-026 nonlinear run was performed at the higher phono source levels shown in the table; attenuation is calculated only to return to the existing characterized source point.
- The calculation is 1 kHz only and excludes full-band RIAA overload, transformer core saturation, cartridge frequency dependence, tube spread, grid current, and line-stage recovery.
- No SPICE simulation, physical measurement, requirement change, ratio/load approval or G2/G3 gate closure is claimed.

**Disposition:** retain as a cross-stage level-budget warning. A full D-026/RCA cascade run with the actual phono-source envelope and volume setting is required before claiming overload margin.

## 6. Correction — 49.3 kΩ compensated input termination (2026-12-02)

The affected phono source levels in Section 3 used the superseded 47 kΩ external-resistor MC network. The actual input uses a 49.3 kΩ resistor with the coupled 1 MΩ grid return (approximately 47 kΩ effective at 1 kHz). The corrected four-triode outputs and attenuation to the 1.746541 V RMS D-026 reference are:

| Cartridge | Ratio | Load | Corrected phono output at 5× (V RMS) | Corrected attenuation to reference (dB) |
|---|---:|---:|---:|---:|
| DL-103 | 1:16 | 100 Ω | 1.9951 | 1.16 |
| Quintet Red | 1:16 | 40 Ω | 3.7624 | 6.67 |
| Quintet Red | 1:16 | 100 Ω | 4.3080 | 7.84 |
| Quintet Red | 1:32 | 40 Ω | 7.8854 | 13.09 |

These rows were recalculated with the corrected input network and 4096/8192-phase full-chain model. All other Section 3 source rows are unchanged. The D-026 nonlinear cascade was not rerun at these corrected levels; attenuation remains a scalar comparison to the prior 5 V RCA characterization reference, not a new overload pass.

## 7. Reference re-derivation — 2026-12-05

The 1.746541 V reference above is superseded. Re-running `analysis/line_stage/g3_d026_ecc99_nonlinear_cascade.py` gives **1.676977 V RMS** source for the 5.000 V RCA point (same 0.395661 V D-026 grid; chain 0.5 × 0.959813 × 0.491631). The earlier gain model is not reproducible. The lower reference is adopted because it requires more attenuation. Corrected phono levels (Section 6) are used; this table supersedes Section 3.

| Cartridge | Ratio | Load | Phono 5× (V RMS) | Min. attenuation to 1.676977 V (dB) |
|---|---:|---:|---:|---:|
| DL-103 | 1:16 | 100 Ω | 1.9951 | 1.51 |
| DL-103 | 1:16 | 500 Ω | 2.6029 | 3.82 |
| DL-103 | 1:32 | 100 Ω | 4.0326 | 7.62 |
| DL-103 | 1:32 | 500 Ω | 5.2503 | 9.91 |
| Quintet Red | 1:16 | 40 Ω | 3.7624 | 7.02 |
| Quintet Red | 1:16 | 100 Ω | 4.3080 | 8.20 |
| Quintet Red | 1:16 | 500 Ω | 4.6182 | 8.80 |
| Quintet Red | 1:32 | 40 Ω | 7.8854 | 13.45 |
| Quintet Red | 1:32 | 100 Ω | 8.7495 | 14.35 |
| Quintet Red | 1:32 | 500 Ω | 9.2737 | 14.85 |

The worst case (Quintet Red 1:32 / 500 Ω) needs at least 14.85 dB, within the candidate 0–63.5 dB range. All limitations of Section 5 still apply.
