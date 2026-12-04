# Integrated G3 Tone + D-026 + ECC99 RCA Output — Combined MNA Screen

**Revision:** 0.1  
**Date:** 2026-12-01  
**Status:** Integrated analytical MNA; proposed ECC99 input interface, not approved  
**Affected requirements:** CTRL-003, PERF-001, PERF-007, PERF-011; D-026/G4 RCA interface  
**Calculation:** analysis/line_stage/g3_tone_d026_ecc99_integrated_mna.py

## 1. Objective

Replace the earlier 100 kΩ D-026 output-load placeholder with the actual proposed parallel-ECC99 RCA output-stage input network. Integrate the G3 passive tone network, D-026 ECC83 global-feedback line stage and G4 ECC99 cathode follower into one linearized MNA model. Recalculate gain, response, RCA output impedance and D-026 return-ratio stability.

## 2. Proposed ECC99 input interface

The existing G4 candidate specifies one JJ ECC99 per channel, both triode sections paralleled, B+=250 V, common cathode resistor2.8 kΩ, 22 Ω cathode ballast per section, grid reference +96.41 V and 220 µF output coupling capacitor. It did not define the grid-return or grid-stopper resistors, nor the input impedance presented to D-026.

For this integration screen I have selected the following **proposal assumptions**:
- one common 1 MΩ grid-return resistor from the tied grid bus to the +96.41 V bias reference;
- one 1 kΩ grid stopper at each ECC99 grid, mounted at the socket;
- the bias reference is AC-grounded (its source impedance/noise is not yet modeled);
- 5 pF nominal / 15 pF stress additional stray capacitance at the ECC99 grid bus.

These are not approved requirements or decisions. They provide a reproducible input load for integration. The existing D-026 220 µF output coupling capacitor drives the ECC99 grid bus directly; no second interstage coupling capacitor is added.

The ECC99 triode model uses the project's third-party JJ-ECC99 Koren subcircuit capacitances per section: Cgk=2.3 pF, Cga=2.2 pF, Cak=1.0 pF. The candidate operating-point linearization is gm=9.667 mS and rp=2.345 kΩ per section. The model is not manufacturer-supplied or JJ-endorsed.

## 3. Combined topology

The 32-unknown MNA includes:
- the proposed G3 passive tone network and assumed 150 Ω E88CC buffer output impedance;
- D-026 Q1/Q2 common-cathode stages, Q3 cathode follower, 30 kΩ / 22 µF global feedback, 22 pF compensation, coupling capacitors and grid returns;
- actual D-026 output coupling capacitor driving the ECC99 common grid bus;
- ECC99 individual grid stoppers, common 1 MΩ grid return, two triodes with Koren inter-electrode capacitances, 22 Ω individual cathode ballast resistors, 2.8 kΩ common cathode resistor, 220 µF RCA output capacitor and 10 kΩ acceptance load.

The previous separate 100 kΩ output load and 10/50 pF output-stage capacitance placeholder are removed. The ECC99 input admittance is now represented explicitly. The D-026 internal-node stray capacitance remains 5 pF nominal / 15 pF stress. D-026 grid stoppers are 1 kΩ nominal / 4.7 kΩ stress.

## 4. Gain and frequency response

Gain is measured from the ideal source ahead of the assumed 150 Ω buffer output impedance to the RCA output, with bass and treble controls at 50%.

| Result | Nominal | Stress |
|---|---:|---:|
| RCA output gain at 1 kHz | +15.4730 dB | +15.4372 dB |
| Conditional complete-system gain after T-pad −6.0206 dB and E88CC buffer −0.3563 dB | **+9.0961 dB** | **+9.0603 dB** |
| Relative response minimum, 10 Hz–50 kHz | −0.2341 dB at 50 kHz | −0.0483 dB at 50 kHz |
| Relative response maximum, 10 Hz–50 kHz | +0.1056 dB at 9.63 kHz | +0.1101 dB at 11.42 kHz |
| Peak-to-peak response variation | 0.3397 dB | 0.1583 dB |

Both deterministic cases remain within PERF-001's ±0.5 dB flat-setting response target in this integrated linearized model. The conditional gain remains within PERF-011's +6 to +12 dB range.

## 5. ECC99 input and RCA output impedance

The standalone ECC99 input network (1 MΩ common grid return, 1 kΩ stopper per triode, two Koren capacitance sets) gives:
- at 1 kHz: |Zin| ≈ 999.6 kΩ, phase −1.68°;
- at 50 kHz: |Zin| ≈ 563.0 kΩ, phase −55.70°.

The 1 MΩ resistive input is therefore not a constant 1 MΩ at high frequency; the two triode capacitance sets and grid stoppers are material. This is the actual load used in the combined MNA.

Combined RCA output impedance, with the 10 kΩ load removed and the upstream line stage terminated:
| Frequency | |Zout| |
|---:|---:|
| 20 Hz | 69.42 Ω |
| 1 kHz | 59.26 Ω |
| 20 kHz | 59.25 Ω |
| 50 kHz | 59.25 Ω |

This is below PERF-007's 150 Ω limit over the checked 20 Hz–20 kHz band in the stated linearized model. The 220 µF output coupling capacitor is included.

