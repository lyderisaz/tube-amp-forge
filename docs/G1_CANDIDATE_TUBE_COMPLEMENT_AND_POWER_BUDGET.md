# G1 Candidate Tube Complement and Preliminary Power Envelope

**Revision:** 1.3  
**Status:** Updated candidate complement reflecting D-022/D-025/D-026; operating points, rail assumptions and PSU choices remain provisional  
**Gate:** G1 system architecture / G5 power sizing dependency  
**Date:** 2026-11-30T18:32:09+02:00 (revision 1.3)

## 1. Objective

Develop a coherent candidate tube-function allocation and preliminary heater/B+ load envelope so the system architecture and rectifier shortlist can be evaluated quantitatively. This is not a circuit design, BOM or approved tube selection.

## 2. Candidate system architecture used for this estimate

This candidate combines the current preliminary recommendations:
- MM phono: E88CC input gain triode, second E88CC triode as low-impedance N1 RIAA cathode follower, ECC83S post-RIAA gain triode and second ECC83S triode as final phono cathode follower.
- Volume: 50 kΩ matched T-pad relay ladder, terminated by a dedicated tube buffer before the passive tone network.
- MC phono: one dual-ratio 1:16 / 1:32 SUT per channel feeding the MM/RIAA stage (G2 proposal).
- LINE/tone: common volume control and passive tone network followed by the D-026 candidate: two ECC83S common-cathode gain stages plus ECC83S cathode follower inside global negative feedback. DIRECT uses a matched reference pad proposal; exact tone/DIRECT transfer remains open.
- RCA: dedicated single-ended tube output buffer.
- XLR: active ECC88 differential pair plus two tube cathode-follower output legs per channel; LL1970 remains a fallback comparison, not the leading architecture.
- Two 6E5 indicators, one per channel.
- One tube rectifier for B+, with separate filtered phono, line/output and indicator branches as the starting PSU architecture.

All of the above are proposals from preliminary engineering notes, not approved decisions.

## 3. Candidate tube allocation

| Function | Candidate tube | Quantity | Candidate use |
|---|---|---:|---|
| MM input gain and RIAA driver | JJ E88CC | 2 | One dual-triode per channel; first triode is the common-cathode MM input gain stage, second is the low-impedance N1 RIAA cathode follower |
| MM post-RIAA gain and output buffer | JJ ECC83S | 2 | One dual-triode per channel; first triode is the post-RIAA gain stage, second is the final phono cathode follower |
| Volume-control output buffer | JJ E88CC | 2 | One tube per channel; 50 kΩ attenuator termination and low-impedance drive to passive tone network |
| Line/tone gain recovery | JJ ECC83S | 4 | Two tubes per channel: one dual-triode supplies two common-cathode gain stages; the second supplies an ECC83S cathode follower. All three stages are inside global feedback (D-026). |
| RCA output buffer | JJ ECC99 | 2 | One tube per channel; single-ended tube buffer |
| XLR active differential driver | JJ E88CC | 4 | Two tubes per channel: differential pair plus two cathode-follower output legs; active tube-only balanced output candidate |
| Level indicators | RCA 6E5 | 2 | One per channel |
| B+ rectifier | JJ EZ81 or GZ34S | 1 | EZ81 lower-current candidate; GZ34S higher-current alternative |
| Optional 6E5 target regulator | 0D3 / VR150 | 1 | Cold-cathode 150 V regulator; no heater; optional depending on main B+ range |
| MC step-up | Lundahl LL1941 | 2 | One transformer per channel; 1:16 / 1:32 ratio selection |
| XLR output transformer | Lundahl LL1970 | 2 | One transformer per channel; push-pull ECC88 drive |

This allocation does not include a separate active MC head amplifier, separate phono rectifier or standby tube; any additional gain/buffer section would increase the tube and power budget. The current audio/indicator complement is 18 tubes; one rectifier gives 19 glass devices. The optional 0D3 regulator is not included.

## 4. Heater current budget

