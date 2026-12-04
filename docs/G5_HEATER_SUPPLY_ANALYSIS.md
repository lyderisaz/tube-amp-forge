# G5 Heater Supply and Reference — Preliminary Architecture

**Revision:** 0.4  
**Status:** Preliminary engineering proposal; no heater topology approved  
**Gate:** G5 power supply  
**Date:** 2026-11-30T18:27:22+02:00 (revision 0.4)

## 1. Objective and affected requirements

Compare AC and DC heater supplies, define heater-domain partitioning, and identify heater-to-cathode voltage constraints for the candidate tube complement.

Affected requirements: PSU-002, EMC-001, SAFE-002/003, SYS-002 and IND-001.

## 2. Candidate tube complement and heater load

Using the provisional tube allocation in docs/G1_CANDIDATE_TUBE_COMPLEMENT_AND_POWER_BUDGET.md:

| Domain/function | Tube family and quantity | Heater requirement |
|---|---|---:|
| MM phono gain | 2 × ECC83S | 0.60 A at 6.3 V |
| Phono buffers | 2 × E88CC | 0.60 A at 6.3 V |
| Line/tone gain | 2 × ECC83S | 0.60 A at 6.3 V |
| Volume-control buffers | 2 × E88CC | 0.60 A at 6.3 V |
| RCA output | 2 × ECC99 | 1.60 A at 6.3 V |
| XLR driver | 2 × E88CC | 0.60 A at 6.3 V |
| Indicators | 2 × 6E5 | 0.60 A at 6.3 V |
| B+ rectifier | 1 × EZ81 | 1.00 A at 6.3 V, separate isolated winding |

Audio and indicator heater subtotal: **5.20 A at 6.3 V (32.76 VA)**. EZ81 rectifier heater: **1.00 A at 6.3 V (6.30 VA)** on a separate winding. Total nominal heater load is **39.06 VA**, before winding partition, regulation, temperature rise, startup and design margin.

The sum is not a transformer rating. Winding currents and VA must be calculated from actual AC/DC heater topology and manufacturer transformer conditions.

## 3. Heater-to-cathode constraints

Relevant JJ data:
- ECC83S: heater 6.3/12.6 V; heater current 0.30/0.15 A; heater-cathode maximum 100 V.
- E88CC: heater 6.3 V, 0.30 A; heater-cathode limits are polarity-dependent (120 V one polarity, 60 V the other).
- ECC99: heater 6.3/12.6 V, 0.80/0.40 A; heater-cathode limit 200 V.
- EZ81: heater 6.3 V, 1.0 A; heater-cathode rating 500 V.
- RCA 6E5: heater 6.3 V, 0.30 A; 1944 RCA data lists 90 V maximum DC heater-cathode potential.

The final circuit must calculate the maximum instantaneous heater-to-cathode voltage for each tube, including heater waveform, DC elevation, warm-up, startup and fault conditions. Do not assume one common heater reference is safe for every tube.

## 4. Option A — AC heater supply with balanced reference/elevation

### Advantages
- Simple, low component count and no heater rectifier/regulator switching noise.
- Transformer secondary can directly supply tube heaters.
- Balanced/twisted wiring and a defined center reference can reduce hum pickup.
- Can be robust and easy to service.

### Disadvantages
- Residual 50/60 Hz magnetic/electric coupling may be unacceptable in the first MM/MC gain stage.
- Heater wiring layout and return-current routing are critical.
- Heater elevation may require a separate reference network or winding arrangement.
- Cathode followers at elevated DC potentials may require separate heater windings/references.

### Required controls
- Twist each heater pair and route it away from high-impedance grid wiring.
- Use a real center tap or a properly designed artificial center reference.
- Reference/elevate the winding only after checking every connected tube's H-K limits and polarity.
- Do not use the audio signal ground as a heater-current return.
- Keep rectifier heater wiring physically separate from phono input and signal wiring.

## 5. Option B — DC heater supply

### Advantages
- Can reduce 50/60 Hz heater-related hum in very sensitive input stages.
- Allows a defined DC reference/elevation for selected tube groups.
- May be useful for the first MM/MC voltage-gain stage if AC hum margin is insufficient.

### Disadvantages
- Requires rectifier, reservoir capacitors, filtering/regulation and additional thermal design.
- Capacitor-input rectification creates high-current charging pulses and magnetic/electric noise.
- Regulator noise and switching transients can couple into the phono stage.
- DC supply must still be isolated and referenced correctly for heater-cathode limits.
- Additional heat and component failure modes.

### Required controls
- Use a dedicated transformer secondary for the DC heater supply.
- Calculate ripple, regulator dissipation, startup current, transformer RMS current and minimum voltage under low mains/maximum load.
- Keep bridge/charging loop physically separated from the phono input.
- Verify DC heater voltage at the tube pins under warm-up and steady-state load.
- Check regulator startup/overshoot and short-circuit failure behavior.

## 6. Preliminary heater-domain partition

Carry the following partition for detailed design:

