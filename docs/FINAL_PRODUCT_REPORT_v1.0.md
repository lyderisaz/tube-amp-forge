# Hi-Fi Tube Preamplifier — Final Product Report v1.0

Date: 2026-12-05 · Baseline: `docs/FINAL_REQUIREMENTS.md` rev 0.5 · Repository: lyderisaz/tube-amp-forge

## 1. Product and status in one paragraph

A two-channel, all-tube-signal-path hi-fi preamplifier with LINE, MM and MC phono and Bluetooth inputs, a passive bass/treble network with a DIRECT bypass, common stereo volume (manual and remote), two 6E5 level indicators, and RCA plus true-balanced XLR outputs. The requirements baseline (G0) and the system architecture (G1) are approved. **The product is a documented, analytically screened design. It is not built, not simulated in SPICE and not measured.** The tube-signal-path candidates are chosen. The power supply, the safety review and verification remain open.

## 2. Architecture (approved G1 baseline, D-027)

| Block | Selected candidate | Decision / status |
|---|---|---|
| Inputs | 2× stereo RCA LINE (≥47 kΩ, 100 kΩ preferred), MM, MC, Bluetooth; relay source selection | Confirmed (IN-001..007) |
| MM phono | E88CC input gain triode → E88CC RIAA follower → buffered N1 RIAA network → ECC83S post-RIAA gain and output follower; about 41.35 dB net at 1 kHz | Candidate; model unvalidated |
| MC phono | Lundahl LL1941 step-up, 1:16 connection, nominal 100 Ω load (DL-103 and Quintet Red) | D-028, proposed, user approval pending |
| Tone | Passive bass/treble, about 6 dB flat loss, DIRECT bypass with matched reference pad | Analysis only; exact R/C values open |
| Volume | 50 kΩ binary T-pad / relay attenuator candidate versus motorized pot | Comparison only; selection open |
| Line stage | Two cascaded ECC83S gain stages plus ECC83S cathode follower, global feedback to first cathode | D-026 |
| RCA output | Parallel-section ECC99 cathode follower | D-025 |
| XLR output | Active ECC88 differential stage, two cathode-follower legs (Lundahl LL1970 transformer retained as fallback) | D-022 targets: ≤60 Ω per leg, ≤120 Ω differential |
| Indicators | Two 6E5, optional 0D3/VR150 150 V rail | Proposal |
| Power | Tube rectifier mandatory (EZ81 or GZ34S candidate); heater AC/DC open | Open (G5) |

Estimated load: heaters 39.1 VA (EZ81) or 42.3 VA (GZ34S); B+ tube load 28.99–37.65 W before supply losses. These are screening figures, not transformer ratings.

## 3. Performance versus the approved targets

"Analytical" means a quasi-static or small-signal Python calculation with third-party Koren tube models. None of these is a measured result.

| ID | Target | Current evidence | Status |
|---|---|---|---|
| PERF-002 | THD ≤0.01 % at 1 kHz, 1 V RMS | Line stage 0.00239 % at 1.073 V (reproduced) | Analytical, meets |
| PERF-005 | ≥5 V RMS at ≤0.1 % THD into 10 kΩ | Line stage 0.01209 %, line stage plus ECC99 output 0.018646 % at 5 V (reproduced) | Analytical, meets |
| PERF-011 | Gain 6–12 dB | +9.954 dB nominal, +9.885 dB stress (small-signal MNA) | Analytical, meets |
| PERF-007 | Output impedance ≤150 Ω, 20 Hz–20 kHz | RCA via ECC99 follower; XLR open-loop about 90 Ω per leg, target 60 Ω needs feedback | Open (G4) |
| PERF-001, 003, 004 | Response 10 Hz–50 kHz, +0/−0.5 dB; THD at 20 Hz and 20 kHz | Tone-network and tube-capacitance interaction flagged as a risk at 50 kHz | Open |
| PERF-006 | S/N ≥95 dB A-weighted | Partial noise estimates only (phono 200 Hz–20 kHz, volume pad about 17 µV) | Open |
| PERF-008, 009, 010 | Crosstalk, channel balance, input impedance | Not analysed to acceptance level | Open |

No requirement is marked Verified.

## 4. Phono and interface findings

- The documented source level for the 5 V RCA reference is **1.676977 V RMS**. This supersedes the earlier 1.746541 V figure.
- The worst-case 5× stress input (Quintet Red 1:32 / 500 Ω, 9.27 V) needs at least **14.85 dB** of attenuation. DL-103 1:16 / 100 Ω needs 1.51 dB.
- The D-026 solver converges up to about **1.198 V RMS at the D-026 grid**, equivalent to 5.076 V RMS of source. Only the Quintet Red 1:32 stress cases exceed it. This is a numerical-domain boundary, not a validated overload limit.
- 1:16 is the sensible default ratio. 1:32 materially increases downstream stress.

## 5. Hardware and design files

The input stage has a generated native KiCad schematic (`hardware/phono_input/`, 26 nets, ERC errors 0, pin-level connectivity check passing in CI). No other board, layout or build exists. Analysis scripts are under `analysis/`. The documents for each gate are indexed in `docs/INDEX_v0.1.md`.

## 6. Open items before a buildable product

1. **G2:** MM connector/cable capacitance, MC load range approval, full-band noise, overload and RIAA accuracy.
2. **G3:** exact tone-network values, volume-control selection, 6E5 detector and supply, exact gain.
3. **G4:** complete the XLR and RCA output circuits with feedback, stability, impedance, CMRR and fault analysis; define the power-amplifier load envelope.
4. **G5:** rectifier, transformer and heater method; B+ and heater schedule.
5. **G6:** safety jurisdiction and qualified safety/EMC review before any mains or high-voltage prototype. Not closed, and not claimed.
6. **Verification:** SPICE with validated models (the E88CC model shows a material mismatch), analyzer selection and a measured test plan, then a physical prototype and measurement.

## 7. Caveats

The tube models are third-party fits. The E88CC model shows a material typical-point mismatch. Several earlier results were corrected during review (gain reference, input-network resistor, load impedances), and one source-level reference could not be reproduced and was re-derived. The design carries 250 V B+ and mains. Do not build or energize it without the G6 review by a competent person.