Manufacturer datasheet heater ratings used:
- JJ ECC83S: 6.3 V, 0.30 A per tube.
- JJ E88CC: 6.3 V, 0.30 A per tube.
- JJ ECC99: 6.3 V, 0.80 A per tube.
- RCA 6E5: 6.3 V, 0.30 A per tube.
- JJ EZ81: 6.3 V, 1.00 A per tube.

| Tube family | Qty | Heater current each | Total heater current | Nominal heater VA |
|---|---:|---:|---:|---:|
| ECC83S | 6 | 0.30 A | 1.80 A | 11.34 VA |
| E88CC | 8 | 0.30 A | 2.40 A | 15.12 VA |
| ECC99 | 2 | 0.80 A | 1.60 A | 10.08 VA |
| 6E5 | 2 | 0.30 A | 0.60 A | 3.78 VA |
| **Audio + indicators subtotal** | **18** | — | **6.40 A** | **40.32 VA** |
| EZ81 rectifier | 1 | 1.00 A | 1.00 A | 6.30 VA |
| **Total with EZ81 heater** | **19** | — | **7.40 A aggregate on separate same-voltage windings** | **46.62 VA** |

This is a nominal heater load sum only. It is not a transformer rating. Winding partition and heater reference are not selected:
- EZ81 requires a separate heater winding because its cathode is at B+ potential; do not casually share its heater with low-voltage audio heaters.
- E88CC buffer cathode elevation and heater-cathode limits may require a dedicated elevated heater reference/winding.
- ECC99 output follower heater-cathode limits must be checked at the actual cathode DC voltage.
- 6E5 heater reference must keep its heater-cathode potential within the selected tube datasheet limit (90 V maximum in the cited 1944 RCA data).
- AC versus DC heating and heater elevation remain open; see G5 heater analysis to follow.

## 5. Illustrative B+ current envelope

The following currents are explicit design assumptions for load-envelope screening, not selected operating points. They must be replaced by tube load-line calculations and actual circuits.

| Function | Assumed current basis | Stereo B+ current |
|---|---|---:|
| ECC83S MM post-RIAA stage | 2 tubes × (0.702 + 2.009) mA | 5.422 mA |
| D-026 ECC83S line stage | 4 gain triodes × 0.77408 mA + 2 followers × 2.00907 mA | 7.114 mA |
| E88CC MM input/RIAA stages | 2 tubes × (1.647 mA input triode + 12.007 mA follower) | 27.31 mA |
| E88CC volume buffers | 2 tubes × 1 active section × 8–12 mA | 16–24 mA |
| ECC99 RCA output stage | 2 tubes × 2 parallel sections × 17.85 mA/section | 71.38 mA |
| Active E88CC XLR differential + followers | 4 tubes; model gives 66.8–78.2 mA over the modelled 5 V signal swing | 66.8–78.2 mA |
| 6E5 target + triode plates | 2 tubes, conservative published typical planning case | 9.38–9.48 mA |
| **Updated preliminary total including D-026** | — | **203.404–222.904 mA** |

The conditional current/power schedule including D-026 is: **250 V domain: 96.590–96.690 mA (24.148–24.173 W); 180 V domain: 106.814–126.214 mA (19.227–22.719 W)**. Total mixed-rail current is **203.404–222.904 mA**, and nominal tube-load B+ DC power is **43.374–46.891 W**, calculated as the sum of each rail's voltage × current. The 250 V domain carries MM input gain, MM post-RIAA, D-025 RCA, D-026 line stage and 6E5 planning loads. The 180 V domain carries MM RIAA followers, volume buffers and D-022 active ECC88 XLR. The 250 V / 180 V assignments remain provisional; no 270 V-centre-tap LL1970 driver domain is included in the current active-XLR candidate. These are DC load sums, not transformer VA or rectifier input power; PSU losses, regulator losses, winding RMS currents and all margins remain uncalculated.

### Rectifier screening implication

JJ's EZ81 datasheet gives capacitor-input examples of:
- 160 mA DC at 2×250 V AC, 50 µF reservoir, 2×150 Ω effective series resistance, 245 V DC output;
- 150 mA at 2×350 V AC, 50 µF, 2×230 Ω, 352 V DC.

