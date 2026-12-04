# G2 — ECC99 Phono Final-Follower Power-Budget Impact

**Revision:** 0.1  
**Recorded:** 2026-11-30T23:59:50+02:00 (Europe/Vilnius)  
**Status:** Conditional nominal load calculation for exploratory candidate  
**Gate:** G2 PHONO / G5 PSU — OPEN

## 1. Objective

Reconcile the exploratory one-ECC99-per-channel, both-sections-paralleled Q4 candidate with the existing phono and system B+/heater budgets. The current G5 estimates still use the rejected ECC83S Q4 load and therefore understate the new candidate's nominal power demand.

## 2. PHONO B+ branch currents

Existing candidate stage currents:
- E88CC Q1 input gain: 1.6313 mA/channel, 250 V domain.
- E88CC Q2 RIAA follower: 12.0068 mA/channel, 180 V domain.
- ECC83S Q3 post-RIAA gain: 0.6997 mA/channel, 250 V domain.
- Rejected ECC83S Q4 final follower: 2.0091 mA/channel, 250 V domain.

Exploratory ECC99 Q4 candidate:
- 2.3743 mA/section × 2 parallel sections = 4.7487 mA/channel.
- Stereo Q4 current = 9.4973 mA.

Updated PHONO current:
| Rail | Included stages | Stereo current | Nominal DC power |
|---|---|---:|---:|
| 250 V | Q1 E88CC + Q3 ECC83S + Q4 ECC99 pair | 14.1592 mA | 3.5398 W |
| 180 V | Q2 E88CC followers | 24.0137 mA | 4.3225 W |
| **Total** | — | **38.1729 mA** (mixed rails) | **7.8623 W** |

The 250 V current increases by 5.4792 mA stereo compared with the former ECC83S Q4 point. PHONO DC power increases by approximately 1.3698 W. Do not multiply the mixed-rail current by a single voltage; power is summed by rail.

## 3. Heater impact

The candidate phono complement becomes:
- 2 × E88CC: 0.60 A at 6.3 V.
- 2 × ECC83S: 0.60 A at 6.3 V.
- 2 × ECC99 (one per channel): 1.60 A at 6.3 V.

Total PHONO heater load = 2.80 A × 6.3 V = **17.64 VA**, versus the former 7.56 VA. Increment = **10.08 VA**.

The ECC99 heater current is from the official JJ datasheet: 0.8 A at 6.3 V per tube. The two sections in each ECC99 are paralleled electrically but share the same heater; do not double the heater current per ECC99.

## 4. System B+ envelope update

The previous G5 system candidate was 203.404–222.904 mA DC, split:
- 250 V rail: 96.590–96.690 mA.
- 180 V rail: 106.814–126.214 mA.

Replacing the former stereo ECC83S Q4 current (4.0181 mA) with the ECC99 pair current (9.4973 mA) adds 5.4792 mA to the 250 V rail:

| Candidate rail | Updated current | Updated nominal DC power |
|---|---:|---:|
| 250 V | 102.069–102.169 mA | 25.517–25.542 W |
| 180 V | 106.814–126.214 mA | 19.227–22.719 W |
| **Total** | **208.883–228.383 mA** | **44.744–48.261 W** |

The upper DC current is 21.617 mA below the cited 250 mA GZ34S capacitor-input examples. This is not a design margin: rectifier RMS/peak current, transformer regulation, first-capacitor charging, high mains, startup, temperature and tube spread remain unresolved. The optional 0D3/VR150 branch would raise the prior upper case by the same 5.479 mA to approximately 258.27 mA and remains excluded.

## 5. System heater envelope update

The previous audio/indicator heater subtotal was 40.32 VA. Adding two ECC99 phono followers gives:

- Updated audio/indicator subtotal: **50.40 VA**.
- With separate EZ81 6.3 V / 1.0 A rectifier heater: **56.70 VA**.
- With separate GZ34S 5 V / 1.9 A rectifier heater: **59.90 VA**.

These are nominal heater voltage × current sums, not transformer ratings. Winding partition, RMS current, heater voltage under load, regulation, temperature rise, startup and margin are not established.

## 6. Engineering disposition

Carry the revised 38.17 mA PHONO mixed-rail current, 7.86 W nominal PHONO DC power and 17.64 VA PHONO heater load as the conditional ECC99 candidate budget. Update the system planning envelope to 208.88–228.38 mA B+ DC and 50.40 VA audio/indicator heater load, excluding rectifier heater.

Do not size or select a transformer, rectifier, winding, reservoir capacitor or filter from these DC sums. The ECC99 Q4 point remains unvalidated against manufacturer curves and may change materially.

## 7. Sources and limitations

- ECC99 candidate Q-point: docs/G2_ECC99_PARALLEL_PHONO_FOLLOWER_CANDIDATE_SCREEN_REV0_1.md.
- Existing PHONO currents: docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md.
- Existing system B+ and heater envelopes: docs/G5_B_PLUS_RECTIFIER_COMPARISON.md and docs/G5_HEATER_SUPPLY_ANALYSIS.md.
- JJ ECC99 datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc99.pdf.

No transformer RMS-current calculation, rectifier simulation, SPICE simulation, physical measurement or safety review is claimed.
