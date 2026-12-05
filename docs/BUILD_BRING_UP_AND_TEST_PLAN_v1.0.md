# Build, Bring-Up and Measurement Plan v1.0

**Hazard warning.** This design has mains and about 330 V DC (467 V peak at no load) with about 70 J of stored energy. Build and test only if competent with mains and high-voltage work, with an isolating transformer, rated test equipment and a qualified safety review (G6, still open). This plan does not replace that review.

## 1. Build order
1. Chassis, PE bond, transformer, inlet, fuse, NTC; check PE continuity and insulation (both before any power).
2. Power supply on the bench without tubes or audio boards: raw rail, regulated 250 V and 180 V, −150 V, heater windings and +30 V reference. Dummy loads of 2.5 kΩ (250 V) and 1.5 kΩ (180 V).
3. Heaters with the full tube set but B+ disconnected.
4. Output stage and line stage (LINE input only), then volume, tone and selector, then XLR, phono, indicators.
5. Control, mute and protection last, but verify them before connecting any amplifier.

## 2. Bring-up (each step: measure, then proceed)
- Power through a variac and isolating transformer with a current limit; raise slowly.
- Verify before tubes: rails against calculated values (raw 297–363 V depending on mains, regulated 250/180/−150 V), regulator ripple, heater AC and DC voltages at the tube sockets.
- Fit tubes one stage at a time; compare DC points with the design book (section 6 list): stage-1 cathode 1.75 V, ECC99 common cathode about 99.9 V, volume buffer cathode 81.7 V, XLR cathodes about 99 V.
- Discharge procedure after every session: switch off, wait, verify each rail below 5 V with a rated meter (bleeders alone take about 65 s from 467 V to 60 V).

## 3. Verification against the approved requirements
| ID | Test | Equipment and notes |
|---|---|---|
| PERF-001 | swept response, 1 V out, 10 kΩ | audio analyzer, 10 Hz–50 kHz |
| PERF-002–004 | THD, 20 Hz, 1 kHz, 20 kHz, 1 V and 5 V | analyzer, 10 Hz–200 kHz bandwidth; document model and settings |
| PERF-005 | maximum output | 1 kHz up to 0.1 % THD |
| PERF-006 | S/N re 2 V A-weighted, volume maximum, inputs shorted | analyzer with A-weighting; record hum separately |
| PERF-007 | output impedance, RCA and XLR | injection method; also per leg for XLR |
| PERF-008 | crosstalk | define driven/terminated channels in advance |
| PERF-009 | channel balance across volume | all 128 steps, two frequencies |
| PERF-010 | input impedance | LINE ≥47 kΩ (100 kΩ designed) |
| PERF-011 | gain 6–12 dB | simulation gives 9.5 dB |
| PH | RIAA accuracy, gain, noise, overload | RIAA inverse filter; MC with the real cartridge and transformer |
| SAFE-004 | DC fault and mute | inject DC with current limit; confirm relay opens within 10–25 ms; power-up mute 40 s |
| Cartridge loading | MM capacitance and MC load | use the cartridge's recommended values; measure response |
| Indicator | calibrate 6E5 against connector level | set trims to the target levels |

## 4. Acceptance
Each requirement is accepted only when its measured value, equipment and conditions are recorded in the repository. Failures return to the design book; the SPICE results in `SPICE_VERIFICATION_v1.0.md` are a prediction to compare against, not evidence.