The current 203.404–222.904 mA screening load is above the cited EZ81 capacitor-input examples; EZ81 is not supported. The upper current case is 27.096 mA below the cited 250 mA GZ34S example, before mains tolerance, tube variation, startup, transformer regulation, reservoir-capacitor and peak-current constraints. GZ34S remains the leading rectifier candidate only; no operating point, transformer or filter is selected. The selected transformer voltage, winding resistance, first capacitor, effective series resistance, mains frequency, load regulation and no-load B+ must be checked. The target supply for the 6E5s must not exceed the actual tube's maximum rating under high-mains/no-load conditions.

The GZ34S remains the alternative if the final operating points raise total B+ current or if the required rail voltage/filter topology cannot be supported by the EZ81 within its datasheet conditions.

## 6. Operating-point constraints that can change the estimate

1. **ECC83S:** the typical 1.2 mA point is a gain-stage reference only. Gain, noise, plate voltage, plate resistor and RIAA loading must be calculated.
2. **E88CC:** 15 mA at 90 V is the datasheet typical point, but it is not automatically suitable for a cathode follower at a high B+ rail. Plate dissipation is limited to 1.5 W per triode, cathode current to 20 mA and heater-cathode voltage is polarity-dependent (120 V / 60 V in the JJ data). The MM E88CC candidate uses approximately 1.65 mA in its input-gain triode and 12.01 mA in its RIAA follower; the 8–12 mA volume-buffer current remains an exploratory assumption for one active section per tube. The 5–13 mA/section XLR driver range is also exploratory. For the E88CC XLR driver, the actual anode-to-cathode voltage must be kept within its 220 V limit and plate dissipation within 1.5 W; at 7 mA, anode-to-cathode voltage must be no more than about 214 V to stay below 1.5 W.
3. **ECC99:** typical 150 V / 18 mA / 9.5 mA/V, with 3.5 W plate dissipation per triode and 200 V heater-cathode limit. A 150 V anode-to-cathode drop at 18 mA corresponds to 2.7 W, below the 3.5 W limit; actual follower bias and dissipation must be calculated from the final circuit.
4. **6E5:** target current differs among RCA data revisions; 4.5 mA per tube is a conservative published typical planning value, not a guaranteed maximum.
5. **Output mode:** both RCA and XLR output stages are assumed to remain powered even though only one output mode is selected. This avoids warm-up delay and mode-dependent tube aging; if a power-down scheme is later considered, startup and mute behavior must be reviewed.
6. **No load margin has been added.** Tube variation, ageing, mains tolerance, component tolerances and startup current are not included in the B+ range.

## 7. Preliminary architecture recommendation

Carry this candidate complement forward for detailed circuit analysis because it is internally coherent with:
- tube-only active audio output stages;
- a dedicated RCA tube buffer;
- a true-balanced XLR transformer secondary driven by a tube push-pull stage;
- an E88CC MM input stage and low-impedance N1 RIAA driver, followed by ECC83S gain and output buffering;
- SUT-based MC gain;
- two 6E5 channel indicators;
- a single tube B+ rectifier and separate downstream filter branches.

The current D-026 complement gives **40.32 VA** nominal audio/indicator heater load, **46.62 VA** including an EZ81 heater or **49.82 VA** including a separate GZ34S heater. The B+ screening current is 203.404–222.904 mA and nominal rail DC power is 43.374–46.891 W, excluding PSU losses and all design margins. The GZ34S is the leading rectifier candidate for further G5 analysis; the cited 250 mA examples do not by themselves prove adequate margin. The optional 0D3/VR150 regulator is excluded from the baseline because its estimated branch current could raise the system load beyond the cited GZ34S examples.

**Do not freeze this tube complement.** D-026 is an engineering-selected line-stage candidate, not a verified circuit. The active XLR feedback network, exact tone/DIRECT network, all rail voltages, heater references, rectifier/filter/transformer design and qualified safety review remain open.

## 8. Required next calculations