1. **Phono input domain:** ECC83S MM gain tubes and E88CC phono buffers. Evaluate a separate low-noise DC heater supply for the first gain-stage heaters; compare against balanced AC before committing. The phono buffer heater reference may need elevation, depending on its final topology.
2. **Line/tone domain:** ECC83S line/tone gain tubes and E88CC volume-control buffers. Balanced AC is the leading starting point unless hum analysis shows a need for DC; the buffer heater reference must respect its actual cathode voltage.
3. **Output domain:** ECC99 RCA buffers and E88CC XLR driver. Use a separate winding or windings with heater reference/elevation chosen from the actual cathode DC voltages. Do not connect this domain to the phono heater reference by assumption.
4. **Indicator domain:** two 6E5 heaters on a separate 6.3 V winding or separately referenced branch, with the heater reference chosen to satisfy the 6E5 H-K limit and avoid coupling detector noise into audio.
5. **Rectifier domain:** EZ81 heater on its own isolated 6.3 V / 1 A winding, because its cathode operates at B+ potential. The winding insulation and reference must be designed for that working voltage and applicable standards.

The above is a partitioning proposal, not a winding schedule. A single secondary may be split into independently referenced sections only if the insulation and common-mode requirements permit it.

## 7. Preliminary recommendation

Start with **balanced AC heating for line/tone and output stages**, a **separate heater domain for the two 6E5 indicators**, and a **dedicated isolated EZ81 heater winding**. For the first phono gain stages, compare balanced AC against filtered/regulated DC using actual noise calculations and prototype hum measurements; do not assume DC is automatically quieter.

Any elevated heater reference must be calculated from the final cathode DC voltages and the exact tube polarity limits. The phono buffer and RCA output follower may require a separate elevated heater domain. The XLR driver reference depends on the selected transformer/driver circuit.

No AC/DC heater choice is approved by this note.

## 8. Required calculations and verification

1. Confirm exact tube complement and datasheet revisions.
2. Calculate each heater current and partition into windings.
3. Calculate transformer secondary RMS current for AC heaters and rectifier/regulator input waveforms for DC heaters.
4. Calculate heater voltage at the tube pins under low/high mains, cold start and full warm load.
5. Calculate heater-to-cathode voltage for every tube in normal operation, startup, shutdown and relevant single faults.
6. Calculate heater ripple and coupling into the first phono stage.
7. Calculate DC regulator dissipation, ripple rejection, noise, startup and fault behavior if DC is used.
8. Verify heater routing, twisting, shielding, return paths and physical separation.
9. Measure residual hum/noise at the phono output with representative cartridge/source impedance and input shorted.
10. Verify thermal rise of transformer windings, regulators, resistors and nearby components.

No SPICE simulation, physical measurement or safety review has been performed.

## 9. Sources

- JJ ECC83S datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc83s.pdf
- JJ E88CC datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf
- JJ ECC99 datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc99.pdf
- JJ EZ81 datasheet: https://www.jj-electronic.com/images/stories/product/rectifying_tubes/pdf/ez81.pdf
- RCA 6E5 sheet, 1944: https://rtellason.com/tubedata/6E5.PDF

**Evidence classification:** Heater currents and H-K limits are sourced manufacturer data. Domain partition and AC/DC recommendation are engineering judgment. No winding design, simulation or measurement is complete.


## 10. Rectifier heater alternative

The heater budget in Sections 2 and 6 uses the JJ EZ81: a separate isolated 6.3 V / 1.0 A winding (6.3 VA). With the updated line-volume buffer complement, the total nominal heater load is approximately 39.06 VA. If the GZ34S is selected instead, its heater is 5.0 V / 1.9 A (9.5 VA) and requires a separate 5 V winding; the corresponding total becomes approximately 42.26 VA.

The 5 V GZ34 winding must not be shared with 6.3 V audio heaters. Rectifier heater winding isolation, regulation, startup and thermal design remain separate from the audio heater domains.


## 11. XLR architecture-dependent heater-load correction — 2026-11-30T10:45:52+02:00

The 0.60 A XLR heater allocation in Section 2 corresponds to the **LL1970 transformer candidate**, which uses one E88CC per channel (two tubes stereo). It must not be used for the active ECC88 differential candidate.

The active candidate uses, per channel:
- one E88CC dual triode as the differential voltage pair;
- one E88CC dual triode as the two cathode-follower output legs.

Therefore the active candidate requires four E88CC tubes stereo, not two.

| XLR architecture | E88CC quantity stereo | Heater current at 6.3 V | Heater power |
|---|---:|---:|---:|
| LL1970 transformer-balanced | 2 | 0.60 A | 3.78 VA |
| Active ECC88 differential + two followers | 4 | 1.20 A | 7.56 VA |
| Active-stage increment | +2 | +0.60 A | +3.78 VA |

Revised total nominal heater budgets:

| Rectifier heater option | LL1970 XLR candidate | Active ECC88 XLR candidate |
|---|---:|---:|
| EZ81, separate 6.3 V / 1.0 A winding | 39.06 VA | 42.84 VA |
| GZ34S, separate 5 V / 1.9 A winding | 42.26 VA | 46.04 VA |