## 6. D-026 return-ratio stability

Return ratio is calculated with the complete passive tone network and ECC99 input/output-stage network present, source resistance terminated, and the 30 kΩ / 22 µF feedback branch opened.

| Scenario / control | Unity crossover | Phase margin | −180° crossover | Gain margin |
|---|---:|---:|---:|---:|
| Nominal, flat | 138.57 kHz | 85.55° | 1.621 MHz | 29.61 dB |
| Nominal, both boost | 138.95 kHz | 85.92° | 1.704 MHz | 29.20 dB |
| Nominal, both cut | 138.97 kHz | 85.94° | 1.710 MHz | 29.20 dB |
| Stress, flat | 116.58 kHz | 73.11° | 619.5 kHz | 22.73 dB |
| Stress, both boost | 117.02 kHz | 73.57° | 623.8 kHz | 22.32 dB |
| Stress, both cut | 117.04 kHz | 73.59° | 624.3 kHz | 22.31 dB |

The mixed control settings fall between the listed end positions. Only one unity-gain crossover and one descending −180° phase crossing were found in the 1 Hz–100 MHz search interval for each tested scenario/control position.

The matrix determinant identity det(Yclosed)/det(Yopen)=1+T was checked at 1 kHz, unity crossover and phase crossover. Maximum numerical residual was 1.63e−10.

## 7. Engineering interpretation

1. Replacing the 100 kΩ placeholder with the proposed 1 MΩ / ECC99 capacitance input load changes the D-026 output interface to a lighter, more realistic candidate load.
2. The combined tone + D-026 + ECC99 response remains within the flat-response target in both deterministic scenarios.
3. The actual RCA output impedance estimate is approximately 59–69 Ω over the checked band, within PERF-007 in this model.
4. The D-026 stress phase margin remains above 73° and gain margin above 22.3 dB across the tested tone-control settings.
5. The conditional connector gain remains approximately +9.06 to +9.10 dB.
6. This is an analytical integration result, not a component approval, SPICE result, THD result or hardware verification.

## 8. Limitations and next stage

- The 1 MΩ grid return, 1 kΩ individual grid stoppers and AC-grounded +96.41 V bias reference are proposed assumptions; the actual bias network must be designed and included.
- The ECC99 gm/rp and capacitances use a third-party Koren model at the candidate Q point; no manufacturer curve validation, section mismatch or tube spread is included.
- No nonlinear system THD, clipping/headroom, overload recovery or DC-fault behavior is included.
- No ECC99 resistor/tube noise in this AC report; noise is recorded separately.
- No E88CC buffer output impedance measurement; 150 Ω remains an assumption.
- No output cable capacitance, relay/contact resistance, two-channel coupling, PSU/heater coupling or physical layout parasitics.
- No SPICE simulation, physical measurement or safety review.

Next: use this exact integrated MNA for the RCA noise budget, then run nonlinear cascade/headroom and component/tube corner analysis. The output-stage input resistor values remain proposals; no requirements or approved decisions are changed, and no G1/G3/G4 gate is closed.

## 9. Sources

1. docs/G1_ECC83S_GLOBAL_FEEDBACK_AC_MNA_REV0_3.md and analysis/line_stage/ecc83_global_feedback_ac_mna.py, D-026 Q points/topology/compensation.
2. docs/G3_SYMMETRIC_JAMES_TONE_NETWORK_CANDIDATE_REV0_1.md, passive tone candidate.
3. docs/G4_RCA_ECC99_PARALLEL_CATHODE_FOLLOWER_SCREEN_REV0_1.md and analysis/rca/ecc99_parallel_cathode_follower_screen.py, ECC99 operating point and cathode-follower topology.
4. simulation/models/JJ_Triodes_Koren.lib, third-party ECC99 capacitances and model parameters.
5. Third-party JJ ECC99 Koren capacitance model: simulation/models/JJ_Triodes_Koren.lib. The JJ manufacturer datasheet capacitances were not used in this revision.

No SPICE simulation, physical measurement, requirement verification, design approval or G1/G3/G4 gate closure is claimed.

## Erratum — manufacturer capacitance cross-check, 2026-12-01

Rev 0.1 used the third-party Koren-library ECC99 capacitances (Cgk=2.3 pF, Cga=2.2 pF, Cak=1.0 pF). A later check against the JJ ECC99 datasheet found Cg/k=5.8 pF, Cg/a=5.1 pF, and Ca=0.91/0.81 pF for systems I/II. The Rev 0.1 numerical results remain valid only for the third-party Koren-capacitance scenario and are superseded for the primary design basis by `docs/G3_D026_ECC99_INTEGRATED_RCA_MNA_REV0_2.md` and `analysis/line_stage/g3_tone_d026_ecc99_integrated_mna_rev0_2.py`.

The manufacturer datasheet copy used for the correction is an undated JJ document hosted at https://www.thetubestore.com/lib/thetubestore/JJ-ECC99.pdf; JJ's official ECC99 product page is https://www.jj-electronic.com/en/ecc99. This source correction is not an arithmetic error in the Rev 0.1 model.