- Calculate tube load lines and dissipation for every triode section.
- Verify E88CC/ECC99 heater-cathode potentials and separate heater references.
- Calculate the actual gain and headroom of MM/RIAA, line/tone and output stages.
- Reconcile output transformer drive requirements with ECC88/ECC99 operating limits.
- Calculate target supply regulation and maximum 6E5 target voltage at no load/high mains.
- Complete D-026 feedback-loop AC/stability analysis and validate ECC83S model trajectories against JJ curves.
- Recalculate full B+ load with tolerance, startup and actual transformer/rectifier waveforms.
- Complete exact tone/DIRECT loaded transfer and source-by-source gain/headroom.
- Calculate heater winding partition, RMS current, voltage regulation and transformer temperature.
- Compare EZ81 and GZ34 rectifier/filter conditions using the actual transformer secondary and first capacitor.
- Calculate transformer VA from rectifier waveform and winding RMS current, not from DC output current alone.

A preliminary MM phono LTspice-compatible netlist exists, but no LTspice/SPICE simulation, complete system schematic, physical measurement or qualified safety review has been completed.

## 9. Sources

- JJ ECC83S datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc83s.pdf
- JJ E88CC datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf
- JJ ECC99 datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc99.pdf
- JJ EZ81 datasheet: https://www.jj-electronic.com/images/stories/product/rectifying_tubes/pdf/ez81.pdf
- JJ rectifier family datasheets: https://www.jj-electronic.com/en/rectifying-tubes
- RCA 6E5 sheet, 1944: https://rtellason.com/tubedata/6E5.PDF
- RCA RC-17 (1954) 6E5 data: https://www.scribd.com/document/1036578977/RCA-Receiving-Tube-Manual-RC-17-1954
- Lundahl LL1941 MC input transformer: https://www.lundahltransformers.com/wp-content/uploads/datasheets/1941.pdf
- Lundahl LL1970 tube line-output transformer: https://www.lundahltransformers.com/wp-content/uploads/datasheets/1970.pdf

**Evidence classification:** Heater figures and tube limits are sourced manufacturer data. Heater totals, B+ currents and DC power are analytical calculations from explicitly stated assumptions. Candidate topology and operating currents are engineering proposals only.




**Revision 1.0 clarification (2026-11-30T01:04:07+02:00; Git commit timestamp):** Clarified that the MM E88CC input-gain triodes and RIAA cathode followers use separate candidate rails (250 V and 180 V respectively). The 27.31 mA stereo E88CC MM current must be split by function for rail-by-rail DC power calculations.


## 9. Updated current envelope after D-022 and D-025 — 2026-11-30T10:59:52+02:00

The previous 119.8–159.9 mA envelope is superseded for the current preferred architecture because it assumed a 36 mA stereo single-section ECC99 RCA buffer and a 20–52 mA transformer-driven E88CC XLR stage.

The current working output architecture is:
- RCA: D-025 parallel-section ECC99 follower, 71.38 mA stereo nominal.
- XLR: active ECC88 differential pair plus two output followers per channel, 72.52 mA nominal stereo; the existing nonlinear screen gives 66.8–78.2 mA across the modelled 5 V output swing.

Using the remaining previously budgeted branches (ECC83S MM+line 11.10 mA; E88CC MM 27.31 mA; E88CC volume buffers 16–24 mA; 6E5 loads 9.38–9.48 mA), the revised screening total is:

\[
I_{B+,total}=201.97\text{ to }221.47\,mA
\]

At nominal XLR current 72.52 mA, the range is approximately 207.69–215.79 mA, depending on the volume-buffer and 6E5 assumptions. These are DC branch-current sums, not rectifier RMS current or transformer VA.

The heater budget is now 16 audio/indicator tubes plus one rectifier (17 glass devices total): 36.54 VA for audio/indicators, 42.84 VA total with EZ81, or 46.04 VA total with GZ34S. The rectifier heater winding remains separate.

**Rectifier consequence:** EZ81 capacitor-input examples at 150–160 mA are insufficient for this preferred architecture. GZ34S is the only current leading candidate, with 250 mA datasheet examples under specific 2×300/400 V AC, 60 µF and effective-series-resistance conditions. The 221.47 mA upper screening current is below 250 mA but leaves only 28.53 mA (11.4%) before considering tolerance, mains, ageing, startup, transformer regulation and rectifier peak-current constraints. The 2×500 V / 200 mA example would not support the upper current. Therefore no rectifier operating point or transformer is approved/selected yet.