The active-stage total is calculated as the existing 32.76 VA audio/indicator subtotal plus 3.78 VA additional XLR heater load, then plus the rectifier heater load. These are nominal heater loads only. They are not transformer ratings and include no winding regulation, temperature-rise, startup, tolerance or design margin.

### 11.1 Candidate winding-group current envelope

For planning only, retaining the existing functional partition:

| Winding group | LL1970 XLR option | Active ECC88 XLR option |
|---|---:|---:|
| MM phono gain + phono buffers (2 ECC83S + 2 E88CC) | 1.20 A at 6.3 V | 1.20 A at 6.3 V |
| Line/tone + volume buffers (2 ECC83S + 2 E88CC) | 1.20 A at 6.3 V | 1.20 A at 6.3 V |
| RCA output (2 ECC99) | 1.60 A at 6.3 V | 1.60 A at 6.3 V |
| XLR output | 0.60 A at 6.3 V | 1.20 A at 6.3 V |
| Indicators (2 × 6E5) | 0.60 A at 6.3 V | 0.60 A at 6.3 V |
| Rectifier | EZ81: 1.00 A at 6.3 V, or GZ34S: 1.90 A at 5 V | Same |

This table identifies load groups; it does not prescribe that every group must have a separate transformer winding. Winding sharing is permitted only after heater-reference common-mode voltage, isolation, hum coupling, return currents and applicable insulation requirements are evaluated. The EZ81/GZ34S heater remains a separate isolated winding because its cathode is at B+ potential.

**Engineering disposition:** the transformer-balanced and active XLR options have different heater VA and winding-current consequences. The G1/G4 output-stage comparison must carry the correct alternative into G5 power calculations. No XLR topology, rectifier, winding partition or transformer is selected. No transformer VA rating, winding regulation, heater ripple or thermal result is established by this arithmetic.


## 12. Heater-load update after D-026 — 2026-11-30T18:27:22+02:00

D-026 uses four ECC83S tubes stereo in the line stage: one dual-triode per channel for the two gain stages, and one dual-triode per channel for the cathode follower (one unused triode section per follower tube requires defined termination). Together with the two ECC83S MM post-RIAA tubes, the current ECC83S quantity is six.

The current audio/indicator heater complement is:

| Tube family / function | Quantity | Heater current per tube | Total current | Nominal VA |
|---|---:|---:|---:|---:|
| ECC83S: MM post-RIAA + D-026 line stage | 6 | 0.30 A at 6.3 V | 1.80 A | 11.34 VA |
| E88CC: MM, volume and active XLR | 8 | 0.30 A at 6.3 V | 2.40 A | 15.12 VA |
| ECC99: RCA output | 2 | 0.80 A at 6.3 V | 1.60 A | 10.08 VA |
| 6E5 indicators | 2 | 0.30 A at 6.3 V | 0.60 A | 3.78 VA |
| **Audio + indicator total** | **18** | — | **6.40 A at 6.3 V** | **40.32 VA** |

Rectifier alternatives remain separate:
- EZ81: 6.3 V / 1.0 A = 6.30 VA; combined nominal heater sum **46.62 VA**.
- GZ34S: 5.0 V / 1.9 A = 9.50 VA; combined nominal heater sum **49.82 VA**.

These are datasheet-current × nominal-voltage sums only. The 5 V GZ34S winding must remain separate from 6.3 V audio heaters. No winding partition, heater-reference voltage, AC/DC choice, transformer regulation, RMS waveform, startup behavior, thermal margin or insulation design is established. The D-026 ECC83S follower heater-to-cathode stress and unused-triode termination must be checked in the complete schematic. G5 remains OPEN.


## G2 ECC99 PHONO follower heater update — 2026-11-30T23:59:50+02:00

The exploratory G2 final-follower candidate adds one ECC99 per channel. Each ECC99 heater is 6.3 V / 0.8 A, so the stereo phono addition is 10.08 VA. The PHONO heater subtotal rises from 7.56 VA to **17.64 VA**. The system audio/indicator heater subtotal rises from 40.32 VA to **50.40 VA**. With the separate rectifier heater, the nominal total is 56.70 VA (EZ81 option) or 59.90 VA (GZ34S option).

These are nominal V×I sums only, not transformer ratings. Heater winding RMS current, partition, regulation, temperature rise, startup, heater-to-cathode stress and safety remain open. See docs/archive/G2_ECC99_PHONO_FOLLOWER_POWER_IMPACT_REV0_1.md. The ECC99 Q4 candidate is not yet approved or curve-validated.


## ECC99 PHONO heater impact — unchanged by −7.5 V bias sweep — 2026-11-30T23:59:58+02:00

The −7.5 V bias sweep changes the ECC99 Q4 anode current but not the heater load. Retain the conditional 17.64 VA PHONO heater subtotal, 50.40 VA system audio/indicator heater subtotal, and 56.70 VA / 59.90 VA totals with the separate EZ81 / GZ34S heater respectively. These remain nominal V×I sums, not transformer ratings. The revised B+ values are in docs/G2_ECC99_PHONO_FOLLOWER_POWER_IMPACT_REV0_2.md.