**Optional 0D3/VR150:** Do not carry this regulator as part of the baseline candidate at this stage. Replacing the 9.38–9.48 mA unregulated 6E5 load with the previously screened 16.19–39.37 mA regulator branch would raise the total envelope to approximately 208.78–251.36 mA. The upper estimate exceeds the 250 mA GZ34S examples and has no design margin. Reconsider only after the actual indicator load and B+ branch are finalized.

The current line-stage tube count remains provisional: D-023 rejected the present ECC83S circuit topology, not the ECC83S tube type. The replacement line-stage circuit must be recalculated before the tube complement or total current is frozen.


## 10. D-026 current complement and load-budget supersession — 2026-11-30T18:27:22+02:00

D-026 supersedes the earlier two-ECC83S line-stage tube allocation. The current line-stage candidate uses four ECC83S tubes per stereo pair: two dual-triode tubes for the two gain stages (one tube per channel) and two dual-triode tubes for the output followers (one tube per channel, with one unused triode section per tube requiring defined termination). Together with the two ECC83S MM post-RIAA tubes, this gives **six ECC83S total**. The complete audio/indicator complement is **six ECC83S, eight E88CC, two ECC99 and two 6E5 = 18 tubes**.

The D-026 line-stage B+ load is 7.114 mA stereo on the provisional 250 V domain (3.096 mA for four gain triodes plus 4.018 mA for two followers), and its heater load is 7.56 VA. Including D-026, the current conditional rail budget is 250 V: 96.590–96.690 mA / 24.148–24.173 W; 180 V: 106.814–126.214 mA / 19.227–22.719 W. Total is 203.404–222.904 mA mixed-rail current and 43.374–46.891 W nominal B+ DC power. The audio/indicator heater load is 40.32 VA; separate rectifier heater totals are 46.62 VA (EZ81) or 49.82 VA (GZ34S).

This supersedes the earlier 16-tube / 36.54 VA complement and 201.97–221.47 mA current envelope. It remains a conditional candidate budget, not a transformer rating. No winding RMS current, rectifier waveform, startup, mains tolerance, tube variation, PSU losses, thermal margin or safety review is included.

D-026 is engineering-selected under delegated authority for further analysis, not a frozen or user-approved circuit. G1 remains OPEN.


## G2 PHONO final-follower candidate tube-complement update — 2026-11-30T23:59:55+02:00

The exploratory G2 redesign adds one JJ ECC99 per channel for the phono final cathode follower, with both triode sections paralleled. This is additional to the two ECC99 tubes already allocated to the RCA output stage. The candidate system tube complement therefore increases from two to four ECC99 tubes, adding 10.08 VA of nominal 6.3 V heater load for the stereo PHONO pair.

The phono stage's nominal B+ load becomes 14.1592 mA at 250 V and 24.0137 mA at 180 V (38.1729 mA mixed-rail total), subject to the exploratory ECC99 Q-point. See docs/archive/G2_ECC99_PHONO_FOLLOWER_POWER_IMPACT_REV0_1.md.

This is a candidate complement update only. The ECC99 Q-point is not validated against manufacturer curves; no tube count, operating point, heater winding or B+ architecture is approved by this note. G2/G5 remain open.


## ECC99 PHONO follower bias-sweep correction — 2026-11-30T23:59:58+02:00

The exploratory PHONO ECC99 Q4 bias target is now −7.5 V rather than the initial −7.0 V. The modelled stereo Q4 B+ current is 5.00496 mA, and the PHONO rail loads are 9.66683 mA at 250 V and 24.01368 mA at 180 V. The two additional ECC99 envelopes and 10.08 VA heater addition are unchanged. See docs/G2_ECC99_PHONO_FOLLOWER_POWER_IMPACT_REV0_2.md. This remains an unapproved, curve-unvalidated proposal.
