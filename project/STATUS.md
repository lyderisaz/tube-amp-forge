# Project Status

**Last updated:** 2026-12-02T01:42:17+02:00
**Overall phase:** PHONO engineering (G2; G1 PASSED)  
**Gate:** G0 PASSED — requirements baseline revision 0.4 approved 2026-11-29; G1 PASSED by D-027 on 2026-11-30; G2 OPEN  
**Hardware status:** Candidate circuit architectures, analytical network calculations and LTspice-compatible netlists are documented. No complete circuit design, LTspice/SPICE simulation, prototype, physical measurement or qualified safety review is claimed.

## Completed in repository baseline

- [x] Located original Lithuanian master prompt and Deep Research review.
- [x] Translated/reconciled the project specification into English working documents.
- [x] Separated confirmed requirements from research proposals and open decisions.
- [x] Established engineering rules, workflow, decision register and status tracking.
- [x] Created initial repository documentation.

## G0 — Requirements closure

- [x] User approved revised master prompt on 2026-11-29.
- [x] Captured output-stage constraints and interface intent in D-020.
- [x] User-approved line-stage numerical targets recorded in D-017.
- [x] Unified harmonic-THD method and separate THD+N characterization recorded in D-019.
- [x] Consolidated requirements into `docs/FINAL_REQUIREMENTS.md`.
- [x] Corrected G0 definition to match `docs/ARCHITECTURE_AND_WORKFLOW.md`: approved requirements matrix and measurement definitions.
- [x] Reconciled OUT-001 with PERF-007; historical ≤300 Ω target is superseded by ≤150 Ω from 20 Hz to 20 kHz.
- [x] Final consistency review of master prompt, requirements matrix, decisions and consolidated baseline (including dual 6E5 indicator and superseded output-impedance target).
- [x] User explicitly approved `docs/FINAL_REQUIREMENTS.md` revision 0.4 as the project requirements baseline on 2026-11-29 (approval time not recorded); approval recorded as D-021.

**Gate state: PASSED.** G0 consistency review was complete before approval. G0 closure is a requirements-governance milestone only; it does not mean circuit design, simulation, measurement, safety review or hardware construction has occurred.

## Downstream work (not G0 exit criteria)

- [x] G1: system block diagram, source/load interfaces, gain/power budget and approved system-architecture decisions. **PASSED 2026-11-30 by explicit user approval of `docs/G1_ARCHITECTURE_DECISION_PACKAGE.md` revision 0.1; recorded as D-027.** Current architecture is `docs/G1_SYSTEM_ARCHITECTURE.md` revision 0.35; consolidated G1 approval package is `docs/G1_ARCHITECTURE_DECISION_PACKAGE.md` revision 0.1; G1 remaining-work review is revision 0.9; source/gain budget is revision 0.18. The scope has been reconciled with `docs/ARCHITECTURE_AND_WORKFLOW.md`: exact tone synthesis is G3, detailed XLR design is G4, transformer/heater design is G5, safety review is G6, and integrated simulation/verification is G7/G8—not G1 exit blockers. The consolidated package now contains the block diagram/control states, interface schedule, conditional source-to-output gain budget, rail-separated B+/heater envelope, alternatives, risks and gate ownership. The cross-document audit and evidence mapping are recorded; the user explicitly approved the package on 2026-11-30 (D-027). D-022/D-025/D-026 remain engineering-selected candidates, not frozen circuits. No definitive connector gain is claimed while tone and XLR feedback transfers remain unresolved. Conditional system screening totals including D-026 are 203.404–222.904 mA B+ across 250 V / 180 V domains, 43.374–46.891 W nominal B+ DC load and 40.32 VA audio/indicator heaters; these are not transformer ratings. Full downstream design and verification remain mandatory.
- [ ] G1/G4: confirm whether 10 kΩ is the minimum operating load for both output types; define representative amplifier input/cable loads.
- [ ] G2: confirm MM connector/cable capacitance and MC loading/cartridge envelope; complete phono noise, overload/headroom and RIAA acceptance verification. A preliminary MM gain/operating-point candidate now exists.
- [ ] G2/G5: compare shared filtered phono supply branch against dedicated rectifier/transformer.
- [ ] G4: complete the selected D-022 active ECC88 XLR and D-025 parallel ECC99 RCA circuits; calculate feedback, impedance, balance/CMRR, THD, load stability and fault behavior. D-022's impedance values remain design targets only.
- [ ] G3: compare motorized potentiometer and relay-switched resistor attenuator; select exact line gain using system gain budget.
- [ ] G3: engineer dual 6E5 channel indicators (detector, calibration, response, loading/isolation and supply).
- [ ] G5: compare AC/DC heater supplies and complete B+ / heater calculations.
- [ ] G6: identify safety jurisdiction and complete qualified safety/EMC review before safety-critical design freeze.
- [ ] Verification planning: select analyzer and finalize detailed S/N, crosstalk, channel-balance and THD analyzer settings before physical acceptance testing.

## G1 architecture work log

**Gate result:** G1 PASSED at 2026-11-30T21:08:18+02:00 by explicit user approval of `docs/G1_ARCHITECTURE_DECISION_PACKAGE.md` revision 0.1. See D-027. Downstream implementation and verification gates remain open.


- [x] Maintained the system signal-routing architecture, interface schedule, sourced source/amplifier scenarios, conditional gain arithmetic and power-domain partitioning in `docs/G1_SYSTEM_ARCHITECTURE.md` revision 0.35; consolidated the G1 review in `docs/G1_ARCHITECTURE_DECISION_PACKAGE.md` revision 0.1.
- [x] Calculated the known dual-6E5 heater load (3.78 VA nominal) and typical indicator B+ load from RCA data; this is only a partial power budget.
- [x] Research representative source and power-amplifier interface envelopes; keep assumptions separate from requirements. Preliminary cases and gain calculations are in `docs/G1_SOURCE_AND_GAIN_BUDGET.md`.
- [x] Complete conditional source-to-output gain allocation for LINE and representative MM/MC reference cases in `docs/G1_SOURCE_AND_GAIN_BUDGET.md` revision 0.18 and `docs/G1_ARCHITECTURE_DECISION_PACKAGE.md` revision 0.1. RCA allocation is +9.954 dB nominal / +9.885 dB stress; XLR remains a target only. Full tone-extrema and output-stage headroom are correctly assigned to G3/G4.
- [x] Shortlist candidate tube functions and produce a preliminary heater/B+ load envelope; MM phono operating points are analytically estimated. Tube types and operating points remain proposals, not approved selections.
- [x] Assemble architecture alternatives, trade-offs, risks and explicit G1 decision requests in `docs/G1_ARCHITECTURE_DECISION_PACKAGE.md` revision 0.1. [x] User explicitly approved the architecture gate on 2026-11-30; D-027 records scope and exclusions.

## Preliminary cross-gate engineering notes (not gate approvals)

- [x] G1 source/gain note revision 0.6 created and verified; output-stage gain corrections and the XLR mode-specific input-pad candidate are documented.
- [x] G2 MM phono analysis revision 0.5 created and verified; leading proposal now uses an E88CC input gain triode and interstage RIAA follower, followed by ECC83S post-RIAA gain and output follower to control Miller input capacitance.
- [x] G2 MC SUT/active-stage comparison revision 0.4 created and verified; updated output levels use the 41.35 dB shared MM/RIAA candidate gain. gain recovery updated for the buffered N1 RIAA network, and 1:16 versus 1:32 loading/overload trade-offs clarified.
- [x] G2 passive RIAA network synthesis study revision 0.3 created and verified; includes direct-plate and buffered low-impedance N1 candidates. The buffered N1 is preferred provisionally; no LTspice run or physical RIAA measurement is claimed.
- [x] G3 passive tone-control analysis revision 0.3 created and verified; restricted-range passive topology with approximately 6 dB flat loss is the leading proposal.
- [x] G4 output-stage comparison revision 0.8 created and verified; LL1970 gain, tertiary-feedback bounds, XLR input-pad and common line-stage gain coordination added.
- [x] G5 B+ rectifier comparison revision 0.7 created and verified; revised 120–160 mA base load and provisional 126.6–189.8 mA 0D3-branch screening estimate recorded using a 5.22 kΩ series string. GZ34S is the leading rectifier candidate, not selected.
- [x] G3 volume-control comparison revision 0.3 created and verified; 50 kΩ binary T-pad values and a 200,000-trial resistor-tolerance calculation added.
- [x] G3 passive tone-control analysis revision 0.1 created and verified; DIRECT-mode gain matching dependency identified.
- [x] G3 passive tone-control analysis revision 0.4 corrected the inconsistent DIRECT-mode gain allocation: +22.02 dB active gain with a matched 6 dB reference pad, or +16.02 dB with no pad and a switched lower-gain condition. This is a documentation correction, not a design approval.
- [x] G2 MM phono analysis revision 0.5 integrates the E88CC input stage, E88CC RIAA follower, N1 network and ECC83S post-RIAA gain/output buffer. Analytical net phono gain is approximately 41.35 dB at 1 kHz for the representative 2M Red case.
- [x] G2 MM interstage-buffer comparison revision 0.3 created and verified; low-impedance E88CC-driven N1 network remains preferred. Updated post-RIAA ECC83S grid capacitance to 170 pF; nominal insertion loss is 20.152 dB and the 5,000-trial linear-network tolerance study is updated.
- [x] G2 MM operating-point candidate revision 0.1 and LTspice-compatible netlist created; Koren-model calculations predict approximately 41.35 dB net phono gain and 32.73 mA stereo phono B+ current. No LTspice run or physical measurement is claimed.
- [x] G1 line-stage operating-point candidate revision 0.2 created; ECC83S gain stage plus cathode follower provides approximately 22.0 dB active gain into a 50 kΩ output-stage stress load (not the nominal interface); G4 proposes 1 MΩ nominal and ≥100 kΩ minimum input impedance, subject to topology; the 35.9 pF Miller load on the tone network is flagged for integrated response simulation.
- [x] Preliminary ECC83S line-stage LTspice-compatible netlist added under `simulation/line_stage/`; it includes a 50 kΩ/100 kΩ/1 MΩ load sweep. It has not been run in LTspice.
- [x] G3 passive tone-control analysis revision 0.5 now includes the frequency-dependent 1 MΩ || 35.9 pF ECC83S line-stage input load; its upper-band interaction is an open PERF-001 verification risk. Stereo line-stage B+ current is approximately 5.68 mA; no LTspice run or physical measurement is claimed.
- [x] Curated JJ ECC83S/E88CC/ECC99 Koren model subset, CC0 license, provenance note and analytical typical-point validation script added under `simulation/models/` and `analysis/models/`. The E88CC model shows a material typical-point mismatch and remains unvalidated.
- [x] G3 6E5 indicator analysis revision 0.5 refines the optional 0D3/VR150 branch using a 5.22 kΩ series string; calculated branch current 16.19–39.37 mA, regulator current 6.69–37.57 mA under the stated 6E5 load envelope, and 8.09 W maximum string dissipation. This remains a proposal.
- [x] G4 RCA/XLR output-stage comparison revision 0.1 created and verified, including a Lundahl LL1970 candidate review.
- [x] G3 dual-6E5 detector/pickoff/calibration analysis revision 0.5 created and verified; includes an optional 0D3/VR150 150 V target-rail regulator and a conditional 5.22 kΩ (2 × 2.61 kΩ) series-string sizing example.
- [x] G1 candidate tube-function allocation and preliminary heater/B+ current envelope revision 0.9 created and verified; MM uses E88CC input gain/RIAA follower and ECC83S post-RIAA gain/output follower per channel. Heater estimate remains 39.1 VA with EZ81 (42.3 VA with GZ34S); revised base B+ estimate is 120–160 mA, or approximately 126.6–189.8 mA with the provisional 0D3 branch. All tube types/operating points remain proposals.
- [x] G5 tube-rectifier screening and power-domain comparison revision 0.1 created and verified; EZ81 is the leading candidate only if the final load fits its datasheet conditions.
- [x] G5 heater AC/DC and reference analysis revision 0.2 created and verified; winding partition and heater elevations remain open.
- [x] G6 preliminary safety architecture and hazard register revision 0.1 created and verified; standards/jurisdiction, schematic-level single-fault analysis and qualified review remain open.

These are preliminary analytical documents only. G1 system architecture is user-approved (D-027); no subsystem gate G2–G8 is passed, no detailed circuit implementation is approved, and no circuit simulation or physical measurement has been performed.

## Output-stage engineering queue

- [x] Created `docs/G1_XLR_DIFFERENTIAL_DRIVER_CALCULATIONS_REV0_1.md` revision 0.1: quantified LL1970 winding ratios/tertiary feedback voltage, first-order output-impedance/feedback screens, active ECC88 differential candidate output loading/impedance, and heater-load comparison. Both remain proposals; no feedback circuit, operating point or topology is approved.
- [ ] Compare tube-only active differential XLR implementations: dedicated differential tube stage versus single-ended voltage stage plus active tube phase splitter.
- [ ] Compare active differential tube XLR against transformer-balanced XLR, retaining D-004's required alternatives.
- [ ] Evaluate global-feedback and no-global-feedback variants without assuming feedback is required.
- [ ] Compare dedicated single-ended RCA tube buffer against shared-stage derivation and recommend the better fit to approved requirements.
- [ ] Calculate gain/headroom, differential and per-leg swing, current, THD, noise, output impedance, balance/CMRR, capacitive-load behavior, power and thermal margins using candidate datasheets.

## G1 XLR differential-driver calculation update — 2026-11-30T08:42:20+02:00

- [x] Created `docs/G1_XLR_DIFFERENTIAL_DRIVER_CALCULATIONS_REV0_1.md` revision 0.1 and linked it from the README.
- [x] Interpreted the LL1970 manufacturer winding diagram: two 1-ratio secondary windings in series give a 5.5:1 differential ratio; the 0.5-ratio tertiary winding gives an ideal feedback voltage equal to 0.25 times differential output voltage.
- [x] Calculated 1.25 V RMS ideal tertiary voltage at 5 V RMS differential output, and a first-order 0.677 loop-gain magnitude screen for a hypothetical 150 Ω differential output impedance target using the existing 251.6 Ω open-loop estimate. This is not a feedback design or stability result.
- [x] Screened the active ECC88 candidate at approximately 80 Ω per leg / 160 Ω differential and 7.56 VA nominal stereo heater load, versus 3.78 VA for the two-ECC88 LL1970 driver candidate.
- [ ] Complete both output-stage schematics, operating points, full loop models, frequency response, THD, CMRR, noise, cable/load stability and single-fault protection.

This update is analytical documentation only. No SPICE simulation, physical measurement, transformer characterization, qualified safety review or architecture approval is claimed. G1 remains OPEN.

## G1 differential-output and power follow-on calculations — 2026-11-30T08:57:00+02:00

- [x] Created and linked `docs/G1_DIFFERENTIAL_OUTPUT_AND_POWER_FOLLOWON_CALCULATIONS_REV0_1.md`.
- [x] Rechecked active ECC88 XLR candidate loading at the approved 5 V RMS differential / 10 kΩ test condition: 2.5 V RMS per leg, 0.500 mA RMS per leg, 0.707 mA peak, and 2.50 mW total differential load power.
- [x] Corrected an arithmetic error in the earlier XLR note: 5 V RMS across 10 kΩ is 2.50 mW, not 0.625 mW. The leg voltage/current results were unaffected.
- [x] Applied the existing 80 Ω-per-leg first-order output-resistance estimate: 160 Ω differential, approximately −0.138 dB loading into 10 kΩ, and approximately 5.080 V RMS unloaded differential source voltage to obtain 5.000 V RMS at the connector under the simplified resistive model.
- [x] Reconciled the three candidate B+ domains by summing rail powers individually: 28.99–37.65 W tube-load DC power before PSU losses. No transformer VA or secondary RMS current was inferred.
- [x] Reconciled nominal heater sums: 39.06 VA with the EZ81 candidate or 42.26 VA with the GZ34S candidate, including the two 6E5 indicators. These are not transformer winding ratings.
- [ ] Tone-network transfer remains open pending exact project-owned R/C/potentiometer circuit values and loaded two-port calculation.
- [ ] Active/transformer XLR topology, feedback, CMRR, THD, noise, operating points and output-impedance convention remain open.
- [ ] B+ transformer sizing remains intentionally blocked because PSU topology and winding partition are unknown; no topology was approved.
- [ ] Heater regulation, heater-to-cathode transient/fault checks and complete per-triode operating-point closure remain open.

Analytical arithmetic/documentation only. No SPICE simulation, physical measurement, transformer selection, qualified safety review, or G1 approval is claimed. G1 remains OPEN.

## G3 tone-network load correction — 2026-11-30T09:01:27+02:00

- [x] Advanced `docs/G3_PASSIVE_TONE_CONTROL_ANALYSIS.md` to revision 0.6 with corrected complex input-load calculations for the ECC83S 1 MΩ || 35.9 pF candidate.
- [x] Corrected the earlier inaccurate impedance magnitudes: 975.5 kΩ at 1 kHz, 405.3 kΩ at 10 kHz, 216.4 kΩ at 20 kHz and 88.32 kΩ at 50 kHz; phase is also recorded.
- [x] Added a parametric Thevenin-output-resistance loading calculation. For a purely resistive network output resistance, 24.0 kΩ causes approximately 0.5 dB loading loss at 50 kHz; 1 kΩ causes approximately 0.0092 dB in the simplified model.
- [x] Corrected the corresponding load values in `docs/G1_LINE_STAGE_OPERATING_POINT_PRELIMINARY.md`.
- [ ] Exact passive tone-network synthesis remains open: the controlled project schematic, R/C values and potentiometer track model are not yet present. No component set or response curve was invented.
- [ ] Complete complex transfer still requires the tone network's frequency- and control-dependent output Thevenin impedance, actual 89.7 Ω buffer source model, DIRECT/reference path and ECC83S input model.

This is an analytical correction and sensitivity calculation only. No tone-network SPICE simulation, physical measurement, topology approval or gate closure is claimed. G1 remains OPEN.

## Evidence policy

A task is marked complete only when its output exists, is linked, and has been reviewed. Do not mark simulation, measurement, safety assessment, hardware build, backup, or certification complete without direct evidence.

- [x] G3 volume-control comparison revision 0.4 adds a maximum-volume thermal-noise estimate for the fixed 50 kΩ/50 kΩ pad: approximately 16.6 µV RCA and 17.8 µV XLR at the output from that pad alone. This is not a full S/N result.

## G1 integrated reconciliation update — 2026-11-30 (individual entries span 2026-11-30T01:02:30+02:00 to 2026-11-30T01:08:47+02:00)

- [x] Created `docs/G1_INTEGRATED_LINE_STAGE_AND_POWER_RECONCILIATION.md` revision 0.2; reconciles the current +21.995 dB active line block with the 6.02 dB maximum-volume T-pad loss, approximately 6 dB tone/DIRECT reference-pad loss and proposed output-stage corrections.
- [x] Corrected `docs/G1_SOURCE_AND_GAIN_BUDGET.md` to distinguish idealized unity-volume arithmetic from the integrated candidate's −6.02 dB maximum-volume T-pad insertion loss (revision 0.8).
- [x] Updated `docs/G1_SYSTEM_ARCHITECTURE.md` to revision 0.11 and linked the integrated reconciliation note.
- [ ] Complete per-rail B+ current/DC power and transformer RMS VA schedule; several rail voltages and operating points remain unspecified.
- [ ] Complete heater winding schedule, regulation/margin and heater-to-cathode fault analysis.
- [ ] Integrate the complete source-to-output loaded AC/headroom model and compare the XLR output-stage alternatives.
- [ ] Review the reconciliation and approve or reject material architecture proposals explicitly.

This update is documentation and analytical arithmetic only. No SPICE simulation, physical measurement, transformer sizing, qualified safety review or gate approval has occurred. G1 remains OPEN.


- [x] Corrected the MM phono rail split in integrated reconciliation revision 0.2: 3.294 mA at 250 V for E88CC input triodes and 24.014 mA at 180 V for E88CC RIAA followers; included the 5.422 mA ECC83S MM branch at 250 V. Partial known branch power subtotal is now 13.32–21.96 W, excluding unresolved branches and losses.


- [x] Reconciled the optional 0D3/VR150 indicator supply against the current G1 base B+ load: G3 indicator analysis revision 0.6 withdraws stale 139–179 mA / 146–209 mA figures and records 119.8–159.9 mA base / 126.6–189.8 mA with the optional regulated branch. The regulator remains unapproved.


- [x] Clarified the candidate tube-complement power note to revision 1.0: the MM E88CC input-gain triodes use the 250 V candidate rail and the RIAA cathode followers use the separate 180 V rail. The stereo E88CC MM current is split by function for correct DC power accounting.


- [x] Reconciled the current B+ branch-current envelope in integrated note revision 0.4: 14.392 mA on the 250 V candidate domain, 24.014 mA on the 180 V candidate domain, 20–52 mA on the 270 V XLR candidate domain, and 61.38–69.48 mA still unresolved across volume, RCA and indicator branches. Rail-by-rail DC power and transformer sizing remain open.


- [x] Reconciled architecture/source-gain document revision references after the integrated power note advanced to revision 0.4; `docs/G1_SYSTEM_ARCHITECTURE.md` is now revision 0.15 and `docs/G1_SOURCE_AND_GAIN_BUDGET.md` is revision 0.10.


- [x] Extended `docs/G1_SOURCE_AND_GAIN_BUDGET.md` to revision 0.11 with connector-level MM/MC reference outputs using the current RCA/XLR gain corrections. The Ortofon 1:32 SUT case predicts 1.869 V RMS at the phono output and requires explicit pre-volume overload/headroom verification; MC/SUT selection remains open.


- [x] Integrated the G4 ECC99 RCA follower operating-point screen into G1 power accounting: 18 mA per channel at the 250 V candidate rail, 36 mA stereo and approximately 9.0 W B+ input power. The known partial branch-power subtotal is 22.32–30.96 W; volume-buffer and indicator rail voltages remain unresolved.


- [x] Added a candidate E88CC volume-buffer point to integrated reconciliation revision 0.6: 180 V, 12.007 mA per channel, approximately 1.181 W plate dissipation and 89.7 Ω model-derived output resistance. Conditional stereo branch load is 24.014 mA / 4.323 W; this remains a proposal and requires integrated loading, tube-model and H-K verification.


- [x] Corrected the B+ current case distinction in integrated reconciliation revision 0.7 and 6E5 analysis revision 0.7: 119.8–159.9 mA applies to the 8–12 mA/channel volume-buffer range; fixing the proposed buffer at 12.007 mA/channel gives 127.8–159.9 mA. With the optional regulated 6E5 branch, the corresponding ranges are 126.6–189.8 mA and 134.5–189.9 mA respectively.


- [x] Added the conditional complete tube-load B+ schedule to integrated reconciliation revision 0.8: 250 V domain 59.772–59.872 mA, 180 V domain 48.028 mA, 270 V XLR domain 20–52 mA; total 127.8–159.9 mA with the proposed 12.007 mA/channel volume buffer and unregulated 250 V 6E5 case. Calculated tube-load rail power is 28.99–37.65 W before PSU losses. Optional 0D3 branch is separate.


- [x] Reconciled the architecture revision-history line; `docs/G1_SYSTEM_ARCHITECTURE.md` is revision 0.20.


## G1 document reference and timestamp correction — 2026-11-30T01:15:02+02:00 (Git commit timestamp)

- [x] Corrected the active G1 gain/headroom checklist to reference integrated reconciliation revision 0.8 (not 0.3).
- [x] Corrected `docs/G1_SOURCE_AND_GAIN_BUDGET.md` Section 11 to reference integrated reconciliation revision 0.8; source/gain budget is now revision 0.12.
- [x] Confirmed `docs/G1_SYSTEM_ARCHITECTURE.md` Section 13 references integrated reconciliation revision 0.8; architecture is now revision 0.21.
- [x] Recorded the full local timestamp in ISO 8601 format with UTC offset: **2026-11-30T01:14:45+02:00** (Vilnius, UTC+02:00).


## G1 remaining-work integrated review — 2026-11-30T01:17:39+02:00 (Git commit timestamp)

- [x] Created `docs/G1_REMAINING_WORK_REVIEW.md` revision 0.1, consolidating the five outstanding workstreams: loaded tone-network response/headroom, active versus LL1970 XLR, XLR impedance/feedback, heater/B+ partition and tube operating-point/dissipation checks.
- [x] Recalculated the first-order ECC83S input load as 1 MΩ || 35.9 pF: approximately 975 kΩ at 1 kHz, 405 kΩ at 10 kHz, 216 kΩ at 20 kHz and 88.4 kΩ at 50 kHz. This corrects the rougher values in earlier notes; it is not the complete tone-network transfer function.
- [x] Reconciled the candidate B+ branch schedule: 250 V 59.772–59.872 mA (14.943–14.968 W), 180 V 48.028 mA (8.645 W), 270 V CT 20–52 mA (5.40–14.04 W); aggregate candidate tube-load power 28.99–37.65 W before PSU losses.
- [x] Reconciled nominal heater allocation: 5.20 A / 32.76 VA for audio and indicators; plus separate EZ81 6.3 V / 1 A winding (total nominal 39.06 VA) or GZ34S 5 V / 1.9 A winding (total nominal 42.26 VA).
- [ ] Exact tone-network synthesis and integrated AC/headroom calculation remain open because exact component values and a complete loaded circuit are not yet controlled in the repository.
- [ ] Active differential XLR candidate still needs a complete schematic and operating-point calculation; LL1970 needs actual winding/feedback model, low-frequency saturation clarification and stability analysis.
- [ ] XLR impedance interpretation is recommended in the review but requires explicit user approval; no approved requirement was changed.
- [ ] Transformer secondary voltage, rectifier/filter topology, reservoir capacitor, effective series resistance, RMS winding currents/VA, regulation and thermal margins remain uncalculated.
- [ ] Full per-triode operating-point, heater-cathode and fault checks remain open for all selected candidate circuits.

This update records analytical reconciliation and identifies remaining evidence gaps. No SPICE simulation, physical measurement, transformer selection, qualified safety review or G1 approval is claimed. G1 remains OPEN.


## Timestamp audit and metadata correction — 2026-11-30T01:19:58+02:00

- [x] Changed this status file's **Last updated** field to a full ISO 8601 local date-time with the explicit Vilnius UTC offset.
- [x] Replaced date-only document-creation metadata with the corresponding initial Git commit timestamp, converted from GitHub UTC to Europe/Vilnius local time, in the G1, G2, G3, G4, G5 and G6 engineering notes reviewed in this audit.
- [x] Replaced date-only historical G1 revision entries with their corresponding Git commit timestamps where the revision-to-commit mapping was identifiable.
- [x] Corrected the integrated G1 reconciliation's creation date across the UTC-to-local date boundary.
- [x] Re-fetched affected documents and checked their timestamp metadata after the updates.
- [x] Preserved date-only approval dates where the actual approval time is not evidenced. The decision-register rule explicitly prohibits inferring an approval time from a later Git commit; D-021 and other such approval records remain date-only and identify the missing time.
- [x] Kept historical timestamps distinct from the current status update time. Git commit timestamps are identified as such; they are not represented as the time of the user's approval.

This was a metadata and traceability correction only. No engineering requirement, circuit proposal, decision status, gate status or technical result was changed.


## G1 quantitative circuit calculation pass — 2026-11-30T02:07:04+02:00

- [x] Created `docs/G1_CIRCUIT_CALCULATIONS_REV0_1.md` revision 0.1 with numerical loaded-stage/headroom, ECC83S follower grid-to-cathode, 50 kHz input-load, LL1970 V/f and output-impedance, ECC99 output follower, operating-point dissipation, B+ power and heater-load calculations.
- [x] Calculated the 2.1 V RMS LINE / maximum-volume / maximum-tone-boost screening case: approximately 1.05 V RMS at the ECC83S gain grid and 13.64 V RMS at the gain-stage plate/follower grid before follower loading. The 50 kΩ follower stress case leaves an estimated 155 mV negative (V_{gk}) margin at the positive signal peak; this is a narrow headroom margin requiring nonlinear transient analysis, not a clipping/THD conclusion.
- [x] Recalculated the ECC83S input load from 1 MΩ || 35.9 pF: 88.32 kΩ magnitude at 50 kHz and 22.16 kΩ at 200 kHz.
- [x] Reconciled LL1970 open-loop estimate at approximately 126 Ω per leg / 252 Ω differential; simplified feedback reduction requires loop gain magnitude at least 0.677 to reach 150 Ω differential.
- [x] Reconciled ECC99 candidate: 2.70 W plate dissipation, 1.814 W in the 5.6 kΩ cathode resistor, approximately 0.931 V/V loaded gain and approximately 126 Ω first-order 20 Hz output impedance including the 100 µF coupling capacitor.
- [ ] Exact passive tone-network AC response remains blocked by missing project-owned R/C/potentiometer values and schematic. No component values were invented.
- [ ] B+ transformer secondary/VA sizing remains blocked by undefined rail-generation topology and winding assignments; tube-load DC power is 28.99–37.65 W before PSU losses.
- [ ] Heater H-K transient/fault checks and complete per-triode operating-point closure remain open.
- [ ] Run and inspect LTspice nonlinear transient/AC analyses only after complete candidate circuits and model limitations are documented.

This is an analytical calculation update only. No SPICE simulation, physical measurement, transformer selection, qualified safety review or gate closure is claimed. G1 remains OPEN.


## G1 line-stage coupling-capacitor calculation — 2026-11-30T09:03:35+02:00

- [x] Added first-order low-frequency pole calculations for the three 22 µF coupling capacitors in `docs/G1_LINE_STAGE_OPERATING_POINT_PRELIMINARY.md`.
- [x] Calculated input/interstage poles at approximately 0.00723 Hz / 0.00704 Hz and output pole at 0.1433 Hz into the 50 kΩ stress load (0.0720 Hz at 100 kΩ; 0.00723 Hz at 1 MΩ).
- [x] Combined idealized three-pole attenuation is approximately −0.000896 dB at 10 Hz and −0.000224 dB at 20 Hz.
- [ ] Complete loaded 10 Hz–50 kHz system response with the actual tone network, tube parasitics, output stages and final loads.

Analytical RC screening only; no SPICE simulation, physical measurement, approval or G1 closure is claimed. G1 remains OPEN.


## G1 ECC83S line-stage nonlinear screening — 2026-11-30T09:05:56+02:00

- [x] Added reproducible standard-library numerical quasi-static Koren analysis at `analysis/line_stage/ecc83_line_stage_quasistatic.py`; this is not an LTspice or transient simulation.
- [x] Cross-checked candidate DC operating points: gain triode 0.8230 mA / 211.320 V plate / 1.860 V cathode; follower 2.0091 mA / 80.765 V cathode.
- [x] Correctly included gain-stage cathode degeneration in the interstage source resistance: 40.34 kΩ, not the earlier 27.70 kΩ simplification; corrected Section 11.2 coupling-pole calculation accordingly.
- [x] At 1.050 V RMS gain-grid input and 50 kΩ follower load, calculated 13.121 V RMS fundamental, 1.4175% H2–H10 model THD, maximum Vgk −0.199 V and zero modeled grid current.
- [x] At 0.080 V RMS input, calculated 1.006 V RMS follower fundamental and 0.0967% H2–H10 model THD. This is an internal-node model warning, not a connector THD acceptance result.
- [ ] Validate model distortion against JJ curves and independent SPICE transient/FFT before design conclusions; complete source/tone network and output-stage loop are not included.

Numerical quasi-static model analysis only. No SPICE transient, physical measurement, topology approval, safety review or G1 closure is claimed. G1 remains OPEN.

## G1 ECC83S manufacturer-curve and nonlinear level/load review — 2026-11-30T09:11:42+02:00
- [x] Retrieved the JJ Electronic ECC83S manufacturer datasheet and identified its typical operating point plus transfer and plate-curve ranges.
- [x] Created `docs/G1_ECC83S_MODEL_CURVE_AND_LEVEL_SWEEP_REV0_1.md` and linked it from README and the line-stage candidate note.
- [x] Extended the quasi-static sensitivity analysis across 0.080–1.050 V RMS gain-grid input and 50 kΩ / 100 kΩ / 1 MΩ follower loads. The same Koren model predicts approximately 0.097–0.100% H2–H10 at the 0.080 V RMS case and 1.42–1.47% at 1.050 V RMS.
- [x] Calculated first-triode voltage/current trajectories and confirmed they fall within the plotted manufacturer curve axes.
- [ ] Digitize JJ transfer/plate curves and calculate point-by-point model residuals over the actual trajectory. This has not been done; the current typical-point check is insufficient to validate distortion.
- [ ] Independently run and preserve a complete LTspice transient/FFT and compare harmonic results before any THD conclusion or topology change.

This is manufacturer-source review and analytical quasi-static sensitivity work only. No curve digitization, SPICE simulation, physical measurement, topology approval, safety review or G1 closure is claimed. G1 remains OPEN.


## G1 LL1970 loaded-output and flux calculation — 2026-11-30T09:12:43+02:00

- [x] Created and linked `docs/G1_LL1970_LOADED_OUTPUT_AND_FLUX_CALCULATIONS_REV0_1.md`.
- [x] Calculated the 5 V RMS differential / 10 kΩ condition: 27.5 V RMS total primary, 13.75 V RMS per primary half, 302.5 kΩ reflected differential load and 151.25 kΩ per primary half.
- [x] Included primary/secondary winding DCR: approximately 0.0312 dB secondary copper-divider loss, 9.0 µW secondary copper loss and 10.91 µW primary copper loss in the idealized 5 V / 10 kΩ case.
- [x] Screened the 1 V RMS frequency-response level against the datasheet's 90 V RMS / 50 Hz saturation reference using a clearly labelled constant-V/f extrapolation; this is not a manufacturer low-frequency guarantee.
- [ ] Obtain the complete ECC88 push-pull application schematic and component values before calculating a real feedback network, DC operating point, loop gain/phase or stability.
- [ ] Transformer magnetizing/leakage inductance and winding capacitances remain unavailable in the controlled source set; do not claim full frequency response or THD from the idealized transformer model.

Manufacturer-datasheet arithmetic only. No SPICE simulation, transformer characterization, physical measurement, safety review, topology approval or G1 closure is claimed. G1 remains OPEN.


## G1 active ECC88 differential model and headroom screen — 2026-11-30T09:13:20+02:00

- [x] Created and linked `docs/G1_ACTIVE_ECC88_DIFFERENTIAL_MODEL_AND_HEADROOM_SCREEN_REV0_1.md`.
- [x] Compared the third-party JJ-E88CC Koren model with the JJ datasheet typical point: current −11.83%, gm −8.46%, rp +17.97%, μ +6.36%.
- [x] Reconciled the 5 V RMS differential / 10 kΩ test condition to ±2.50 V RMS and ±3.536 V peak per leg, 0.500 mA RMS and 0.707 mA peak per leg in the ideal half-circuit.
- [x] Screened small-signal differential output resistance at approximately 160 Ω using datasheet-typical gm and 174.8 Ω using the unvalidated model's local gm; neither is a compliance result.
- [ ] Define a complete active differential circuit and calculate both triodes' DC operating points, dissipation, common-mode, swing, CMRR, heater-cathode stress and feedback stability.

Datasheet/model arithmetic only. No SPICE simulation, physical measurement, safety review, topology approval or G1 closure is claimed. G1 remains OPEN.


## G1 active ECC88 differential proposed operating-point calculation — 2026-11-30T09:17:48+02:00

- [x] Created and linked `docs/G1_ACTIVE_ECC88_DIFFERENTIAL_PROPOSED_OPERATING_POINT_REV0_1.md`; corrected the effective plate-load and gain rounding after rechecking the Koren derivative calculation.
- [x] Screened a proposed 180 V active XLR arrangement using one ECC88 long-tailed differential pair and one ECC88 dual cathode-follower output stage per channel.
- [x] With an ideal 16.23 mA tail current boundary condition and 10 kΩ plate loads, the Koren DC solution is 8.114 mA per differential triode, 98.864 V plate, 2.028 V common cathode, 96.836 V plate-to-cathode and 0.786 W plate dissipation.
- [x] With 98.864 V direct-coupled follower grids, 180 V plates and 10 kΩ cathode resistors, the Koren solution is 10.016 mA, 100.161 V cathode, −1.297 V grid-to-cathode, 79.839 V plate-to-cathode and 0.800 W plate dissipation per follower.
- [x] Screened 5 V RMS differential / 10 kΩ headroom: approximately 0.209 V RMS differential input, 2.64 V RMS per follower grid and 2.50 V RMS per output leg in the linear small-signal model.
- [x] Screened follower output impedance at approximately 88.5 Ω per leg / 177–180 Ω differential including the provisional 470 µF output coupling capacitor at 20 Hz. Compliance depends on the still-unresolved PERF-007 XLR convention.
- [x] Calculated approximately 13.05 W stereo tube-load DC power on the assumed 180 V rail and 7.56 VA nominal heater load for four E88CC tubes; an actual tube tail source would add load.
- [x] Optimized the common heater reference for the two nominal cathode-voltage domains: approximately +21.1 V gives about 40.9 V nominal margin to both asymmetric JJ heater-cathode limits.
- [ ] Select and calculate the physical tail-current source, including compliance, startup, fault state and supply demand.
- [ ] Digitize JJ E88CC curves and validate the model in the actual proposed operating regions; Koren typical-point mismatch remains material.
- [ ] Complete full nonlinear THD, CMRR, noise, frequency response, feedback stability, output protection and safety analysis.

This is a Koren-model analytical proposal only. The 180 V rail, topology and all component values remain unapproved. No SPICE simulation, physical measurement, safety review or G1 closure is claimed. G1 remains OPEN.


## G1 ECC88 differential tail-source requirement calculation — 2026-11-30T09:18:00+02:00

- [x] Created `docs/G1_ECC88_DIFFERENTIAL_TAIL_SOURCE_REQUIREMENTS_REV0_1.md` revision 0.1.
- [x] Calculated the nominal resistor equivalent for the ideal 16.227 mA tail current and 2.0284 V common-cathode node: 125.0 Ω and 32.9 mW.
- [x] Screened first-order tail-impedance requirements using both JJ datasheet typical gm (12.5 mS) and the candidate Koren local gm (9.745 mS): approximately 40–51 kΩ for a 60 dB simplified CMRR screen and 0.4–0.51 MΩ for an 80 dB screen.
- [x] Identified the key practical constraint: only approximately 2.03 V nominal compliance is available for a tail element returned to signal reference.
- [ ] Compare real low-compliance CCS implementations and calculate bias, output resistance versus frequency, compliance, startup, dissipation and single-fault behavior.
- [ ] Re-solve the complete differential circuit with the selected candidate source and tube/resistor tolerances.

Analytical sizing only. No physical tail circuit, SPICE simulation, curve digitization, physical measurement, safety review, component selection, architecture approval or G1 closure is claimed. G1 remains OPEN.


## G1 MPSA92 PNP tail-source candidate screen — 2026-11-30

- [x] Created `docs/G1_MPSA92_PNP_TAIL_SOURCE_CANDIDATE_SCREEN_REV0_1.md` revision 0.1.
- [x] Screened a PNP high-side current-setting arrangement using an MPSA92, assumed +12 V auxiliary rail, ideal 4.30 V reference, 412 Ω emitter resistor and 1.50 kΩ reference-feed resistor.
- [x] Calculated approximately 16.34–16.58 mA collector current over an assumed β = 25–40 bracket; the datasheet does not guarantee hFE at exactly 16.2 mA.
- [x] Calculated approximately 48.5 mW nominal transistor dissipation, 119 mW emitter-resistor dissipation, and 44.2 mA / 0.531 W stereo +12 V auxiliary-rail demand.
- [x] Screened illustrative rail/reference/VBE sensitivity; current regulation is not yet sufficiently controlled for selection.
- [ ] Obtain a defensible output-resistance estimate; the datasheet does not specify Early voltage or minimum output resistance at this operating point.
- [ ] Compare PNP Wilson/cascode alternatives, compliance, startup and single-fault behavior.
- [ ] Re-solve the ECC88 pair with a realizable high-output-impedance tail source.

Analytical candidate screen only. The +12 V rail, reference, transistor topology and all component values remain unapproved. No SPICE simulation, physical measurement, safety review, component selection, PSU architecture selection, topology approval or G1 closure is claimed. G1 remains OPEN.


## G1 ECC88 tail-source polarity correction and NPN sink screen — 2026-11-30

- [x] Identified and documented a polarity error in the prior MPSA92 high-side PNP candidate: it sources current into the ECC88 common-cathode node and is not the required tail-current sink. The prior calculation is retained for auditability and is no longer treated as a valid tail topology.
- [x] Created `docs/G1_ECC88_TAIL_SINK_POLARITY_CORRECTION_AND_NPN_SCREEN_REV0_1.md`: corrected low-side NPN sink polarity; calculated an illustrative MPSA42 emitter-degenerated sink at 16.227 mA; estimated the intrinsic transistor output-resistance requirement for 51.3 kΩ and 0.5 MΩ tail targets; compared Wilson/cascode compliance qualitatively.
- [ ] Obtain validated MPSA42 output characteristics/model and determine actual small-signal output resistance near 16.2 mA and 2.03 V VCE.
- [ ] Define, without assuming approval, a candidate negative auxiliary rail and base-reference architecture; calculate tolerance, temperature, noise, startup and single-fault behavior.
- [ ] Draw explicit Wilson/cascode candidates only after proving minimum compliance against the full tail-node range.
- [ ] Re-solve the complete ECC88 differential stage and calculate CMRR with device/tube/resistor mismatch.
- [ ] No SPICE simulation, curve digitization, physical measurement, safety review, component selection, PSU architecture selection, or topology approval has occurred. G1 remains OPEN.


## G1 MPSA42 tail-sink model-based output-resistance screen — 2026-11-30

- [x] Created `docs/G1_MPSA42_TAIL_SINK_MODEL_OUTPUT_RESISTANCE_SCREEN_REV0_1.md`: recorded the provenance and parameters of a Central Semiconductor MPSA42 SPICE model; calculated a first-order emitter-degenerated tail output resistance of approximately 135.9 kΩ at low frequency and approximately 122.6 kΩ at 20 kHz using a simplified junction-capacitance shunt.
- [x] The model-based result exceeds the 51.3 kΩ first-order 60 dB sizing threshold in this one unvalidated model case, but does not reach the 0.5 MΩ investigation target. This is not a complete-stage CMRR prediction or simulation result.
- [ ] Obtain an official or otherwise validated model for the exact MPSA42 device/ordering code; compare model gain/voltage behavior with datasheet curves and validate output resistance around 16.2 mA and 2.0 V VCE.
- [ ] Run reproducible LTspice DC/AC analysis only after topology and model provenance are established; preserve netlist, exact model, simulator version, directives, logs and raw data.
- [ ] Complete tail-node compliance, startup, temperature, reference-noise and single-fault analysis. G1 remains OPEN.


## G1 MPSA42 tail-sink bias tolerance and temperature screen — 2026-11-30

- [x] Created `docs/G1_MPSA42_TAIL_SINK_BIAS_TOLERANCE_AND_TEMPERATURE_SCREEN_REV0_1.md`: calculated beta sensitivity (16.227 mA at assumed beta 25; 16.464 mA at beta 40; 16.602 mA at third-party model BF parameter 60.596), independent rail/reference/VBE/resistor sensitivities, and an explicitly assumed −2.0 mV/°C VBE temperature-coefficient screen.
- [x] Corrected the arithmetic sum in the documented illustrative worst-direction sensitivity envelope to 6.66%; this is not a guaranteed tolerance or statistical result.
- [ ] Replace illustrative assumptions with guaranteed component limits, actual supply/reference design, thermal conditions and sourced temperature curves.
- [ ] Evaluate temperature-tracking or regulated-current bias alternatives, base-reference noise/impedance, startup sequencing and single faults.
- [ ] Complete explicit Wilson/cascode compliance calculations and full ECC88 mismatch/CMRR analysis. G1 remains OPEN.


## G1 tail-sink reference noise, temperature and regulated alternatives — 2026-11-30T09:39:19+02:00

- [x] Created and linked `docs/G1_TAIL_SINK_REFERENCE_NOISE_TEMPERATURE_AND_REGULATED_OPTIONS_REV0_1.md`.
- [x] Calculated the fixed-reference candidate's base-current loading: approximately 0.649 mA; a 10 Ω source impedance produces about 6.49 mV uncorrected base drop (0.13% of the assumed 5 V emitter-resistor set voltage).
- [x] Calculated low-frequency reference-noise conversion for the 296.3 Ω / assumed beta-25 bias: approximately 3.243 mA/V, or 3.24 nA RMS tail-current modulation per 1 µV RMS reference noise.
- [x] Compared a conceptual thermally tracking junction reference; an explicitly hypothetical 0.2 mV/°C residual mismatch would imply about 0.20% current shift over 50 °C. This is a sensitivity target, not a measured or datasheet-supported result.
- [x] Screened a conceptual op-amp/NPN regulated sink with 100 mV sense voltage: 6.162 Ω sense resistor, 1.62 mW nominal dissipation, approximately 6.93 V nominal NPN VCE under the illustrative −5 V rail assumption, and 0.1623 A/V reference-to-current sensitivity.
- [x] Clarified that Wilson/cascode output-resistance and compliance claims remain deferred until an exact topology and all device operating points are drawn and solved.
- [ ] Define a fully specified regulator/reference schematic and supply assumptions for comparison only; PSU architecture remains unknown and separate.
- [ ] Source candidate op-amp/reference noise, offset, drift, common-mode range, output swing and stability data; calculate integrated 20 Hz–20 kHz current noise and fault behavior.
- [ ] Validate thermal tracking with manufacturer curves or paired-device measurements.
- [ ] Re-solve the complete ECC88 differential stage with the physical sink, tube/resistor mismatch, common-mode conversion and 20 Hz–20 kHz CMRR.
- [ ] No SPICE simulation, Monte Carlo, physical measurement, safety review, component selection, PSU architecture selection, topology approval or G1 closure has occurred.

Analytical comparison only. All bias topologies and auxiliary rails remain proposals; G1 remains OPEN.


## G1 ECC88 differential-pair CMRR and mismatch screen — 2026-11-30T09:40:17+02:00

- [x] Created `docs/G1_ECC88_DIFFERENTIAL_PAIR_CMrr_MISMATCH_SCREEN_REV0_1.md` revision 0.2 and reproducible standard-library calculation `analysis/xlr/ecc88_diff_pair_cmrr_mismatch.py`; added inverse matching-limit calculations.
- [x] Solved the three-node small-signal differential-pair equations with finite tail impedance using the proposed Koren local gm = 9.745 mS and rp = 3.497 kΩ, 10 kΩ plate loads and the prior model-derived tail-impedance estimates.
- [x] At 122.6 kΩ tail impedance, calculated approximately 101.81 dB for ±1% plate-load mismatch, 64.43 dB for ±1% gm mismatch, 50.43 dB for ±5% gm mismatch, and 50.55 dB for ±5% rp mismatch.
- [x] Found that increasing tail impedance from 51.3 kΩ to 500 kΩ improves the ±1% gm-mismatch result by less than 1 dB in this linearized model; tube-section mismatch, not tail impedance, becomes dominant.
- [x] Inverted the model for one-variable matching limits: approximately ±1.665% gm and ±1.687% rp per triode for a 60 dB pair-level screen; approximately ±0.167% and ±0.169%, respectively, for 80 dB. These are illustrative model limits, not procurement specs.
- [ ] Obtain curve-validated ECC88 models or measured tube-pair data; the current Koren model has a material JJ typical-point mismatch and the mismatch cases are illustrative.
- [ ] Extend the calculation through the cathode followers, output coupling networks and any feedback, and define an XLR CMRR test method/acceptance limit.
- [ ] Replace the resistive tail model with an exact selected CCS/reference network and run reproducible LTspice AC/transient studies after the circuit/model are frozen.
- [ ] No SPICE simulation, Monte Carlo, physical measurement, safety review, tube matching, component selection, topology approval or G1 closure has occurred.

Analytical small-signal mismatch screen only. The tail circuit, output topology and CMRR acceptance limit remain open; G1 remains OPEN.


## Koren common-cathode voltage-reference correction — 2026-11-30T09:49:38+02:00

- [x] Identified and corrected a calculation error: two common-cathode helpers used plate-to-ground voltage in the Koren current equation, which requires plate-to-cathode voltage.
- [x] Corrected `analysis/models/validate_jj_koren_models.py` and `analysis/phono/mm_stage_operating_point.py`; the JJ published typical-point comparisons and the follower solvers were already using the correct reference.
- [x] Corrected the active ECC88 differential-pair candidate at the unchanged ideal 16.2272 mA tail current / 180 V B+ / 10 kΩ plate-load assumptions: common cathode 1.9708 V, Vpk 96.8932 V, Vgk −1.9708 V, gm 10.001 mA/V, rp 3.424 kΩ and plate dissipation 0.7862 W per triode.
- [x] Recalculated the tail screen: equivalent resistor 121.5 Ω / 31.96 mW; first-order 60 dB and 80 dB tail impedance screens 50 kΩ and 500 kΩ. The MPSA42 third-party-model screen is revised to approximately 135.2 kΩ at low frequency and 122.0 kΩ at 20 kHz.
- [x] Updated the ECC88 mismatch calculation and document. At 122.0 kΩ, the illustrative ±1% gm mismatch result is 60.23 dB (not the superseded 64.43 dB); ±5% gm mismatch is 46.23 dB (not 50.43 dB).
- [x] Recalculated the affected G2 MM common-cathode points. Net 1 kHz phono gain is 41.34 dB and stereo phono B+ current approximately 32.69 mA; the overall gain allocation is essentially unchanged.
- [x] Created `docs/G1_KOREN_COMMON_CATHODE_VOLTAGE_REFERENCE_CORRECTION_REV0_1.md` and linked it from README.
- [ ] Numerically digitize JJ E88CC plate/transfer curves and assess model residuals over the actual candidate operating regions; the published typical-point comparison alone is not curve validation.
- [ ] Re-run all affected calculations with a validated model or digitized curves, then perform reproducible LTspice DC/AC/transient analyses when the circuit is specified.
- [ ] No LTspice/SPICE simulation, Monte Carlo, physical measurement, safety review, component selection, PSU architecture selection, topology approval or G1/G2 closure has occurred.

The previous affected analytical operating-point and mismatch values are superseded by the corrected values. No approved requirement or architecture decision has changed; G1 remains OPEN.


## G1 active ECC88 XLR nonlinear headroom and THD screen — 2026-11-30T09:56:32+02:00

- [x] Created `docs/G1_ACTIVE_ECC88_XLR_NONLINEAR_HEADROOM_SCREEN_REV0_1.md` revision 0.1 and `analysis/xlr/active_ecc88_nonlinear_headroom_screen.py`.
- [x] Executed the analytical quasi-static Koren-model calculation at 1.000 V RMS and 5.000 V RMS differential output into the 10 kΩ XLR test load.
- [x] Calculated H2–H10 differential THD of 0.000269% at 1 V RMS and 0.006727% at 5 V RMS; both are below the respective PERF-002 and PERF-005 numerical limits in this idealized model only.
- [x] Calculated 5 V RMS signal excursions, instantaneous tube currents and plate dissipation. Maximum modelled follower current is 11.081 mA and maximum follower plate dissipation is 0.8455 W.
- [x] Identified that each individual leg has approximately 0.02154% H2–H10 THD at the 5 V RMS condition, with approximately 0.511 mV RMS second harmonic; ideal differential symmetry cancels this component, so mismatch sensitivity remains a major open item.
- [ ] Curve-digitize and validate the JJ E88CC model; replace the ideal tail source and add tube/resistor mismatch, output parasitics and realistic feedback before any design conclusion.
- [ ] Run reproducible LTspice DC/AC/transient analyses and later verify with the approved analyzer procedure.
- [ ] No LTspice/SPICE simulation, Monte Carlo, physical measurement, safety review, topology approval, PSU architecture selection or G1 closure has occurred.

Analytical model screen only. The 180 V candidate rail, tube complement, tail current source, component values and active XLR architecture remain unapproved. G1 remains OPEN.


## G1 active ECC88 XLR nonlinear mismatch sensitivity — 2026-11-30T10:00:29+02:00

- [x] Created `docs/G1_ACTIVE_ECC88_XLR_NONLINEAR_MISMATCH_SCREEN_REV0_1.md` revision 0.1 and `analysis/xlr/active_ecc88_nonlinear_mismatch_screen.py`.
- [x] Executed five deterministic quasi-static cases at 5.000 V RMS differential output: matched baseline; differential-pair KG1 ±5%; follower KG1 ±5%; plate resistors ±1%; follower cathode resistors ±1%.
- [x] The largest change in this limited set was the opposite ±1% plate-load case: differential THD 0.008146%, differential H2 0.2295 mV RMS and fundamental leg-amplitude imbalance 0.17336 dB.
- [x] Confirmed that the matched ideal model's approximately 0.511 mV RMS per-leg second harmonic cancels in the differential output, while mismatch cases produce non-zero differential H2.
- [ ] Replace arbitrary KG1 perturbations with justified manufacturer data or measured tube-pair distributions; add reactive imbalance, a physical tail circuit and complete output network.
- [ ] No Monte Carlo, SPICE/LTspice, physical measurement, safety review, component selection, topology approval, PSU architecture selection or G1 closure has occurred.

Deterministic sensitivity screen only; the KG1 perturbations are not tube matching specifications. G1 remains OPEN.


## G1 ECC88 Koren one-point normalization sensitivity — 2026-11-30T10:02:00+02:00

- [x] Created and linked `docs/G1_E88CC_KOREN_ONE_POINT_NORMALIZATION_SENSITIVITY_REV0_1.md` and `analysis/xlr/e88cc_koren_one_point_normalization.py`.
- [x] Compared the third-party JJ-E88CC Koren model with JJ's official published typical point (90 V, −1.3 V, 15 mA, 12.5 mA/V, 2.6 kΩ, μ=33).
- [x] Calculated the one-point KG1 normalization: 196.7 → 173.4386 to force 15.000 mA at that single point.
- [x] Re-solved the candidate 180 V / 10 kΩ / ideal 16.2272 mA-tail differential pair and 10 kΩ cathode-follower DC points using both original and normalized model parameters.
- [x] Found the normalized model still predicts gm=12.978 mA/V (+3.82%), rp=2.704 kΩ (+4.02%) and μ=35.097 (+6.36%) at the JJ typical point. This is a one-point sensitivity result, not curve validation.
- [ ] Digitize multiple JJ plate and transfer curves, quantify graph-reading uncertainty, fit only a subset and assess residuals on independent points.
- [ ] Re-run nonlinear THD, mismatch, output-impedance and headroom calculations only after the tube model has defensible multi-point validation; replace the ideal tail source separately.
- [ ] No script execution/read-back verification, LTspice/SPICE simulation, Monte Carlo, physical measurement, safety review, component selection, PSU architecture selection, topology approval or G1 closure is claimed.

Analytical one-point normalization only. The original and normalized parameter sets remain sensitivity cases; neither is selected as the design model. G1 remains OPEN.


## G1 ECC88 curve-digitization and Koren-validation preparation — 2026-11-30T10:06:43+02:00

- [x] Opened the official JJ Electronic E88CC datasheet and confirmed its published typical point and the presence of plate-characteristic curves (grid bias −1 V through −6 V) and transfer curves at 60 V, 90 V and 120 V.
- [x] Created and linked `docs/G1_E88CC_CURVE_DIGITIZATION_AND_KOREN_VALIDATION_PROTOCOL_REV0_1.md`, defining source preservation, axis calibration, point uncertainty, curve-wise validation split and model acceptance review.
- [x] Created and linked `analysis/xlr/fit_e88cc_koren_from_digitized_curves.py`, a weighted SciPy Koren fitting and independent-validation utility.
- [ ] Obtain the original JJ PDF bytes in the calculation runtime (the available browser rendering exposed a raster screenshot, but direct download failed due to runtime DNS resolution); preserve its SHA-256 and digitize actual curve coordinates.
- [ ] Populate the digitized CSV with plate and transfer points and graph-reading uncertainties; reserve independent curves/regions for validation.
- [ ] Execute the fit utility, review parameter identifiability and validation residuals, and compare local gm/rp with curve slopes in the proposed operating regions.
- [ ] No curve coordinates were entered, no fit was run, no model was validated, and no LTspice/SPICE simulation, Monte Carlo, physical measurement, safety review, component selection, PSU architecture selection, topology approval or G1 closure occurred.

The model-validation work is at procedure/tooling stage only. The original and one-point-normalized Koren parameter sets remain unselected sensitivity cases; G1 remains OPEN.


## JJ Electronic E88CC / 6922 datasheet Markdown transcription — 2026-11-30T10:10:11+02:00

- [x] Opened the official two-page JJ Electronic E88CC/6922 PDF and transcribed its identification, pin connections, heater data, typical operating point, limiting values, capacitances and mechanical drawing callouts into `docs/datasheets/JJ_E88CC_6922_DATASHEET_TRANSCRIPTION.md`.
- [x] Described the transfer and plate-characteristic graph axes, curve families and labels without inventing numerical curve coordinates.
- [x] Added the datasheet transcription to the repository README index.
- [x] Recorded source URL, page count, transcription method, limitations and the fact that the source PDF revision/date and SHA-256 were not available from the retrieved document/runtime.
- [ ] Obtain and archive the original PDF bytes with a SHA-256 checksum when repository source-file archival is available; preserve the manufacturer's PDF as the primary authority.
- [ ] Digitize the actual plate and transfer curves using the existing protocol; the Markdown transcription is not a curve-digitization dataset.
- [ ] No Koren fit, model validation, circuit simulation, physical measurement, safety review, topology approval or G1 closure is claimed.

This is a manufacturer-data transcription only. It does not approve any E88CC operating point or project design choice. G1 remains OPEN.


## JJ E88CC datasheet transcription pinout correction — 2026-11-30T10:11:18+02:00

- [x] Rechecked the manufacturer's page-1 base diagram and cross-checked E88CC/6922 pin functions against established tube-base references.
- [x] Corrected the initial Markdown transcription: pins 4 and 5 are the heater terminals; pin 9 is the internal electrostatic screen, not a heater terminal or heater centre tap.
- [x] Clarified the primed triode section on pins 1–3 (a′, g′, k′) and unprimed section on pins 6–8 (a, g, k).
- [x] Updated the transcription's verification record to disclose the correction.
- [ ] Before any socket wiring or PCB footprint is released, verify the manufacturer's base diagram, pin numbering/view orientation and the actual tube/socket documentation as part of the design review.

This correction supersedes the pin-9 heater assignment in the initial transcription. No circuit wiring or heater design has been approved or changed. G1 remains OPEN.


## Active ECC88 XLR heater-reference startup/H-K calculation — 2026-11-30T10:12:04+02:00

- [x] Revisited the candidate differential-pair and follower cathode voltages against the JJ E88CC asymmetric H-K limits.
- [x] Included the peak excursion of a balanced 6.3 V RMS AC heater waveform about its midpoint: ±4.455 V.
- [x] Included a conservative startup boundary with heater energized and cathode at 0 V.
- [x] Derived a provisional common DC heater-reference interval of −11.85 V to +55.55 V for the stated candidate cathode range and startup boundary.
- [x] Calculated the maximin midpoint reference of approximately +21.85 V, giving approximately 33.70 V nominal margin to each H-K polarity limit under the stated assumptions.
- [x] Recorded the calculation in `docs/G1_ACTIVE_ECC88_XLR_HEATER_REFERENCE_STARTUP_SCREEN_REV0_1.md`, indexed it in README and cross-linked the active ECC88 operating-point note.
- [ ] Confirm JJ's interpretation of H-K limits under AC conditions; the two-page datasheet does not state whether the limits are DC, RMS AC or peak AC.
- [ ] Model heater-reference ripple/ramp, B+ startup and cathode trajectories, winding imbalance, tolerances and single faults.
- [ ] Calculate actual transformer winding RMS current/regulation/thermal behavior and insulation requirements after the heater partition is defined.
- [ ] No heater winding, reference circuit, transformer, topology or PSU architecture is selected or approved; no SPICE simulation, physical measurement or qualified safety review has occurred.

This is an analytical constraint calculation only. The previous static +21.07 V optimum is superseded by the AC/startup-inclusive +21.85 V candidate. G1 remains OPEN.

## G1 active ECC88 heater-reference single-fault envelope — 2026-11-30T10:17:33+02:00

- [x] Created `docs/G1_ACTIVE_ECC88_XLR_HEATER_REFERENCE_FAULT_ENVELOPE_REV0_1.md` and reproducible calculation `analysis/xlr/ecc88_heater_reference_fault_envelope.py`.
- [x] Executed the analytical calculation: 6.3 V RMS balanced heater end peak is 4.45477 V; allowable reference interval remains −11.84733 V to +55.54523 V for the stated candidate cathode/startup envelope.
- [x] Calculated reference-loss/grounded case (0 V): limiting cathode-positive H-K stress 108.15267 V, margin 11.84733 V.
- [x] Calculated illustrative +60 V stuck-high case: startup heater-positive H-K stress 64.45477 V, exceeding the stated 60 V limit by 4.45477 V.
- [x] Calculated illustrative −15 V stuck-low case: maximum-signal cathode-positive H-K stress 123.15267 V, exceeding the stated 120 V limit by 3.15267 V.
- [ ] Replace illustrative fault voltages with fault states derived from an actual heater-reference schematic and component open/short analysis; no reference circuit is selected.
- [ ] Add winding imbalance, mains/regulation tolerance, reference ripple/ramp, cathode transient bounds and tube spread; confirm JJ interpretation of AC H-K ratings.
- [ ] No SPICE/LTspice simulation, Monte Carlo, physical measurement or qualified safety review has occurred. G1 remains OPEN.

Analytical voltage-boundary calculation only. The 0 V loss-of-elevation case passes this limited screen; the illustrative high/low faults do not. No topology or safety approval is implied.

## G1 ECC83S line-stage 5 V RMS internal-swing screen — 2026-11-30T10:21:50+02:00

- [x] Re-executed the repository quasi-static ECC83S Koren phase solver and searched the input level for 5.000 V RMS follower output into the existing 50 kΩ internal stress load.
- [x] Calculated 0.39785 V RMS first-triode grid drive, 0.4880% H2–H10 THD, follower Vgk range −1.0023 V to −0.5399 V, gain-stage plate range 203.647–218.836 V, and follower cathode range 73.627–87.765 V.
- [x] Recorded the result and limitations in `docs/G1_ECC83S_LINE_STAGE_5V_INTERNAL_SWING_SCREEN_REV0_1.md`.
- [ ] Validate the ECC83S model over the complete signal trajectory and run the complete tone/line/output circuit in LTspice with the 10 kΩ connector load and actual feedback boundaries.
- [ ] Recalculate maximum-boost headroom after the exact passive tone network and potentiometer tracks are defined.
- [ ] No SPICE simulation, Monte Carlo, physical measurement or performance verification has occurred. G1 remains OPEN.

The 0.4880% result is an internal-node, 50 kΩ-load quasi-static model result, not a measured or directly comparable connector THD result. It is a substantial distortion warning; no architecture choice is made.


## Latest G1 calculation continuation — 2026-11-30T10:45:00+02:00

- [x] Refined the LL1970 candidate's constant-V/f low-frequency screen and complete primary/secondary winding copper resistance referred to the differential output in docs/G1_XLR_DIFFERENTIAL_DRIVER_CALCULATIONS_REV0_1.md revision 0.2.
- [x] Added an integrated ECC83S line-stage source/tone-extrema nonlinear screen in docs/G1_ECC83S_LINE_STAGE_GAIN_AND_TONE_EXTREMA_SCREEN_REV0_1.md. For the representative 2.1 V RMS LINE source, the candidate predicts approximately 6.61–6.67 V RMS internal output at tone flat and 13.12–13.25 V RMS at maximum boost, with modelled H2–H10 THD of approximately 0.65–0.68% and 1.42–1.47%, respectively, across the 50 kΩ–1 MΩ load cases. These are internal-node quasi-static model results, not connector-level compliance tests.
- [ ] Exact passive tone-network synthesis, ECC83S manufacturer-curve validation and connector-level integrated THD remain open. No SPICE simulation or physical measurement is claimed.

- [x] Corrected the G5 heater budget to distinguish two E88CC tubes for the LL1970 option from four E88CC tubes for the active differential XLR option: total nominal heater load is 39.06/42.84 VA with EZ81, or 42.26/46.04 VA with GZ34S, respectively. See docs/G5_HEATER_SUPPLY_ANALYSIS.md revision 0.3. These are nominal loads, not transformer ratings.

- [x] Added the reproducibility script analysis/line_stage/ecc83_source_tone_extrema_screen.py for the integrated source/tone-extrema Koren calculation; report links the script. The calculation remains analytical and model-limited, not SPICE or connector-level verification.


## Conservative XLR output-impedance target — 2026-11-30T10:50:31+02:00

- [x] User delegated engineering choices to the assistant to advance the design toward the approved requirements.
- [x] Selected a conservative XLR working target of ≤60 Ω per leg and ≤120 Ω differential from 20 Hz to 20 kHz, leaving 20% margin to PERF-007's 150 Ω limit under either plausible measurement interpretation.
- [x] Calculated a preliminary scalar feedback requirement T ≥0.50 from the existing 88.5–90 Ω per-leg / 177–180 Ω differential open-loop estimate.
- [x] Created `docs/G1_XLR_OUTPUT_IMPEDANCE_CONSERVATIVE_TARGET_SCREEN_REV0_1.md` and recorded D-022.
- [ ] Define the actual differential/common-mode feedback circuit; run LTspice loop-gain, stability and output-impedance analyses across tube/component/load variation.
- [ ] Validate the ECC88 model and replace the ideal tail source.
- [ ] Measure per-leg and differential output impedance on hardware.
- [ ] No simulation, measurement, safety review, output topology freeze or G1/G4 closure occurred.

The target is an engineering design basis under delegated authority, not a verified circuit result. G1 remains OPEN.


## Line-stage candidate disposition — 2026-11-30T10:52:03+02:00

- [x] Under the user's delegated engineering authority, rejected the present unbypassed ECC83S gain-stage plus cathode-follower candidate as the final design baseline; retained it only as a reference.
- [x] Recorded D-023. The decision is based on the analytical model warning of 0.09885% H2–H10 THD at 1 V RMS and 0.50165% at 5 V RMS at the internal follower node. These are not connector-level results and the tube model remains unvalidated.
- [ ] Develop and calculate a lower-distortion tube-only line-stage candidate with explicit feedback boundaries, tone-network loading and connector-level output tests.
- [ ] Validate the JJ ECC83S model and compare with manufacturer curves before using its distortion estimates as definitive.
- [ ] No requirements changed; no SPICE simulation, physical measurement, safety review or G1 closure occurred.

The existing ECC83S circuit remains a useful analytical reference, but is no longer the preferred final line-stage candidate. G1 remains OPEN.


## RCA ECC99 output-stage analytical screen — 2026-11-30T10:56:22+02:00

- [x] Evaluated the 8192-phase quasi-static JJ ECC99 Koren equations in Python/NumPy/SciPy at 1 kHz with 10 kΩ output load; the committed script is a reproducibility artifact and has not been separately executed from a checkout.
- [x] Selected a working RCA output candidate: one ECC99 triode per channel, B+=250 V, Rk=5.6 kΩ, grid reference +96 V, nominal current 17.85 mA, 220 µF output coupling.
- [x] Calculated H2–H10 THD: 0.00858% at 1 V RMS and 0.04315% at 5 V RMS. The 1 V result is below the 0.01% target but has narrow margin; it is not system-level compliance.
- [x] Calculated first-order output impedance ≈103.9 Ω magnitude at 20 Hz including the 220 µF coupling capacitor; estimated coupling-only loss ≈0.00022 dB at 10 Hz.
- [x] Recorded D-024 and added the calculation report/script.
- [ ] Define unused triode termination, grid stopper/return, heater reference, output DC monitor and fail-safe mute in the complete schematic.
- [ ] Execute the committed script from a clean checkout and confirm exact reproducibility; validate the ECC99 model over the signal trajectory; run LTspice AC/transient/FFT/noise and tolerance analysis; then verify by hardware measurement.
- [ ] Complete thermal, stored-energy, heater-cathode and single-fault safety review.
- [ ] No simulation, physical measurement, safety review or G4/G1 closure occurred.

The candidate is promising, but its narrow modelled 1 V THD margin makes upstream distortion allocation and model validation essential. G1/G4 remain OPEN.


## RCA ECC99 parallel-section output candidate — 2026-11-30T10:58:39+02:00

- [x] Compared the D-024 single-section candidate with a parallel-section cathode follower using 22 Ω individual cathode ballast and a 2.8 kΩ common cathode return.
- [x] Selected the parallel-section candidate as the preferred working design under delegated authority and recorded D-025, superseding D-024 as preferred candidate.
- [x] Calculated H2–H10 THD of 0.00621% at 1 V RMS and 0.03116% at 5 V RMS, at 1 kHz into 10 kΩ.
- [x] Calculated first-order output impedance ≈69.43 Ω magnitude at 20 Hz including the 220 µF coupling capacitor.
- [x] Calculated stereo B+ current ≈71.38 mA; heater load remains 1.60 A / 10.08 VA.
- [ ] Verify section mismatch/current sharing, model accuracy, thermal behavior and component tolerances; execute the committed script from a clean checkout.
- [ ] Run LTspice AC/transient/FFT/noise analysis; measure hardware; complete DC-fault, stored-energy, heater-cathode and single-fault safety review.
- [ ] No simulation, physical measurement, safety review, or G1/G4 closure occurred.

The parallel candidate improves calculated THD and impedance margin but increases the RCA stage B+ allocation by approximately35.7mA stereo versus D-024. Reconcile this in the complete rectifier/transformer budget; PSU architecture remains unselected.


## Updated tube complement and B+ envelope — 2026-11-30T10:59:52+02:00

- [x] Reconciled the current preferred RCA D-025 and active XLR D-022 candidates into the tube-complement and G5 power estimates.
- [x] Updated the tube complement to four ECC83S, eight E88CC, two ECC99 and two 6E5 plus one rectifier (17 total glass devices).
- [x] Updated audio/indicator heater load to 36.54 VA; total nominal heater load is 42.84 VA with a separate EZ81 winding or 46.04 VA with a separate GZ34S winding.
- [x] Recalculated the preferred architecture's preliminary B+ DC current envelope to 201.97–221.47 mA, using the active XLR stage's modelled 66.8–78.2 mA range and the parallel ECC99 RCA stage's 71.38 mA.
- [x] Identified that EZ81 examples no longer support the current load envelope; GZ34S remains the leading candidate but has only 28.53 mA nominal margin to its cited 250 mA examples at 2×300/400 V conditions.
- [x] Deferred the optional 0D3/VR150 branch: the estimated total would be 208.78–251.36 mA, with no adequate rectifier margin.
- [ ] Recalculate actual rail-by-rail current and DC power from complete schematics; determine B+ secondary voltage, transformer RMS current/VA, rectifier peak currents, first capacitor and effective series resistance.
- [ ] No rectifier, PSU topology, transformer, reservoir capacitor or hardware safety design is selected. G1/G5 remain OPEN.


## G1 system architecture reconciliation — 2026-11-30T11:01:20+02:00

- [x] Updated the G1 architecture diagram and routing recommendations to reflect D-022 active ECC88 XLR and D-025 parallel ECC99 RCA candidates.
- [x] Marked the former ECC83S line-stage circuit as rejected under D-023; replacement line-stage circuit remains open.
- [x] Updated system-level current/heater summaries to the revised 201.97–221.47 mA B+ and 36.54 VA audio/indicator heater envelope.
- [x] Fetched the revised G1 architecture and README index after the repository writes.
- [ ] Design the actual active XLR differential feedback network and prove gain, output impedance and stability.
- [ ] Synthesize the exact passive tone network and calculate its loaded response with the replacement line-stage input.
- [ ] Complete replacement line-stage design and integrated source/gain/THD/noise/headroom budget.
- [ ] No complete schematic, SPICE simulation, physical measurement, safety review or G1 closure occurred.


## G1 architecture reconciliation correction — 2026-11-30T18:08:55+02:00

- [x] Reconciled `docs/G1_SYSTEM_ARCHITECTURE.md` through revision 0.25; committed and re-fetched the document.
- [x] Marked the former +9.36 dB RCA / +9.98 dB XLR connector-gain figures as superseded because they rely on the D-023-rejected ECC83S line stage and obsolete XLR gain assumptions.
- [x] Cross-checked the integrated 201.97–221.47 mA B+ / 36.54 VA heater sum and found that it includes the rejected line-stage allocation (5.676 mA / 3.78 VA). Corrected current known-load subtotals to 196.29–215.79 mA B+ and 32.76 VA heaters, both excluding the replacement line/tone stage.
- [ ] Design the replacement tube-only line/tone recovery stage and calculate its B+ current, heater load, gain, input admittance, headroom and distortion.
- [ ] Recalculate the complete source-to-output gain/headroom budget with D-022/D-025 and the replacement line stage.
- [x] Updated `docs/G1_INTEGRATED_LINE_STAGE_AND_POWER_RECONCILIATION.md` to revision 1.1 and `docs/G1_SOURCE_AND_GAIN_BUDGET.md` to revision 0.14. Added a conditional +10.0 dB connector-gain target and active gain-allocation arithmetic; the exact gain remains unverified until the replacement line stage and XLR feedback network are designed. Added a conditional 250 V / 180 V rail-current and DC-power schedule: 89.476–89.576 mA / 22.369–22.394 W on 250 V; 106.814–126.214 mA / 19.227–22.719 W on 180 V; total 41.596–45.113 W. Replacement line-stage load remains excluded.
- [ ] Complete the remaining G1 interface/power evidence review and recalculate source-to-output gain after replacement-stage and XLR feedback candidates exist.

No G1 gate closure, complete circuit, SPICE simulation, physical measurement, transformer sizing or qualified safety review is claimed.


## G1 D-026 line-stage candidate and updated power reconciliation — 2026-11-30T18:52:25+02:00

- [x] Calculated and recorded D-026: two ECC83S common-cathode gain stages plus ECC83S cathode follower inside global negative feedback. Provisional values: 250 V, 68 kΩ / 2.26 kΩ gain stages, 40.2 kΩ follower cathode resistor at +80 V grid reference, 30.0 kΩ / 22 µF global feedback, with 22 pF local compensation across the second-stage grid and plate.
- [x] Ideal-source quasi-static active gain +22.644 dB into 100 kΩ; MNA gain +22.586 dB nominal / +22.517 dB stress. H2–H10 quasi-static model THD 0.002390% at 1.073 V RMS and 0.012093% at 5.365 V RMS; 512- and 1024-phase results agree. Small-signal MNA predicts 10 Hz–50 kHz response of 0 to −0.368 dB nominal / 0 to −0.155 dB stress; phase margin 85.80° / 72.29° and gain margin 29.24 / 22.26 dB. This is not SPICE or physical validation.
- [x] Reconciled gain: +10.012 dB ideal-source quasi-static, +9.954 dB nominal MNA and +9.885 dB stress MNA conditional RCA connector gain using the provisional T-pad, tone-flat and D-025 transfer of −0.612 dB. Carry −0.612 dB as the D-022 XLR closed-loop transfer target; XLR feedback remains undesigned.
- [x] Updated candidate load budget: 250 V 96.590–96.690 mA / 24.148–24.173 W; 180 V 106.814–126.214 mA / 19.227–22.719 W; total 203.404–222.904 mA / 43.374–46.891 W. Audio/indicator heater load 40.32 VA; rectifier heater totals remain separate.
- [x] Created D-026, the line-stage candidate report and calculation script; added report/script links to README. Updated architecture to revision 0.33, integrated reconciliation to revision 1.6, source/gain note to revision 0.17, tube complement/power budget to revision 1.3, G5 rectifier comparison to revision 0.9, G5 heater analysis to revision 0.4, G3 tone-load analysis to revision 0.12, and G1 remaining-work review to revision 0.7. Candidate report: `docs/G1_ECC83S_GLOBAL_FEEDBACK_LINE_STAGE_CANDIDATE_REV0_4.md`; MNA report: `docs/G1_ECC83S_GLOBAL_FEEDBACK_AC_MNA_REV0_3.md`.
- [ ] Execute the committed calculation script from a repository checkout and independently review its output; current analytical calculations were performed interactively in Python, and the script was fetched for content inspection but not executed from checkout.
- [x] Updated the G3 tone-network load screening: the MNA effective input capacitance is 8.162 pF nominal / 18.018 pF stress at 1 kHz, and 8.323 pF / 18.661 pF at 50 kHz. Use 1 MΩ || 8.16 pF nominal and 1 MΩ || 18.02 pF stress; retain 35.9 pF as a historical stress case for the rejected D-023 circuit. This remains a lumped MNA estimate, not the full layout-dependent input admittance.
- [x] Amended D-026 decision record with the corrected input-admittance reference plane and current G3/G1 report links.
- [x] Created `docs/G1_ECC83S_GLOBAL_FEEDBACK_AC_MNA_REV0_3.md` and `analysis/line_stage/ecc83_global_feedback_ac_mna.py`. The model includes triode capacitances, coupling networks, source/grid stoppers, lumped stray/output capacitance and 22 pF stage-2 compensation. Return-ratio determinant identity residual is below 2e−10 at checked frequencies. No LTspice/SPICE run is claimed.
- [ ] Run actual LTspice analysis including parasitics, full feedback-loop stability, exact passive tone/DIRECT network, D-025 RCA or D-022 XLR output stage, load/cable envelope and power-supply impedance.
- [ ] Validate the ECC83S Koren model against JJ manufacturer curves across the actual operating trajectories; perform tolerance/tube-spread analysis and physical measurements later.

D-026 is an engineering-selected working candidate under delegated authority, not a frozen schematic or user-approved gate closure. G1 remains OPEN. No SPICE simulation, physical measurement or qualified safety review is claimed.


## G1 gate-scope correction — 2026-11-30T20:48:00+02:00

- [x] Compared the G1 exit definition in `docs/ARCHITECTURE_AND_WORKFLOW.md` against the G1 scope boundary and continuation order in `docs/G1_SYSTEM_ARCHITECTURE.md` revision 0.33 and the blocker list in `docs/G1_REMAINING_WORK_REVIEW.md` revision 0.7.
- [x] Found and corrected a scope inconsistency: detailed G3 tone synthesis, G4 XLR feedback/CMRR/load design, G5 transformer/heater design, G6 qualified safety review and G7/G8 integrated simulation had been listed as G1 exit blockers despite being assigned to later gates.
- [x] Updated `docs/G1_REMAINING_WORK_REVIEW.md` to revision 0.8, separating G1 exit evidence from downstream dependencies.
- [x] Updated `docs/G1_SYSTEM_ARCHITECTURE.md` to revision 0.34 and aligned its immediate continuation sequence with the staged gate definitions.
- [ ] Complete the actual G1 evidence package: coherent functional diagram, source/load interface schedule, conditional source/gain budget, rail-separated B+/heater budget, cross-document consistency and explicit user gate approval.

This is a workflow/document-control correction only. No technical requirement, circuit topology, component value or approval status was changed. No simulation, measurement, transformer sizing or safety review was performed.


## G1 conditional source-to-output budget update — 2026-11-30T20:48:00+02:00

- [x] Recalculated the conditional RCA connector gain from D-026 nominal/stress MNA gains, the provisional 6.02 dB maximum-volume T-pad loss, 6.00 dB tone-flat/DIRECT reference loss and D-025 −0.612 dB transfer: +9.954 dB nominal and +9.885 dB stress.
- [x] Propagated the gain through the 0.50 V, 2.00 V and 2.10 V LINE scenarios and the existing MM/MC reference phono output cases.
- [x] Kept the D-022 XLR −0.612 dB closed-loop transfer as a target only; no XLR connector gain is claimed.
- [x] Recorded equations, assumptions, source cases and limitations in `docs/G1_SOURCE_AND_GAIN_BUDGET.md` revision 0.18.
- [ ] Continue G1 interface schedule and rail-separated power reconciliation; assemble the architecture approval package.

These are conditional gain-allocation calculations, not integrated circuit simulation, connector measurement, or PERF-002/PERF-005 compliance evidence. No requirement or topology approval changed.


## G1 architecture decision package — 2026-11-30T21:05:00+02:00

- [x] Created `docs/G1_ARCHITECTURE_DECISION_PACKAGE.md` revision 0.1, consolidating functional signal/control architecture, interface schedule, conditional source-to-output gain, rail-separated B+/heater candidate loads, architecture alternatives, risks and G1 decision requests.
- [x] Carried the user's separate supply-architecture instruction as a dedicated preamplifier PSU, not shared with a power amplifier. Clarified that PH-005 separately requires a filtered PHONO branch, while the PHONO rectifier/transformer partition remains a G2/G5 comparison.
- [x] Updated `docs/G1_SYSTEM_ARCHITECTURE.md` to revision 0.35 to remove ambiguity between the dedicated preamplifier PSU and the unresolved internal PHONO rectifier split.
- [x] Added the package to the README index.
- [ ] Complete cross-document final audit and submit G1 for explicit user approval.

The package preserves D-022/D-025/D-026 as engineering-selected working candidates, not frozen circuits. The +9.954 dB nominal / +9.885 dB stress RCA allocations remain conditional; XLR transfer remains a target only. The 203.404–222.904 mA B+ and 40.32 VA audio/indicator heater figures remain candidate load sums, not transformer ratings. No LTspice/SPICE simulation, physical measurement, transformer sizing, qualified safety/EMC assessment or gate approval was performed.


## G1 exit-evidence mapping — 2026-11-30T21:05:00+02:00

- [x] Updated `docs/G1_REMAINING_WORK_REVIEW.md` to revision 0.9 with an evidence map for all six G1 exit criteria against the consolidated architecture package.
- [x] Cross-checked the package against the approved requirements matrix, architecture/workflow gate definition, decision register through D-026, conditional source/gain note, integrated rail/power reconciliation and candidate tube/heater schedule.
- [x] Independently re-evaluated gain conversion/source propagation, rail current/power arithmetic and heater VA sums: +9.954 dB nominal / +9.885 dB stress RCA allocation; 203.404–222.904 mA and 43.374–46.891 W across the provisional 250 V/180 V domains; 40.32 VA audio/indicator heaters.
- [x] Confirmed the dedicated preamplifier PSU interpretation and retained the internal PHONO rectifier/transformer split as unresolved G2/G5 work.
- [ ] User review and explicit G1 architecture approval remain outstanding.

This is document/equation cross-checking only. No integrated simulation, physical measurement, transformer sizing, qualified safety/EMC assessment or gate approval was performed.


## G2 LL1941 loaded MC SUT screen — 2026-11-30T21:09:00+02:00

- [x] Inspected the G2 MM/MC analyses, RIAA synthesis, MM operating-point candidate, LTspice-compatible netlist, requirements and decision register after G1 approval (D-027).
- [x] Independently reconstructed the buffered N1 network as a complex AC nodal model using the integrated candidate values and load. Reproduced −20.1518 dB absolute transfer at 1 kHz and 0.03718 dB maximum normalized error over 10 Hz–50 kHz. This is analytical cross-checking, not SPICE or measurement.
- [x] Created `docs/archive/G2_LL1941_LOADED_MC_SUT_SCREEN_REV0_1.md` and `analysis/phono/ll1941_loaded_screen.py`, including LL1941 primary/secondary winding DCR, reflected cartridge loading, loaded gain, reference phono/system levels and a limited thermal-noise screen.
- [x] Corrected the prior ideal-ratio SUT gain estimates using LL1941 DCR. With 47 kΩ secondary load, the first-order effective cartridge loads are 186.0 Ω at 1:16 and 46.5 Ω at 1:32. The 1:16 case satisfies both cited cartridge loading recommendations; 1:32 is not suitable for the Denon DL-103's ≥100 Ω recommendation.
- [x] Cross-checked the E88CC MM input Miller estimate against JJ typical capacitances (Cgk=3.1 pF, Cga=1.4 pF) and the third-party Koren model values (3.7 pF, 2.3 pF): first-order estimates are 31.24 pF and 49.93 pF respectively, or 81.2 pF / 99.9 pF including the candidate 50 pF fixed allowance. The earlier description of 99.9 pF as nominal was incorrect; it is the Koren-parameter estimate.
- [ ] Complete MM input-capacitance allocation and validate the E88CC model over the operating/signal trajectory.
- [ ] Complete nonlinear overload/headroom analysis through all MM/MC stages, especially the 1:32 Quintet Red case.
- [ ] Complete input-referred tube-noise and hum analysis; current SUT noise figures exclude the active phono stage and RIAA weighting.
- [ ] Obtain/confirm LL1941 loaded frequency-response/equivalent-circuit parameters; the catalogue response is specified for a 10 Ω source and open-circuit secondary, not this loaded cartridge application.
- [ ] Complete active tube MC versus SUT noise/headroom comparison and PHONO supply ripple/coupling analysis.

No LTspice/SPICE simulation, physical transformer measurement, hardware noise measurement, qualified safety review or G2 gate approval occurred. Existing circuit values and topologies remain engineering proposals.


## G2 direct active MC noise budget — 2026-11-30T21:10:00+02:00

- [x] Created `docs/G2_ACTIVE_MC_NOISE_BUDGET_SCREEN_REV0_1.md` and `analysis/phono/active_mc_noise_budget.py` to quantify cartridge source thermal noise, the active-stage input-noise ceiling for 1 dB / 3 dB added-noise penalties, and required additional MC gain ahead of the existing MM/RIAA chain.
- [x] Calculated the additional active gain needed for the 2 V system reference: 25.14 dB for the 0.3 mV DL-103 and 20.70 dB for the 0.5 mV Quintet Red, using the provisional +10 dB line gain and existing +41.34 dB MM/RIAA candidate.
- [x] Derived 1 dB added-noise screens of 0.4095 nV/√Hz (DL-103) and 0.1713 nV/√Hz (Quintet Red). No tube-noise prediction is claimed; direct active MC remains open pending validated noise evidence.
- [x] Updated `docs/G2_MC_TOPOLOGY_COMPARISON.md` to revision 0.5 so its earlier ideal-ratio LL1941 output figures are explicitly superseded by the loaded DCR screen.
- [ ] Execute both committed calculation scripts from a clean checkout and independently inspect their output. A clean clone was attempted in this runtime but blocked because DNS could not resolve github.com; no checkout execution is claimed.
- [ ] Develop a justified E88CC/ECC88 noise model or obtain physical input-noise measurements; compare complete RIAA-weighted active and SUT noise.
- [ ] Complete phono overload, RIAA tolerance, supply-ripple and loading analysis.

No LTspice/SPICE simulation, physical noise measurement, qualified safety review or G2 gate approval occurred.


## G2 E88CC input-capacitance correction — 2026-11-30T21:10:00+02:00

- [x] Identified and corrected an interpretation error: the 49.9 pF Miller estimate used the third-party Koren model capacitances, not the JJ manufacturer typical capacitances.
- [x] Recalculated the first-order Miller estimate at 19.1 V/V using JJ typical Cgk=3.1 pF and Cga=1.4 pF: 31.24 pF. The Koren-parameter estimate remains 49.93 pF. With 50 pF fixed input capacitance, the corresponding totals are 81.2 pF and 99.9 pF.
- [x] Created corrected LL1941 report revision 0.2, updated MM operating-point report to revision 0.3, MM analysis to revision 0.7 and MC comparison to revision 0.6. Updated README to point to the corrected report.
- [ ] Establish actual input-capacitance budget including socket, relay, grid stopper and wiring, then verify by measurement on hardware.
- [ ] Validate E88CC Koren capacitance and current parameters against manufacturer curves; datasheet capacitances are typical values without stated tolerances.

This correction supersedes the earlier status wording that called 99.9 pF the nominal estimate. No circuit value, requirement or design approval was changed.


## G2 E88CC heater-cathode rating correction — 2026-11-30T21:10:00+02:00

- [x] Cross-checked the JJ E88CC heater-cathode polarity limits against the official manufacturer datasheet: cathode positive relative to heater maximum 120 V; cathode negative relative to heater maximum 60 V.
- [x] Found a material violation in the MM proposal: E88CC input cathode ≈2.45 V with +80 V heater elevation gives Vk−Vh≈−77.55 V, exceeding the negative limit by 17.55 V. The earlier statement that all nominal H-K differences were compliant was incorrect.
- [x] Replaced the +80 V heater-elevation proposal with a +40 V static working candidate, while keeping the +80 V follower grid-bias reference electrically separate. Calculated nominal Vk−Vh for all four phono triode sections and a center-referenced 6.3 V RMS heater-waveform peak screen; worst E88CC input magnitude is approximately 42.0 V against the 60 V limit.
- [x] Updated `docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md` to revision 0.4, `docs/G2_MM_PHONO_STAGE_ANALYSIS.md` to revision 0.8, `docs/G2_MM_INTERSTAGE_BUFFER_COMPARISON.md` to revision 0.4, and clarified that the LTspice netlist's 80 V VREF is grid bias only, not heater elevation.
- [ ] Complete heater supply topology, startup/shutdown waveforms, loss-of-reference, open/short heater, B+ sequencing and single-fault analysis before treating the +40 V candidate as compliant.
- [ ] Recheck the heater reference against the complete preamplifier tube complement and separate heater domains.

This correction invalidates the former +80 V MM heater-elevation proposal. The +40 V value is an engineering candidate only; it is not a user-approved design decision or a qualified safety clearance.


## G2 MM cartridge loading response screen — 2026-11-30T22:20:33+02:00

- [x] Created `docs/G2_MM_CARTRIDGE_LOADING_RESPONSE_REV0_1.md` and reproducible `analysis/phono/mm_cartridge_loading_response.py`.
- [x] Calculated the E88CC input Miller-capacitance estimates using JJ typical capacitances (31.24 pF) and the unvalidated Koren capacitances (49.93 pF); including the candidate's assumed 50 pF fixed shunt gives 81.24 pF and 99.93 pF respectively. Neither is a guaranteed maximum.
- [x] Calculated the representative Ortofon 2M Red series-RL / 47 kΩ-parallel-C response for 150, 200, 250 and 300 pF total capacitance over 20 Hz–20 kHz. At 20 kHz, the model gives −5.774, −6.785, −8.025 and −9.302 dB relative to 1 kHz respectively; the loaded peak rises to approximately +0.995 dB at 300 pF.
- [x] Cross-checked the undamped LC resonance by the closed-form equation and reran the 100,001-point logarithmic sweep independently in Python. No SPICE or physical measurement was performed.
- [ ] Define the intended MM cartridge compatibility envelope and actual cable/arm capacitance; calculate practical switched-capacitor values and tolerance/parasitic sensitivity.
- [ ] Integrate cartridge source loading with the complete RIAA transfer and perform MM noise and overload/headroom calculations.

The loading calculation is an analytical lumped R-L-C screen only. It does not change requirements, approve an input capacitance or loading value, or close G2.


## G2 MM input thermal-noise screen — 2026-11-30T22:22:04+02:00

- [x] Created `docs/G2_MM_INPUT_THERMAL_NOISE_REV0_1.md` and reproducible `analysis/phono/mm_input_thermal_noise.py`.
- [x] Calculated the passive input-node thermal noise using the 1.3 kΩ / 700 mH cartridge proxy, 49.3 kΩ shunt load, 2.2 µF coupling capacitor, 1 MΩ grid leak and both 81.24 pF / 99.93 pF input-capacitance estimates.
- [x] Integrated each resistor contribution over 20 Hz–20 kHz at 293.15 K: total 2.885 µV RMS and 2.938 µV RMS respectively. The 49.3 kΩ shunt resistor dominates this flat-band input-node result.
- [x] Independently cross-checked the sum of individual noise sources against the equilibrium relation (S_v=4kT\Re\{Z_{th}\}); results agree to numerical precision.
- [ ] Add validated tube input noise and all RIAA/following-stage resistor noise; integrate the complete RIAA-weighted output-noise spectrum.
- [ ] Complete cartridge-envelope overload/headroom calculations.

The result is a passive input-network noise calculation only, not a tube-noise prediction, RIAA-weighted noise result, S/N prediction, SPICE simulation or measurement. G2 remains open.


## G2 E88CC MM input-triode quasi-static headroom screen — 2026-11-30T22:24:00+02:00

- [x] Created `docs/G2_E88CC_MM_INPUT_QUASISTATIC_SCREEN_REV0_1.md` and reproducible `analysis/phono/e88cc_mm_input_quasistatic.py`.
- [x] Solved the 250 V / 100 kΩ / 1.5 kΩ E88CC input-stage Q-point with the project's third-party Koren model: 1.6313 mA, 86.872 V plate, 2.447 V cathode.
- [x] Solved the nonlinear quasi-static plate load line including the AC-coupled 1 MΩ next-stage grid load; calculated H2–H10 THD at the representative 1 kHz MM and loaded SUT signal levels.
- [x] At 5.5 mV RMS (2M Red reference), calculated 0.1050 V RMS plate fundamental and 0.007449% H2–H10 THD. At 55 mV RMS (10× velocity), calculated 1.0502 V RMS and 0.074494% THD; maximum Vgk remains −2.394 V and plate swing is 85.385–88.355 V.
- [x] Screened LL1941 loaded outputs: DL-103 1:16 0.005281%; Quintet Red 1:16 0.010307%; Quintet Red 1:32 0.018590% modelled H2–H10 THD.
- [x] Cross-checked the Fourier calculation at 4,096 and 8,192 phase points; the reported THD values agree to the displayed precision.
- [ ] Couple the first-stage result to the E88CC follower and complete passive RIAA network; check downstream overload at the full groove-velocity/frequency envelope.
- [ ] Validate the E88CC Koren model against multiple JJ curves before relying on predicted distortion.

This is a quasi-static third-party-model screen of the first triode only. Grid current, frequency-dependent capacitance, RIAA/following stages, supply dynamics and physical behavior are omitted. No SPICE simulation or measurement was performed; no phono THD target or circuit value is approved.


## G2 E88CC input and RIAA-driver coupled headroom screen — 2026-11-30T22:26:14+02:00

- [x] Created `docs/G2_E88CC_MM_TWO_STAGE_HEADROOM_REV0_1.md` and reproducible `analysis/phono/e88cc_mm_two_stage_headroom.py`.
- [x] Coupled the Koren-model input-triode plate waveform into the E88CC cathode follower, including the 1 kHz magnitude of the existing N1 RIAA input impedance (10.876 kΩ) as a resistive load approximation.
- [x] Calculated H2–H10 distortion and operating envelopes for 2M Red reference/10× velocity and both LL1941 loaded Quintet/Denon reference cases. The 2M Red 50 cm/s case gives 1.0001 V RMS at the follower output, 0.069253% H2–H10 THD, 11.668–12.344 mA follower current and 1.164–1.197 W plate dissipation.
- [x] Cross-checked harmonic results at 4,096 and 8,192 phase points; small-signal gain is approximately 25.194 dB, consistent with the earlier +25.62 dB input-stage / −0.42 dB follower allocation.
- [ ] Replace the 1 kHz resistive load approximation with the full complex N1 network and frequency-dependent model.
- [ ] Continue through the ECC83S post-RIAA stage and final follower, especially under low-frequency RIAA boost and high groove velocity.
- [ ] Validate the E88CC model across JJ curves and include rail/component/tube variation before using THD or dissipation as design predictions.

This remains a two-triode quasi-static third-party-model screen. It is not a full phono overload analysis, SPICE simulation, measurement, or safety assessment.


## G2 integrated MM gain reference-plane correction — 2026-11-30T22:29:22+02:00

- [x] Audited the integrated gain multiplication in `analysis/phono/mm_stage_operating_point.py` and found the E88CC follower output impedance was counted twice: once in the follower gain calculated into the RIAA input impedance and again in the RIAA transfer's 90 Ω Thevenin source.
- [x] Corrected the gain calculation to use the loaded follower output node as the RIAA transfer reference plane. The standalone N1 network result of −20.152 dB with a 90 Ω Thevenin source remains valid; the loaded-node-to-ECC83S-grid transfer for the integrated gain is −20.080 dB.
- [x] Recalculated the stage gains: +25.618 dB input triode, −0.425 dB loaded follower, −20.080 dB RIAA node-to-grid, +36.536 dB ECC83S gain, −0.237 dB final follower. Correct net MM gain: +41.412 dB.
- [x] Corrected the 2M Red reference outputs to approximately 0.6471 V RMS phono and 2.046 V RMS after the provisional +10 dB line gain.
- [x] Propagated the correction through the LL1941 loaded SUT script/report, ideal-ratio MC comparison, and direct-active-MC gain budget. Updated SUT outputs: DL-103 1:16 0.459/1.451 V; DL-103 1:32 0.599/1.895 V; Quintet Red 1:16 0.895/2.831 V; Quintet Red 1:32 1.615/5.107 V (phono/system).
- [x] Recalculated active MC gain recovery: 25.066 dB for DL-103 and 20.629 dB for Quintet Red. Cartridge thermal-noise limits and required total phono gain are unchanged.
- [ ] Execute the exact updated calculation scripts from a clean repository checkout; DNS previously blocked a clean clone. Independently calculated the transfer reference-plane correction and stage derivatives in Python; no LTspice run or physical measurement was performed.

This correction supersedes the earlier integrated +41.34/+41.35 dB gain and dependent output levels. No requirement, topology, or circuit value is approved by this correction.


## G2 integrated MM phono chain 1 kHz screen — 2026-11-30T22:33:00+02:00

- [x] Created `docs/G2_MM_FULL_CHAIN_1KHZ_SCREEN_REV0_1.md` and reproducible `analysis/phono/mm_full_chain_1khz_screen.py`.
- [x] Extended the quasi-static Koren calculation through the E88CC input triode, E88CC RIAA follower, complex linear N1 transfer (H1–H10), ECC83S post-RIAA gain triode and ECC83S final follower.
- [x] Used the corrected loaded-node RIAA transfer (−20.080 dB at 1 kHz), avoiding the previously identified double-count of the follower's 90 Ω output impedance.
- [x] Calculated 2M Red reference phono output 0.6471 V RMS and H2–H10 THD 0.02801%; at 10× 1 kHz input velocity, 6.4683 V RMS and 0.28099% modelled THD.
- [x] Screened LL1941-fed MC cases: DL-103 1:16 0.4587 V RMS / 0.01986%; Quintet Red 1:16 0.8953 V RMS / 0.03876%; Quintet Red 1:32 1.6149 V RMS / 0.06992%.
- [x] Calculated the 2M Red 50 cm/s final follower envelope: 1.688–2.326 mA, 0.301–0.373 W plate dissipation, Vgk −1.024 to −0.517 V; no positive-grid operation or plate clipping in this modelled 1 kHz case.
- [x] Independently repeated the harmonic calculation at 4,096 and 8,192 phase points; phono-output THD agrees to the displayed precision.
- [ ] Replace the fixed-magnitude RIAA input-load approximation with a coupled complex-network model across frequency.
- [ ] Sweep the complete chain for low-frequency RIAA boost/warp and high-frequency groove velocity.
- [ ] Validate the Koren models against multiple JJ curves before relying on predicted THD or dissipation.

This is a 1 kHz quasi-static model screen only. The E88CC Koren model has material typical-point mismatch; the model omits grid current, tube variation, noise, supply dynamics and physical parasitics. No SPICE simulation, nonlinear transient simulation, physical measurement or qualified safety review was performed. No PHONO THD/overload limit or circuit value is approved.


## G2 integrated MM small-signal AC response — 2026-11-30T22:35:59+02:00

- [x] Created `docs/G2_MM_FULL_CHAIN_AC_RESPONSE_REV0_1.md` and reproducible `analysis/phono/mm_full_chain_ac_response.py`.
- [x] Calculated the full linear chain from E88CC input grid through the loaded E88CC follower, N1 network, ECC83S post-gain stage and final follower, including the final 22 µF / 100 kΩ output coupling.
- [x] Corrected reference planes: follower gain is calculated into the complex N1 input impedance; RIAA transfer starts at the loaded follower-output node and does not add a second 90 Ω source.
- [x] Nominal stage response error relative to ideal 3180/318/75 µs RIAA is +0.000 to +0.032 dB from 10 Hz to 50 kHz in the linear model. Corrected 1 kHz gain is +41.412 dB.
- [x] Included the 2M Red 1.3 kΩ / 700 mH source model, 49.3 kΩ load, 50 pF fixed connector capacitance, 2.2 µF input coupling, 1 MΩ grid return and JJ-typical/Koren Miller-capacitance estimates. External cable capacitance required for 150–300 pF total load is calculated.
- [x] At 20 kHz, the normalized cartridge source-to-grid response is −5.776, −6.787, −8.027 and −9.303 dB for 150, 200, 250 and 300 pF total load respectively. The RIAA stage error is separate from this cartridge-loading response.
- [ ] Replace the constant Miller approximation with explicit interelectrode capacitances and frequency-dependent stage loading.
- [ ] Run integrated tolerance and tube gm/rp variation analysis; the current result is nominal only.
- [ ] Validate the Koren models against multiple JJ curves before relying on predicted performance.

No SPICE simulation or physical measurement was performed. The result is a nominal linear analytical screen; tube capacitance tolerances, interelectrode capacitances in all stages, layout parasitics, tube spread, temperature, noise and nonlinear overload are not validated. G2 remains open.


## G2 RIAA-weighted MM input passive-network noise — 2026-11-30T22:38:27+02:00

- [x] Created `docs/G2_MM_INPUT_RIAA_WEIGHTED_NOISE_REV0_1.md` and reproducible `analysis/phono/mm_input_riaa_weighted_noise.py`.
- [x] Solved the cartridge connector and E88CC grid as a two-node admittance network, including cartridge winding R/L, 49.3 kΩ load, 50 pF fixed connector capacitance, cable capacitance, 2.2 µF coupling, 1 MΩ grid resistor and first-order Miller capacitance.
- [x] Propagated the uncorrelated cartridge, 49.3 kΩ and 1 MΩ resistor noise spectra through the full corrected phono-chain AC transfer and integrated 20 Hz–20 kHz at 293.15 K.
- [x] Calculated total output noise of 84.20–86.81 µV RMS (150–300 pF total cartridge load), equivalent to 0.716–0.738 µV RMS referred to the E88CC grid using the 1 kHz gain reference. The 49.3 kΩ load resistor is the largest of the included noise sources.
- [x] Cross-checked the 2-node superposition noise against the independent passive-network equilibrium relation (S_v=4kT\Re\{Z_{th}\}); pointwise results agree to numerical precision.
- [ ] Add noise from N1 RIAA resistors and all tube stages.
- [ ] Establish a defensible tube-noise model and integrate the complete output-noise spectrum before making S/N claims.

This is not a complete MM noise or S/N result: tube noise, RIAA resistor noise, supply hum/ripple, line-stage noise and physical pickup are omitted. No noise target is approved; G2 remains open.


## G2 passive N1 RIAA resistor-noise screen — 2026-11-30T22:40:34+02:00

- [x] Created `docs/G2_MM_RIAA_NETWORK_NOISE_REV0_1.md` and reproducible `analysis/phono/mm_riaa_network_noise.py`.
- [x] Built a four-node complex admittance model of the N1 network and transferred the R1=10.2 kΩ, R2=806 Ω and ECC83S 1 MΩ grid-return resistor noise through the post-RIAA gain stage and final follower.
- [x] Integrated 20 Hz–20 kHz at 293.15 K: R1 7.678 µV RMS, R2 12.030 µV RMS, grid return 0.868 µV RMS; RSS total 14.298 µV RMS at the phono output, equivalent to 0.122 µV RMS at the E88CC input grid using the 1 kHz gain reference.
- [x] Cross-checked the resistor-source superposition against the equilibrium 4kT Re{Zth} result after subtracting the 90 Ω source termination's own thermal noise; results agree to numerical precision.
- [x] Combined the known cartridge/input and N1 resistor contributions: approximately 85.403–87.977 µV RMS at the phono output for 150–300 pF total cartridge loading.
- [ ] Add noise from remaining stage resistors, all tube noise, and the 90 Ω follower's actual tube-noise contribution.
- [ ] Integrate the complete output-noise spectrum and compare against an approved PHONO S/N test condition.

This is still not a complete MM noise or S/N result. Tube noise, other resistor noise, supply hum/ripple, line-stage noise and physical pickup remain omitted. No noise target is approved; G2 remains open.

## G2 MM triode-noise evidence review — 2026-11-30T22:47:53+02:00

- [x] Reviewed JJ E88CC datasheet noise specifications and established that the listed 300 Ω equivalent noise resistance and 4.6 dB noise figure are specified at 45 MHz and 200 MHz in a minimum-noise cascode condition; they are not audio-band specifications for this phono stage.
- [x] Reviewed published audio-band measurements for JJ E88CC and ECC83S. The reported 30 Hz–8 kHz input-referred noise includes white, 1/f and other inherent device noise, but test currents and conditions do not match all four candidate triode operating points; the E88CC sample set also excluded five high-noise sections.
- [x] Reviewed the AES paper abstract reporting flicker-dominated audio-band noise in most tested triodes and an operating-current dependence.
- [x] Recorded applicability limits and the evidence required before assigning a quantitative tube-noise spectrum in `docs/G2_MM_TUBE_NOISE_EVIDENCE_SCREEN_REV0_1.md`.
- [x] Obtained and reviewed the complete six-page Blencowe AES paper, including Eqs. (1)–(7), Table 1, measured plots and practical conclusions; applied the ECC88/ECC83 empirical constants in a 200 Hz–20 kHz candidate-stage noise screen.
- [ ] Calculate a separate white-noise baseline from actual candidate gm values; do not treat it as complete audio-band tube noise.
- [ ] Establish frequency-resolved tube-noise evidence at or near the candidate operating points before combining with passive resistor noise.

The RF JJ noise figures are not used in the audio-band calculation. No complete tube-noise spectrum, MM S/N result, SPICE noise simulation or physical measurement is claimed. G2 remains open.

## G2 MM triode white-noise baseline — 2026-11-30T22:47:53+02:00

- [x] Calculated candidate-section gm by numerical differentiation of the existing Koren models at the four stated quiescent points: E88CC input 4.378 mS; E88CC follower 11.143 mS; ECC83S post-RIAA gain 1.417 mS; ECC83S final follower 1.999 mS.
- [x] Applied the approximate triode equivalent input-noise resistance (R_{eq}=2.5/g_m) at 293.15 K and propagated each independent white-noise source through its own grid-to-output transfer over 20 Hz–20 kHz.
- [x] Calculated section contributions 33.304, 1.093, 49.338 and 0.619 µV RMS; RSS white-noise-only total 59.539 µV RMS at the phono output.
- [x] Performed a model-form sensitivity using (3/g_m), giving 65.222 µV RMS. This is a coefficient sensitivity, not a confidence interval.
- [x] Combined the theoretical white-only tube baseline with the known passive input/N1 resistor contributions, yielding 104.109–106.230 µV RMS over 150–300 pF total cartridge loading. These totals remain incomplete and are not an S/N result.
- [x] Added `analysis/phono/mm_triode_white_noise_baseline.py` and `docs/G2_MM_TRIODE_WHITE_NOISE_BASELINE_REV0_1.md`.

The calculation omits flicker noise, gas/grid-current noise, microphonics, heater hum, B+ ripple, tube spread and layout pickup. The equivalent-resistance approximation is not a validated audio-band spectrum. The repository script was not executed in a clean checkout and no SPICE noise simulation or physical measurement was performed. G2 remains open.


## G2 Blencowe empirical triode-noise screen — 2026-11-30T23:00:56+02:00

- [x] Received and inspected the complete six-page user-supplied Blencowe paper, JAES Vol. 61, No. 11 (November 2013), pp. 911–916.
- [x] Transcribed the shot/flicker equations and Table 1 constants for ECC88 and ECC83; applied the paper's stated +3 dB correction for a single ECC83 section because its averaged ECC83 data use both sections in parallel.
- [x] Propagated the empirical shot-plus-1/f noise PSD from each candidate triode grid through the existing complex MM stage transfers over the paper's 200 Hz–20 kHz bandwidth (100,001 logarithmic points).
- [x] Calculated individual phono-output contributions of 36.451, 3.851, 67.350 and 0.996 µV RMS; four-triode RSS contribution 76.685 µV RMS.
- [x] Added the calculation script and report; linked both from README.
- [ ] Extend the tube-noise model below 200 Hz and integrate cartridge/input/RIAA resistor noise and tube noise together over one approved S/N bandwidth/reference plane.
- [ ] Obtain representative noise measurements for the actual tube population/operating points or otherwise validate the average-valve model's applicability.

The 76.685 µV RMS result is a model-based average-tube estimate, not a JJ-specific prediction, complete phono noise floor, S/N result, SPICE simulation or physical measurement. The E88CC Koren gm/Q-point uncertainty remains material. G2 remains OPEN.


## G2 MM integrated partial noise budget — 2026-11-30T23:06:39+02:00

- [x] Reopened the user-supplied six-page Blencowe paper and independently re-executed the empirical tube-noise equations/transfer calculation over the stated 200 Hz–20 kHz band (100,001 logarithmic points). The four-stage RSS result reproduces as 76.6849 µV RMS.
- [x] Combined the Blencowe tube estimate with the cartridge/input passive-network thermal noise and N1 RIAA resistor noise at the same output reference plane and bandwidth.
- [x] Calculated N1 resistor contributions of 5.1376 µV (10.2 kΩ), 11.7660 µV (806 Ω) and 0.5558 µV (1 MΩ grid return), RSS 12.8508 µV RMS.
- [x] Calculated input-network contributions for 150–300 pF total cartridge capacitance. The 49.3 kΩ load resistor is the largest included passive input-noise term.
- [x] Calculated partial known-source RSS totals of 108.5017–110.5386 µV RMS for the 150–300 pF capacitance scenarios. These are not complete noise-floor or S/N results.
- [x] Independently cross-checked input and N1 resistor-noise superposition against passive-network equilibrium relations at five spot frequencies; relative discrepancies were below 6e-16.
- [x] Added `docs/G2_MM_INTEGRATED_PARTIAL_NOISE_BUDGET_REV0_1.md` and `analysis/phono/mm_integrated_partial_noise_budget.py`; linked both in README.
- [ ] Add thermal noise from remaining stage resistors, cathode/plate networks and reference circuits; resolve any additional source-equivalent noise from the E88CC follower.
- [ ] Obtain frequency-resolved noise evidence at the candidate operating points or measure representative tubes.
- [ ] Define approved MM cartridge/cable capacitance envelope and PH-002 loading; no loading value is approved.
- [ ] Define PHONO noise measurement bandwidth, weighting, source termination and reference signal before an S/N claim.
- [ ] Complete full-band nonlinear overload/headroom through all four MM stages and MC alternatives.
- [ ] Compare shared filtered PHONO supply branch against dedicated rectifier/transformer using ripple/coupling analysis.

The partial RSS excludes other stage-resistor noise, supply ripple/hum, heater coupling, microphonics, layout pickup and line-stage noise. Blencowe constants are historical average-valve estimates; Koren-derived Q-points/gm remain uncertain. The original Blencowe PDF binary is still not in `docs/sources/`; it remains attached to the project conversation. No SPICE simulation, physical noise measurement, tube characterization, qualified safety review or G2 gate closure is claimed.

## G2 LL1941 SUT-fed MC integrated partial noise screen — 2026-11-30T23:09:40+02:00

- [x] Used Lundahl's manufacturer LL1941 winding DCR and connection ratios with the Denon DL-103 and Ortofon Quintet Red manufacturer cartridge reference data.
- [x] Built a secondary-side two-node complex network including SUT Thevenin resistance (cartridge plus primary/secondary DCR), provisional 47 kΩ load, 2.2 µF coupling, 1 MΩ grid return, 50 pF fixed shunt and 31.24 pF JJ-typical E88CC Miller estimate.
- [x] Propagated the SUT source/winding, 47 kΩ load and 1 MΩ grid-return thermal noise through the candidate MM/RIAA chain; combined with the existing Blencowe four-triode estimate and N1 RIAA resistor noise over 200 Hz–20 kHz.
- [x] Calculated partial output-noise RSS of 116.83 µV (DL-103 1:16), 89.65 µV (Quintet Red 1:16) and 108.71 µV (Quintet Red 1:32). These are partial unweighted estimates, not complete S/N results.
- [x] Calculated loaded 1 kHz phono outputs of 0.4547 V, 0.8933 V and 1.6042 V respectively using the full secondary-to-grid and MM/RIAA transfer.
- [x] Cross-checked the input network against 4kT Re{Zth} at five spot frequencies for all three cases; relative discrepancies were below 7e-16.
- [x] Added `docs/G2_MC_SUT_INTEGRATED_PARTIAL_NOISE_SCREEN_REV0_1.md` and `analysis/phono/sut_integrated_partial_noise.py`; linked both in README.
- [ ] Obtain LL1941 equivalent-circuit parameters or loaded frequency-response data; current SUT model is resistive only.
- [ ] Add remaining stage-resistor/reference noise and physical pickup/hum terms.
- [ ] Validate the E88CC model/noise estimate and obtain representative tube-noise data.
- [ ] Complete full-band nonlinear overload/headroom and SUT low-frequency core-flux checks.
- [ ] Compare shared filtered PHONO branch with dedicated rectifier/transformer.

No transformer measurement, SPICE simulation, physical noise measurement, qualified safety review or G2 gate closure is claimed.

## G2 E88CC Koren typical-point mismatch quantified — 2026-11-30T23:10:12+02:00

- [x] Re-evaluated the exact curated JJ-E88CC Koren equation at the JJ datasheet typical point (Vpk=90 V, Vgk=−1.3 V).
- [x] Calculated model predictions Ia=13.226 mA, gm=11.443 mS, rp=3.067 kΩ and μ=35.097 against JJ typical 15 mA, 12.5 mS, 2.6 kΩ and μ=33.
- [x] Quantified errors: Ia −11.83%, gm −8.46%, rp +17.97%, μ +6.36%. Compared ECC83S at its own datasheet typical point; its one-point errors are smaller but do not validate its curves.
- [x] Added `docs/G2_E88CC_KOREN_TYPICAL_POINT_MISMATCH_REV0_1.md`; updated `simulation/models/README.md` and linked the report from README.
- [ ] Digitize JJ E88CC plate and transfer curves with calibrated axes and point uncertainty; independently validate the model over the MM candidate operating region before relying on its THD/headroom/dissipation predictions.

This is a one-point analytical model check only. No curve digitization, fitting, SPICE simulation, physical measurement or G2 gate closure is claimed.

## G2 direct-active MC E88CC noise feasibility — 2026-11-30T23:10:12+02:00

- [x] Applied the Blencowe empirical average-triode model to the existing E88CC MM input candidate (Ia=1.6313 mA, gm=4.3784 mS).
- [x] Calculated 4.683 nV/√Hz at 1 kHz and 0.55084 µV RMS input-referred noise over 200 Hz–20 kHz.
- [x] Compared against cartridge source-noise densities: 0.8047 nV/√Hz (DL-103, 40 Ω proxy) and 0.3366 nV/√Hz (Quintet Red, 7 Ω proxy). At the same operating point, the E88CC estimate exceeds the existing 1 dB active-stage ceilings by 11.44× and 27.34× respectively.
- [x] Added `docs/G2_ACTIVE_MC_E88CC_INPUT_NOISE_FEASIBILITY_REV0_1.md` and linked it from the active-MC budget and README.
- [ ] Evaluate dedicated high-gm tube types or parallel-section active MC topologies with validated models and measured noise evidence; do not assume the MM E88CC stage can be reused as a low-noise MC input.

This is a Blencowe average-valve estimate applied to an uncertain Koren-derived Q-point, not a JJ-specific prediction or a rejection of all active tube MC designs. No SPICE simulation, physical noise measurement, tube characterization, safety review or G2 gate closure is claimed.

## G2/G5 PHONO B+ branch RC isolation screen — 2026-11-30T23:10:12+02:00

- [x] Used current candidate stereo loads: 24.014 mA on the 180 V follower domain and 8.676 mA on the 250 V gain domain.
- [x] Calculated a conditional 250 V-to-180 V resistor dropper: 2.915 kΩ, 70 V nominal drop, 1.681 W dissipation; ±10% / ±20% current sensitivity corresponds to approximately ∓7 V / ∓14 V rail movement.
- [x] Calculated illustrative two-section RC filters using 470 µF per section: 1.457 kΩ per section for the 180 V branch and 220 Ω per section for the 250 V gain branch, with ideal 50/100/120 Hz attenuation.
- [x] Added `docs/G2_PHONO_BPLUS_BRANCH_RC_SCREEN_REV0_1.md` and cross-linked it from the G5 B+ comparison and README.
- [ ] Obtain actual transformer secondary, regulation, winding resistance, rectifier topology, reservoir capacitance and source impedance.
- [ ] Calculate B+ ripple, tube-stage supply-to-output coupling, channel interaction, startup and single-fault behavior.
- [ ] Compare shared filtered phono branches against a dedicated phono transformer/rectifier with identical acceptance conditions.

The resistor-dropper is a conditional screen only and is not recommended as a final regulated 180 V rail by itself. No supply architecture, transformer, rectifier, resistor, capacitor or B+ value is approved. No SPICE simulation, physical measurement, safety review or G2/G5 gate closure is claimed.

## G2 MM stage resistor thermal-noise follow-on — 2026-11-30T23:14:54+02:00

- [x] Added Q1/Q2/Q3/Q4 plate/cathode resistor noise and the 100 kΩ output-load noise using small-signal Norton sources propagated through the complex chain.
- [x] Calculated individual output contributions: Q1 plate 5.2427 µV, Q1 unbypassed cathode 37.3069 µV, Q2 cathode 0.0532 µV, Q3 plate 1.9452 µV, Q3 bypassed cathode 0.0052 µV, Q4 cathode 0.0435 µV and output load 0.0276 µV RMS.
- [x] Calculated stage-resistor/output-load RSS 37.7237 µV RMS.
- [x] Revised MM partial included-source RSS to 114.8725–116.7984 µV RMS for 150–300 pF total cartridge capacitance.
- [x] Revised LL1941 SUT-fed partial included-source RSS to 122.7671 µV (DL-103 1:16), 97.2597 µV (Quintet Red 1:16) and 115.0648 µV (Quintet Red 1:32).
- [x] Added analysis/phono/mm_stage_resistor_noise.py and updated both integrated MM and SUT scripts to include the new source group.
- [x] Added docs/G2_MM_STAGE_RESISTOR_NOISE_FOLLOWON_REV0_1.md and marked the earlier partial totals as superseded.
- [ ] Add follower grid-bias reference/divider noise, grid-stopper noise, capacitor ESR/leakage and other remaining passive sources.
- [ ] Run the exact updated scripts from a clean checkout and compare their output with the independently evaluated calculations.

The largest newly included term is the Q1 1.5 kΩ unbypassed cathode resistor at 37.3069 µV RMS output-referred. The new totals remain partial and model-dependent; no S/N compliance, SPICE simulation, physical measurement, safety review or G2 gate closure is claimed.

## G2 PHONO noise versus PERF-006 compatibility screen — 2026-11-30T23:14:54+02:00

- [x] Calculated the A-weighted 200 Hz–20 kHz phono-stage noise with the MM input connector shorted, including Blencowe tube noise, stage plate/cathode/output-load resistor noise, N1 RIAA resistor noise and the input grid-return resistor.
- [x] Calculated 71.4235 µV RMS A-weighted at the phono output. With the provisional +10 dB line gain, this is 225.86 µV RMS at the system output.
- [x] Compared against PERF-006's 2 V / 95 dB A-weighted limit of 35.57 µV RMS; if PERF-006 applies to a shorted PHONO input, the present model estimates only 78.94 dB S/N, approximately 16.06 dB below target before adding line-stage noise.
- [x] Added docs/G2_PHONO_NOISE_VS_PERF006_SCREEN_REV0_1.md and linked it from README.
- [ ] Resolve whether PERF-006 applies to the PHONO MM/MC inputs when shorted, or is a line-input/system target with a separate PHONO noise specification.
- [ ] If PERF-006 applies to PHONO, redesign/recalculate the phono noise architecture and obtain representative tube-noise measurements; do not silently relax the approved target.
- [ ] If PERF-006 applies only to line inputs, define a separate PHONO noise/SNR criterion and measurement method.
- [ ] Include bias-reference, grid-stopper, capacitor, B+ ripple, heater and line-stage noise; extend to the approved bandwidth.

This is a model-based compatibility screen, not a measured S/N result. The A-weighting transfer is based on IEC 61672-1:2013; no analyzer conformity is claimed. No SPICE simulation, physical measurement, safety review or G2 gate closure is claimed.

## G2 PHONO noise requirement scope — 2026-11-30T23:25:00+02:00

- [x] Reopened D-017 and confirmed PERF-006 is scoped to the line preamplifier; D-017 explicitly says its targets do not automatically redefine MM/MC phono-stage performance.
- [x] Corrected docs/G2_PHONO_NOISE_VS_PERF006_SCREEN_REV0_1.md. Its 78.94 dB result under a provisional +10 dB gain is retained only as an illustration, not a PERF-006 failure or compliance result.
- [ ] Define separate MM and MC noise requirements: input-referred equivalent noise and cartridge-referenced S/N, source impedance/cartridge sensitivity, gain, volume state, weighting and integration bandwidth.
- [ ] Extend the noise model to the D-017 22 Hz–22 kHz A-weighted band. The Blencowe empirical source used for the current model specifies 200 Hz–20 kHz; lower-band behavior needs separate evidence or measurement.
- [ ] Add omitted reference/grid-stopper/capacitor/supply/heater/line-stage sources and validate with representative tube measurements.

No approved requirements baseline or D-017 decision was changed. No numeric PHONO S/N limit is assigned by this engineering disposition. G2 remains OPEN; no SPICE simulation, physical measurement or gate closure is claimed.

## G2 MM follower grid-reference resistor noise — 2026-11-30T23:35:00+02:00

- [x] Added Q2 E88CC and Q4 ECC83S 1 MΩ grid-reference resistor Johnson noise, with JJ typical grid-capacitance first-order loading.
- [x] Calculated 48.6725 µV RMS (Q2) and 17.3061 µV RMS (Q4) output-referred, RSS 51.6576 µV RMS over 200 Hz–20 kHz.
- [x] Revised MM partial included-source RSS to 125.9532–127.7121 µV RMS for 150–300 pF total cartridge capacitance.
- [x] Revised LL1941 SUT-fed partial included-source RSS to 133.1926 µV (DL-103 1:16), 110.1270 µV (Quintet Red 1:16) and 126.1286 µV (Quintet Red 1:32).
- [x] Revised shorted-input A-weighted partial subtotal to 85.0320 µV RMS over 200 Hz–20 kHz.
- [x] Added analysis/phono/mm_grid_reference_noise.py and included it in the MM and SUT integrated calculation scripts.
- [ ] Model the real +80 V reference source noise/output impedance, channel-to-channel coupling, decoupling, startup and single-fault behavior.
- [ ] Add remaining grid-stopper, capacitor, B+ ripple, heater and physical coupling terms; extend below 200 Hz with defensible tube-noise evidence.
- [ ] Run updated scripts from a clean checkout and compare with independent calculations.

The VREF source itself was treated as ideal and noiseless only to isolate resistor noise; this is not an acceptable final supply assumption. No SPICE simulation, physical measurement, safety review or G2 gate closure is claimed.

## G2 noise-script unit correction — 2026-11-30T23:40:00+02:00

- [x] Found an integration-script unit mismatch: the new grid-reference module returns volts RMS, while the other groups are in microvolts RMS.
- [x] Corrected both MM and SUT RSS expressions to convert the new term to microvolts before combination.
- [x] Reopened both corrected scripts and the follow-on report.
- [ ] Execute the exact integrated scripts from a clean checkout. The attempted public GitHub clone failed because github.com DNS resolution was unavailable in this environment; this is an environment limitation, not a script result.

The numerical table remains based on independent Python evaluation of the transfer equations. The committed integrated scripts are not yet execution-verified.

## G2 +80 V follower grid-reference supply sensitivity — 2026-11-30T23:45:00+02:00

- [x] Re-solved Q2 E88CC and Q4 ECC83S candidate operating points for VREF offsets from −5 V to +5 V using the existing Koren model equations.
- [x] Calculated approximately 1.18%/V and 1.21%/V current sensitivity for Q2 and Q4 respectively; ±0.5 V reference error produces approximately ±0.6% current movement.
- [x] Calculated common VREF noise sensitivity: 1 nV/√Hz white-equivalent gives approximately 0.3748 µV RMS unweighted or 0.3276 µV RMS A-weighted output noise over 200 Hz–20 kHz.
- [x] Recommended a regulated low-noise +80 V auxiliary reference with separate local left/right RC isolation; rejected an unregulated B+ divider as the baseline.
- [x] Added docs/G2_PHONO_80V_GRID_REFERENCE_SUPPLY_SCREEN_REV0_1.md and indexed it in README.
- [ ] Design the exact regulator from the selected upstream source and actual device voltage ratings; calculate resistor/capacitor stresses, ripple, startup, fault and thermal behavior.
- [ ] Verify channel-to-channel coupling and the full 22 Hz–22 kHz reference-noise contribution.
- [ ] Keep the +80 V grid reference distinct from the +40 V heater elevation.

Provisional supply-design targets are ±0.5 V DC regulation and ≤10 nV/√Hz equivalent 200 Hz–20 kHz noise; these are engineering proposals, not approved PHONO requirements. No regulator was simulated or measured, no safety review occurred, and G2/G5 remain OPEN.

## G2 LL1941 MC input overload screen — 2026-11-30T23:55:00+02:00

- [x] Used loaded LL1941 secondary levels: 3.899 mV (DL-103 1:16), 7.610 mV (Quintet Red 1:16), 13.726 mV (Quintet Red 1:32).
- [x] Reused Q1 loaded gain 19.0947 V/V and Q2 nominal Vgk −1.6465 V to calculate the approximate Q2 positive-grid boundary at 60.97 mV RMS Q1 input.
- [x] At the assumed 5× cartridge-output stress level, estimated Q2 peak Vgk: −1.120 V (DL-103 1:16), −0.619 V (Quintet Red 1:16), +0.207 V (Quintet Red 1:32).
- [x] Recommended LL1941 1:16 as the default ratio for both cited reference cartridges; 1:32 is not the default for the present shared MM front-end.
- [x] Added docs/G2_LL1941_MC_INPUT_OVERLOAD_SCREEN_REV0_1.md and updated docs/G2_MC_TOPOLOGY_COMPARISON.md.
- [ ] Replace the assumed 5× stress case with an approved cartridge/groove-velocity envelope.
- [ ] Perform validated nonlinear transient analysis with grid-current modeling and transformer frequency/core limits.
- [ ] Check RIAA low-frequency boost, warp/subsonic overload, high-frequency groove velocity and downstream stage headroom.

The Vgk=0 boundary is a first-order warning only; the Koren model used here does not model grid current. No SPICE simulation, physical measurement or gate closure is claimed.

## G2 MM/MC final follower headroom failure — 2026-11-30T23:58:00+02:00

- [x] Calculated the ECC83S Q4 positive-grid boundary at approximately 0.541 V RMS grid input / 0.526 V RMS phono output.
- [x] Compared against nominal reference outputs: 2M Red MM 0.647 V RMS, DL-103 LL1941 1:16 0.459 V RMS, Quintet Red 1:16 0.895 V RMS, Quintet Red 1:32 1.615 V RMS.
- [x] Found that the 2M Red and Quintet Red 1:16 reference cases exceed the approximate positive-grid boundary; DL-103 1:16 is marginal.
- [x] Rejected the existing ECC83S Q4 operating point as the phono final-follower baseline and documented the evidence in docs/G2_MM_FINAL_FOLLOWER_HEADROOM_FAILURE_SCREEN_REV0_1.md.
- [ ] Develop and validate a higher-headroom tube final follower using manufacturer curve data; recalculate full-chain noise, gain, overload, B+ and heater budgets.
- [ ] Re-run LL1941 ratio comparison after the shared MM/RIAA final follower is redesigned.

This is a first-order Vgk=0 boundary screen, not a grid-current/transient model. No replacement circuit is approved; no SPICE simulation, physical measurement or safety review is claimed.

## G2 exploratory ECC99 parallel phono final-follower candidate — 2026-11-30T23:59:00+02:00

- [x] Screened one ECC99 per channel with both triode sections paralleled, 22 Ω individual cathode ballast and target Vgk=−7 V.
- [x] Koren-model exploratory point: 2.3743 mA per section, Vpk=163 V, Pp=0.387 W per section, common Rk=18.310 kΩ, gm=2.7195 mS and rp=7.295 kΩ per section.
- [x] Calculated approximately 184 Ω output resistance and 0.9407 V/V gain into 100 kΩ at 1 kHz.
- [x] Quasi-static 8192-phase screen at 4.6 V RMS input: 4.327 V RMS output, H2–H10 THD 0.03741%, current 2.177–2.572 mA per section; no positive-grid excursion in the Koren model.
- [x] Screened a 200 kΩ grid return with JJ typical capacitances: approximately 0.10 dB grid-RC loss at 20 kHz and 7.50 µV RMS resistor noise over 200 Hz–20 kHz.
- [x] Calculated preliminary PHONO heater load increase to 17.64 VA stereo and B+ current to approximately 38.17 mA stereo.
- [x] Added docs/G2_ECC99_PARALLEL_PHONO_FOLLOWER_CANDIDATE_SCREEN_REV0_1.md and analysis/phono/ecc99_parallel_phono_follower_screen.py.
- [ ] Digitize JJ ECC99 transfer/plate curves around Vpk=160–170 V and Vgk=−6 to −14 V, preserve original graph and calibration, quantify extraction uncertainty.
- [ ] Validate/re-fit the Koren model across the candidate trajectory; do not rely on the current low-current point until validated.
- [ ] Recalculate exact operating point, nonlinear distortion, tube noise, heater/B+ and single-fault behavior from validated data.

The ECC99 point and THD are exploratory Koren-model calculations only. No manufacturer-curve digitization, SPICE simulation, physical measurement or safety review has been performed. G2 remains OPEN.

## G2 noise-budget applicability correction — 2026-11-30T23:59:00+02:00

- [x] Marked the former MM, LL1941 SUT-fed MC and shorted-input A-weighted partial noise totals as historical for the rejected ECC83S Q4 / 1 MΩ grid-return candidate.
- [ ] Recalculate MM and SUT-fed MC noise after the final-follower redesign is validated, including the candidate 200 kΩ grid return and ECC99 tube noise.
- [ ] Recalculate the shorted-input A-weighted noise on the final follower architecture; do not carry the former 85.032 µV figure forward as the current design estimate.

The previous partial noise calculations remain useful for understanding the former candidate but are not the current redesign noise budget.

## G2 final-follower tube-family comparison — 2026-11-30T23:59:30+02:00

At the exploratory required point (Vpk=163 V, Vgk=−7 V), the curated Koren models predict ECC83S effectively cut off, E88CC only 0.055 mA / 0.105 mS, and ECC99 2.374 mA / 2.720 mS per section. This supports investigating ECC99 rather than retaining ECC83S or substituting E88CC at the same bias. It does not validate ECC99 at this point; manufacturer-curve extraction remains the next evidence gate.


## G2 ECC99 datasheet curve-validation preparation — 2026-11-30T23:59:45+02:00

- [x] Opened the official JJ ECC99 datasheet and inspected its transfer/plate-characteristic graph.
- [x] Prepared a project-specific digitization and Koren-validation protocol for Vpk=150–200 V and Vgk=−6 to −14 V.
- [x] Added a fitting utility requiring calibrated point uncertainty, both plate/transfer curve families, and disjoint training/validation curve IDs.
- [x] Added docs/G2_ECC99_CURVE_DIGITIZATION_AND_KOREN_VALIDATION_PROTOCOL_REV0_1.md and analysis/phono/fit_ecc99_koren_from_digitized_curves.py.
- [ ] Retrieve and preserve the original official PDF in the calculation runtime, record its SHA-256, extract the graph at native resolution, and digitize the curves.
- [ ] Fit and independently validate the ECC99 Koren model at the candidate operating region.

The official PDF was visually inspected via web rendering, but raw PDF acquisition into the calculation runtime failed because the host could not be resolved. No coordinates were digitized and no model fit was run.

## G2/G5 ECC99 PHONO follower power impact — 2026-11-30T23:59:50+02:00

- [x] Reconciled the exploratory ECC99 Q4 pair load: 9.4973 mA stereo at 250 V, replacing the former 4.0181 mA ECC83S Q4 load.
- [x] Revised PHONO rails: 14.1592 mA at 250 V and 24.0137 mA at 180 V; nominal PHONO DC power 7.8623 W.
- [x] Revised system B+ candidate to 208.883–228.383 mA DC; 250 V rail 102.069–102.169 mA; 180 V rail 106.814–126.214 mA.
- [x] Revised PHONO heater load to 17.64 VA and system audio/indicator heater load to 50.40 VA; rectifier-inclusive nominal heater sum 56.70 VA (EZ81) or 59.90 VA (GZ34S).
- [x] Added docs/archive/G2_ECC99_PHONO_FOLLOWER_POWER_IMPACT_REV0_1.md and updated the G5 B+ and heater planning records.
- [ ] Recalculate after ECC99 manufacturer-curve validation and final operating-point selection; include transformer winding RMS current, rectifier charging pulses, heater regulation, startup and thermal margins.

These are conditional DC/heater planning sums only. No transformer, rectifier, winding, filter or heater topology is selected; G5 remains OPEN.

## G2 candidate tube-complement reconciliation — 2026-11-30T23:59:55+02:00

- [x] Updated docs/G1_CANDIDATE_TUBE_COMPLEMENT_AND_POWER_BUDGET.md to record two additional ECC99 tubes for the exploratory PHONO final-follower candidate, in addition to the two ECC99 RCA output tubes.
- [x] Reconciled the candidate total to four ECC99 envelopes and added 10.08 VA stereo heater load for the PHONO pair.
- [ ] Revisit the tube complement after manufacturer-curve validation and full noise/overload design; this remains a proposal, not an approved architecture.


## G2 ECC99 phono follower bias-sweep and power correction — 2026-11-30T23:59:58+02:00

- [x] Compared −7.0, −7.5 and −8.0 V Vgk targets at the 4.6006 V RMS Q4 drive case.
- [x] Carried −7.5 V as the provisional target: 1.25124 mA per section, 34.954 kΩ common cathode resistor, 303 Ω output resistance, 0.04424% modelled H2–H10 THD and 0.994 V negative-grid margin.
- [x] Updated the exploratory calculation script to the −7.5 V point.
- [x] Revised PHONO current to 9.66683 mA at 250 V and 24.01368 mA at 180 V; PHONO DC power 6.73917 W.
- [x] Revised system B+ envelope to 204.391–223.891 mA DC; 250 V rail 97.577–97.677 mA; 180 V rail 106.814–126.214 mA.
- [x] Kept heater load unchanged: 17.64 VA PHONO, 50.40 VA system audio/indicator.
- [x] Added docs/G2_ECC99_PARALLEL_PHONO_FOLLOWER_BIAS_SWEEP_REV0_1.md and docs/G2_ECC99_PHONO_FOLLOWER_POWER_IMPACT_REV0_2.md; updated G5 planning records.
- [ ] Validate the ECC99 model against JJ curves before using any candidate current, resistor, output impedance or THD value.

The −7.0 V power report is superseded by rev0.2. The −7.5 V point remains exploratory; no hardware design or G5 gate closure is claimed.

## G2 full-chain 1 kHz headroom with ECC99 Q4 — 2026-11-30T23:59:58+02:00

- [x] Screened the 5× Quintet Red / LL1941 1:16 chain with provisional ECC99 Q4 at Vgk=−7.5 V.
- [x] Calculated peak Vgk margins: Q1 −2.393 V, Q2 −0.619 V, Q3 −0.953 V, Q4 −0.994 V.
- [x] Identified Q2 E88CC as the limiting section in the 1:16 case; all four stages remain below the approximate positive-grid boundary in the Koren screen.
- [x] Confirmed Quintet Red / LL1941 1:32 at 5× still exceeds the Q2 and Q4 boundaries.
- [x] Added docs/G2_ECC99_PHONO_FULL_CHAIN_1KHZ_HEADROOM_SCREEN_REV0_1.md and updated the MC topology comparison.
- [ ] Validate Q4 ECC99 model against JJ curves; validate Q2 E88CC model and actual tube margin; perform full-band nonlinear overload analysis with a justified cartridge/groove-velocity envelope.

The 5× multiplier is an engineering assumption; no final overload requirement is assigned. No SPICE simulation, physical measurement or gate closure is claimed.

## G2 E88CC Q2 RIAA-follower bias sensitivity — 2026-11-30T23:59:58+02:00

- [x] Swept Q2 cathode resistor from 6.8 kΩ to 47 kΩ using the current Koren model.
- [x] Calculated that 33–39 kΩ candidate values would improve the 5× Quintet Red / LL1941 1:16 positive-grid margin from 0.619 V to approximately 1.66–1.73 V.
- [x] Calculated modelled Q2 tube-noise contribution decreasing from 3.851 µV to approximately 2.02 µV RMS, while output resistance rises from 86 Ω to 177–199 Ω.
- [x] Added docs/G2_E88CC_Q2_FOLLOWER_BIAS_SENSITIVITY_REV0_1.md.
- [ ] Validate the JJ E88CC model around the proposed low-current Q2 region before changing the 6.8 kΩ candidate.
- [ ] Recalculate the loaded RIAA response, full noise budget, 180 V branch current and full-band overload after model validation.

This is a Koren/Blencowe sensitivity result only. The E88CC model mismatch and incomplete manufacturer-curve digitization prevent selecting a new Q2 resistor.

## G2 ECC99 manufacturer-capacitance / Koren-subcircuit audit — 2026-12-01

- [x] Cross-checked the current official JJ ECC99 datasheet: 3.5 W per-section anode dissipation, Cgk=5.8 pF, Cga=5.1 pF, and Ca=0.91/0.81 pF for sections I/II.
- [x] Identified that the third-party Koren ECC99 subcircuit instead contains CCG=2.3 pF, CGP=2.2 pF and CCP=1.0 pF; its grid capacitances are not JJ typical values.
- [x] Independently calculated the 200 kΩ grid-return pole: JJ-capacitance estimate 130.3 kHz / −0.1011 dB at 20 kHz; unmodified Koren-subcircuit estimate 327.2 kHz / −0.0162 dB.
- [x] Confirmed the resistor-only 200 Hz–20 kHz thermal-noise integral remains approximately 7.98 µV RMS at the grid node at 293.15 K.
- [x] Recorded the current official 3.5 W rating and the conflicting older 5 W mirror; retained 3.5 W as the design source value.
- [x] Added docs/G2_ECC99_MANUFACTURER_CAPACITANCE_MODEL_AUDIT_REV0_1.md.
- [ ] Archive original official ECC99/E88CC PDFs and record hashes; digitize calibrated curve coordinates with uncertainty.
- [ ] Create a provenance-preserving JJ-capacitance-adjusted ECC99 model variant before any LTspice full-chain Q4 simulation.
- [ ] Validate nonlinear ECC99/E88CC models on independent manufacturer curves, then recalculate Q2/Q4, full-chain AC/noise/overload and supply budgets.

This audit does not validate the nonlinear Koren current law, select a circuit value, run LTspice, measure hardware or close G2. G2 remains OPEN.

- [x] Added standard-library reproducible calculation script analysis/phono/ecc99_capacitance_model_audit.py; independently executed the equations and reproduced the report values.

- [x] Added simulation/models/JJ_ECC99_JJ_TYPICAL_CAPS.lib with separate section-I/II JJ-typical capacitance wrappers; original third-party Koren model remains unchanged.
- [ ] Exercise the wrapper syntax in LTspice and add the ECC99 candidate netlist only after curve/model evidence is sufficient.


## G2 ECC99 cathode-follower Miller-capacitance error correction — 2026-12-01

- [x] Found and corrected a reversed Miller-capacitance assignment in the ECC99 Q4 grid-return calculations. For a cathode follower with plate at AC ground, Cgrid = Cga + Cgk(1−Av), not Cgk + Cga(1−Av).
- [x] Corrected analysis/phono/ecc99_parallel_phono_follower_screen.py and analysis/phono/ecc99_capacitance_model_audit.py.
- [x] Corrected docs/G2_ECC99_PARALLEL_PHONO_FOLLOWER_CANDIDATE_SCREEN_REV0_1.md and the manufacturer-capacitance audit.
- [x] Recalculated at Av=0.94: JJ Cgrid=5.448 pF, fc=146.1 kHz, attenuation=−0.08067 dB at 20 kHz; Koren-subcircuit Cgrid=2.338 pF, fc=340.4 kHz, attenuation=−0.01497 dB.
- [x] Recalculated grid-node resistor noise: 7.982 µV RMS (JJ capacitances) and 8.002 µV RMS (Koren capacitances), 200 Hz–20 kHz at 293.15 K. The detailed follower script's output-referred resistor noise changes only from about 7.488 to 7.494 µV RMS.
- [x] Independently evaluated the corrected equations in Python; values agree with the corrected report to rounding.

The earlier 6.106 pF / 130.3 kHz / −0.1011 dB result is superseded. The correction affects Q4 grid-return frequency response and resistor-noise propagation only; it does not change the Koren DC point, nonlinear waveform, THD or B+/heater sums. No LTspice simulation or physical measurement was performed. G2 remains OPEN.


## G2 ECC99 nonlinear-screen solver correction — 2026-12-01

- [x] Reproducibility check found the original fixed 0.1 A inner current-root bracket did not bracket the Koren equation at low intermediate cathode-node trial voltages; the checked-in phase-sweep script could fail before completing.
- [x] Replaced the fixed bound with a node-dependent upper bound that forces Vpk≤0 and hence zero model current at the bracket endpoint.
- [x] Re-ran the complete 8192-phase quasi-static screen with the corrected root bracket and corrected Miller equation.
- [x] Reproduced: Ia=1.25124 mA/section, Rk=34.9543 kΩ, output=4.31913 V RMS, current range 1.13343–1.36926 mA/section, H2–H10 THD=0.044239%.
- [x] Recorded the solver correction in docs/G2_ECC99_PARALLEL_PHONO_FOLLOWER_CANDIDATE_SCREEN_REV0_1.md.

This confirms the numerical model result is reproducible with the corrected implementation; it does not validate the Koren model against JJ curves or model physical grid current. No SPICE simulation or measurement was performed.


## G2 manufacturer PDF source-access update — 2026-12-01

- [x] Opened the current official JJ ECC99 two-page PDF in the web document viewer; read the current 3.5 W rating and typical capacitance values from page 1 and visually inspected the plate/transfer graph on page 2.
- [x] Opened the official JJ E88CC two-page PDF and visually inspected its plate/transfer graph page.
- [ ] The web-rendered pages are not original source files in the repository/runtime. Archive the original PDF bytes, record SHA-256, preserve native-resolution graph images and digitize with calibrated axes before entering curve points.

Source inspection improves confidence in the transcribed specifications but does not count as calibrated curve digitization, model validation or simulation.


## G2 ECC99 Q3 loading / Q4 grid-return correction — 2026-12-01

- [x] Found that the ECC99 Q4 200 kΩ grid-return resistor was omitted from the Q3 AC load in the previous full-chain headroom calculation. Q3 source resistance is approximately 49.72 kΩ; changing its return load from 1 MΩ to 200 kΩ reduces Q3 gain from 67.109 to 56.420 V/V (−1.507 dB).
- [x] Corrected the 5× Quintet Red / LL1941 1:16 Q4 grid drive for 200 kΩ from 4.6006 to 3.8678 V RMS; Q4 peak Vgk becomes −2.030 V. Q2 remains limiting at −0.619 V.
- [x] Compared 200 kΩ, 330 kΩ, 470 kΩ and 1 MΩ Q4 grid returns, including Q3 loading, gain, headroom, resistor noise and coupling-capacitor time constant.
- [x] Carried 470 kΩ as the leading provisional analysis candidate: 4.3673 V RMS Q4 drive, peak Vgk=−1.324 V, output-referred grid-return resistor noise 1.102 µV RMS, 11.43 s coupling time constant, and 1.874 V RMS system output at +10 dB line gain.
- [x] Recalculated the 470 kΩ Q4 nonlinear screen at 8192 phases: 4.10014 V RMS output, 1.13940–1.36327 mA per-section current, H2–H10 THD=0.041981% (Koren model only).
- [x] Corrected the Q4 grid-return resistor noise calculation to include Q3 source resistance and the 22 µF coupling capacitor; the 200 kΩ option changes from the invalid ideal-source 7.494 µV RMS estimate to 1.497 µV RMS output-referred.
- [x] Added docs/G2_ECC99_Q3_LOAD_AND_FULL_CHAIN_GAIN_CORRECTION_REV0_1.md and analysis/phono/ecc99_q3_loading_full_chain_correction.py.
- [x] Updated the ECC99 candidate screen script to accept explicit Q4 grid-drive and grid-return values.
- [ ] Verify the candidate sweep script end-to-end in a local Python runtime; the key equations and 8192-phase nonlinear calculation were independently evaluated, but the committed CLI script itself has not yet been executed as a file.
- [ ] Confirm JJ ECC99 maximum grid-circuit resistance or obtain a defensible engineering basis; the current JJ datasheet does not state this limit.
- [ ] Recalculate integrated MM/MC gain/noise/overload using the selected, user-approved grid-return value; revisit the provisional +10 dB line gain against the 2.00 V reference.

The 470 kΩ value is a proposal for continued analysis, not an approved circuit value. No LTspice simulation, physical measurement or safety review was performed. G2 remains OPEN.


## G2 instantaneous cathode-follower headroom correction — 2026-12-01

A material error was found in the prior 1 kHz headroom screens: Q2 and Q4 cathode followers were assessed by adding the full grid-input sine to quiescent Vgk while treating the cathode as fixed. This is incorrect because the cathode follows the grid. The corrected relation is Vgk(t)=Vg(t)−Vk(t).

- [x] Updated the ECC99 nonlinear phase solver to calculate instantaneous section cathode voltage, including each 22 Ω ballast resistor, and report Vgk minimum/maximum.
- [x] Independently reran the 8192-phase Koren equations at the 470 kΩ candidate / 5× Quintet Red 1:16 case: Q4 Vgk range −7.880 to −7.129 V; output 4.10014 V RMS; H2–H10 THD 0.041981%.
- [x] Corrected the Q2 first-order follower Vgk estimate: −1.597 V peak at the 5× 1:16 case, rather than −0.619 V.
- [x] Corrected Q3 bypassed common-cathode Vgk estimate: approximately −0.952 V peak at the 5× 1:16 case. Q3, not Q2 or Q4, is the closest stage to the approximate Vgk=0 marker in this 1 kHz calculation.
- [x] Recalculated the 5× Quintet Red 1:32 case: Q2≈−1.558 V, Q3≈−0.874 V, Q4 nonlinear maximum≈−6.838 V. The previous positive-grid failure conclusion for 1:32 is withdrawn.
- [x] Updated docs/G2_ECC99_PHONO_FULL_CHAIN_1KHZ_HEADROOM_SCREEN_REV0_1.md, docs/G2_ECC99_Q3_LOAD_AND_FULL_CHAIN_GAIN_CORRECTION_REV0_1.md, docs/G2_ECC99_PARALLEL_PHONO_FOLLOWER_BIAS_SWEEP_REV0_1.md and docs/G2_ECC99_PARALLEL_PHONO_FOLLOWER_CANDIDATE_SCREEN_REV0_1.md.
- [x] Updated analysis/phono/ecc99_parallel_phono_follower_screen.py to expose instantaneous Vgk and use 470 kΩ as the provisional analysis default.

The previous Q2/Q4 fixed-cathode peak-Vgk values and the claim that 1:32 crosses those follower boundaries are invalid and superseded. The corrected results remain analytical Koren/small-signal calculations; ECC99/E88CC model validation, actual grid-current behavior, full-band nonlinear overload, SUT core/response, line-stage maximum level, tube spread and tolerance analysis remain open. No LTspice simulation, physical measurement or safety review was performed.


## G2 ECC83S original final-follower rejection withdrawn — 2026-12-01

The earlier rejection of the original ECC83S phono Q4 was based on the same fixed-cathode error identified in the E88CC/ECC99 follower screens. The ECC83S Q4 cathode follows its grid; the former 0.541 V RMS grid-input boundary and claims of positive Vgk at nominal MM/MC reference levels were invalid.

- [x] Recalculated the ECC83S Q4 phase response using the existing JJ-ECC83S Koren equation and actual cathode-node solution. At 5×, the Q4 maximum Vgk is approximately −0.639 V (2M Red), −0.675 V (DL-103 1:16), −0.592 V (Quintet Red 1:16) and −0.455 V (Quintet Red 1:32), on the original 1 MΩ Q3/Q4 load basis.
- [x] Cross-checked the 2M Red 10× case against the existing full-chain script/report: Q4 maximum Vgk≈−0.517 V, consistent with the phase-resolved follower calculation.
- [x] Replaced docs/G2_MM_FINAL_FOLLOWER_HEADROOM_FAILURE_SCREEN_REV0_1.md with a corrected reassessment; updated docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md and docs/G2_MC_TOPOLOGY_COMPARISON.md.
- [x] Reclassified the parallel ECC99 phono follower as an optional exploratory alternative; its original justification as a necessary headroom replacement is withdrawn.
- [x] Retained the original ECC83S Q4 as the reference candidate pending actual source-selector/volume-control loading, full-band overload, noise and tolerance analysis.

The prior ECC83S Q4 rejection, ECC99 headroom-replacement rationale, and fixed-cathode Q2/Q4 positive-grid failure conclusions are superseded. The ECC99 option may still be compared for output impedance/current drive, but its low-current model is unvalidated and its heater/power burden is materially higher. No tube, operating point, resistor, SUT ratio or topology is approved. G2 remains OPEN.


## G2 final-follower interface-load follow-on — 2026-12-01

The G1 architecture carries a proposed 50 kΩ matched T-pad volume control after source selection. This is not yet an approved load, but it is a more relevant phono-follower load case than assuming only 100 kΩ.

- [x] Recalculated the original ECC83S Q4 at 50 kΩ: small-signal gain 0.96838 V/V, output resistance approximately 489 Ω.
- [x] Re-ran the 5× 1 kHz ECC83S Q4 stage-alone Koren screen at 50 kΩ for 2M Red, DL-103 1:16, Quintet Red 1:16 and 1:32. All remain below Vgk=0; the smallest calculated negative margin is approximately 0.403 V for Quintet Red 1:32.
- [x] Compared the exploratory ECC99 Q4 at 50 kΩ: modelled gain approximately 0.9360 V/V and output resistance approximately 303 Ω. Its source-impedance advantage over ECC83S into 50 kΩ is only about 0.03 dB; the ECC99 low-current model remains unvalidated and its heater burden is higher.
- [x] Added the 50 kΩ load comparison to docs/G2_MM_FINAL_FOLLOWER_HEADROOM_FAILURE_SCREEN_REV0_1.md.

The 50 kΩ termination is still a proposed interface, not an approved requirement. Final source-selector/volume-control impedance, switching parasitics, full-band overload, noise and tolerance analysis remain open. The original ECC83S remains the reference Q4 candidate; ECC99 remains optional.


## G2 ECC83S Q4 50 kΩ overload/power screen — 2026-12-01

Using the proposed 50 kΩ matched T-pad input termination as the Q4 AC load (proposal only), the ECC83S phase-resolved Koren calculation gives at the 5× Quintet Red / LL1941 1:32 case:
- Q4 output 8.035 V RMS; H2–H10 stage-only THD 0.04577%.
- Instantaneous Vgk range −1.148 to −0.403 V.
- Maximum cathode current 2.519 mA.
- Plate-to-cathode voltage range 157.86–180.59 V.
- Maximum plate dissipation 0.398 W.
- Maximum 40.2 kΩ cathode-resistor dissipation 0.211 W.

JJ's ECC83S datasheet limiting values are 300 V anode voltage, 1 W anode dissipation, 8 mA cathode current and 2.2 MΩ maximum grid resistance. The nominal model estimates are below these limits. This does not establish tolerance, tube-spread, thermal, startup or grid-current margin. No component rating or topology is approved.


## G2 MM full-chain AC response at 50 kΩ proposed volume load — 2026-12-01

The proposed 50 kΩ matched T-pad input termination was added as a second output-load case to the MM small-signal AC calculation.

- [x] Parameterized analysis/phono/mm_full_chain_ac_response.py for 100 kΩ and 50 kΩ Q4 output loads.
- [x] Independently recalculated the complete small-signal transfer from the existing Koren-derived gm/rp values: 1 kHz gain is +41.4124 dB into 100 kΩ and +41.3702 dB into 50 kΩ.
- [x] The 10 Hz–50 kHz normalized RIAA error changes from approximately 0…+0.03203 dB (100 kΩ) to approximately 0…+0.03182 dB (50 kΩ); load-dependent normalized-response change is <0.0007 dB.
- [x] Updated docs/G2_MM_FULL_CHAIN_AC_RESPONSE_REV0_1.md with the 50 kΩ case and the source/load caveat.

The 50 kΩ termination is an architecture proposal, not an approved interface. The full source-selector/T-pad impedance and attenuation model remains G3 work. These are analytical calculations; the checked-in Python script has been updated and re-opened, but has not been executed as a file in this runtime. No SPICE or physical measurement is claimed.


## G2 conditional low-frequency constant-velocity overload screen — 2026-12-01

The approved 3180/318/75 µs RIAA response raises gain substantially below 1 kHz. A 1 kHz 5× stress result alone cannot establish full-band overload. A conditional constant-cartridge-voltage / constant-groove-velocity extrapolation was calculated for the original ECC83S Q4 and proposed 50 kΩ load.

- [x] Calculated the Q4 nonlinear (V_{gk}=0) input boundary at approximately 17.950 V RMS for the ECC83S Koren point and 50 kΩ load.
- [x] Calculated conditional Q4 boundary-crossing frequencies: 2M Red 5× 78.47 Hz; DL-103 / LL1941 1:16 5× 42.23 Hz; Quintet Red / LL1941 1:16 5× 120.75 Hz; Quintet Red / LL1941 1:32 5× 249.62 Hz (Q4 extrapolated after Q3 boundary).
- [x] Calculated Q3 boundary crossing for Quintet Red / LL1941 1:32 at approximately 66.86 Hz; Q3 does not cross above 20 Hz in the other listed 5× cases under the same idealization.
- [x] Added analysis/phono/mm_constant_velocity_low_frequency_screen.py and docs/G2_MM_CONSTANT_VELOCITY_LOW_FREQUENCY_OVERLOAD_SCREEN_REV0_1.md; indexed both in README.md.

These are conditional model results, not evidence that real records contain the assumed constant velocity at these frequencies. Actual groove-velocity/displacement envelope, record-cutting limits, cartridge mechanics and LL1941 frequency response are not defined. Positive-grid behavior is not physically modeled. No low-frequency overload limit, subsonic filter or RIAA change is approved. The checked-in script has been inspected but not executed as a file in this runtime; the reported equations and thresholds were independently evaluated in Python. No SPICE or physical measurement is claimed.


### Low-frequency stage ranking refinement

The conditional 20 Hz screen now includes Q1/Q2:
- Q1 maximum Vgk ranges from −2.428 to −2.380 V across the four 5× cases.
- Q2 maximum Vgk ranges from −1.624 to −1.569 V using the loaded follower small-signal model.
- Q3 is the first predicted boundary stage for Quintet Red / LL1941 1:32 (approximately 66.80 Hz); Q4 is first for the other listed source cases.
These are conditional analytical estimates under the same constant-velocity idealization; they do not define real-record overload limits.


## G2 phono partial-noise recalculation at 50 kΩ proposed output load — 2026-12-01

The earlier partial MM/MC noise budgets assumed a 100 kΩ phono output load. The proposed 50 kΩ T-pad input termination was added as a second analytical load case. The ECC83S Q4 rejection has been withdrawn; the original ECC83S Q4 and its 1 MΩ grid return remain the reference candidate.

- [x] Parameterized the stage-resistor, grid-reference, Blencowe tube-noise, N1 RIAA-resistor, MM input-network and MC SUT-integrated scripts for 100 kΩ / 50 kΩ output loads.
- [x] Recalculated the MM 200 Hz–20 kHz unweighted partial all-source RSS: 125.343–127.094 µV RMS for the 50 kΩ load versus 125.953–127.712 µV RMS for 100 kΩ, across 150–300 pF total MM input capacitance.
- [x] Recalculated the MC SUT-fed partial totals at 50 kΩ: DL-103 1:16 132.547 µV / 70.67 dB; Quintet Red 1:16 109.594 µV / 78.18 dB; Quintet Red 1:32 125.518 µV / 82.09 dB (all unweighted, 200 Hz–20 kHz).
- [x] Added the A-weighted shorted-input script analysis/phono/mm_phono_noise_vs_perf006.py and 50 kΩ report sensitivity: 84.629 µV RMS A-weighted versus 85.032 µV at 100 kΩ (200 Hz–20 kHz).
- [x] Updated docs/G2_MM_INTEGRATED_PARTIAL_NOISE_BUDGET_REV0_1.md, docs/G2_MC_SUT_INTEGRATED_PARTIAL_NOISE_SCREEN_REV0_1.md, docs/G2_MM_STAGE_RESISTOR_NOISE_FOLLOWON_REV0_1.md, docs/G2_MM_GRID_REFERENCE_NOISE_FOLLOWON_REV0_1.md, docs/G2_MM_BLENCOWE_NOISE_SCREEN_REV0_1.md and docs/G2_PHONO_NOISE_VS_PERF006_SCREEN_REV0_1.md.
- [x] Indexed the new A-weighted calculation script in README.md.

The 50 kΩ load is a resistive equivalent termination only. The actual T-pad ladder resistor-network noise versus attenuation setting is not included. The real +80 V reference source noise, B+ ripple, heater hum, microphonics, excess noise, tube spread and noise below 200 Hz remain excluded. D-017 continues to scope PERF-006 to the line preamplifier; no PHONO noise limit is created. The scripts were inspected after editing but not executed as files in this runtime; the reported 50 kΩ numbers were independently recalculated in Python from the stated noise PSD and transfer equations. No SPICE noise simulation or physical measurement is claimed.


## G2 LL1941 PH-003 selectable secondary-load calculation — 2026-12-01

Using the LL1941 DCR model (1.6 Ω primary, 210 Ω secondary), calculated secondary-load values to present 40 Ω, 100 Ω and 500 Ω cartridge-referred loads for both 1:16 and 1:32 ratios. The existing fixed 47 kΩ secondary load presents approximately 186.1 Ω at 1:16 and 46.5 Ω at 1:32. E96 examples:
- 1:16: 12.1 kΩ || 47 kΩ -> 40.009 Ω; 53.6 kΩ || 47 kΩ -> 100.240 Ω; replace 47 kΩ with 127 kΩ -> 498.514 Ω.
- 1:32: 287 kΩ || 47 kΩ -> 40.045 Ω; replace 47 kΩ with 102 kΩ -> 100.214 Ω; replace 47 kΩ with 511 kΩ -> 499.629 Ω.

This shows that a fixed 47 kΩ termination alone does not provide the proposed approximately 100 Ω target or the full 40–500 Ω selection range. MC mode must be able to alter the secondary termination relative to the MM 47 kΩ load. Values are nominal calculations; no load bank, switch topology or setting is approved. Loaded transformer frequency response and winding/resistor/contact tolerances remain unmodelled.


## G2 LL1941 selectable-load signal, overload and partial-SNR sweep — 2026-12-01

For the E96 load arrangements calculated for PH-003, repeated the SUT loaded-signal and conditional low-frequency overload calculations. The 5× constant-velocity boundary changes materially with selected load:
- DL-103 / 1:16: Q4 boundary below 20 Hz at 40 Ω, 25.41 Hz at 100 Ω and 55.08 Hz at 500 Ω.
- Quintet Red / 1:16: Q4 boundary 96.68 / 114.56 / 125.51 Hz at 40 / 100 / 500 Ω.
- Quintet Red / 1:32: Q3 boundary 64.36 / 75.52 / 82.19 Hz at 40 / 100 / 500 Ω; Q4 is later at 242.36 / 277.04 / 299.77 Hz.

A 200 Hz–20 kHz unweighted partial S/N sweep with 50 kΩ phono output load gives 66.80–71.51 dB for DL-103 1:16, 76.79–78.43 dB for Quintet Red 1:16 and 81.93–83.05 dB for Quintet Red 1:32 across 40–500 Ω. Higher cartridge load raises signal and modeled S/N but reduces conditional overload margin. The SUT report now includes loaded signal, low-frequency boundary and partial-noise comparisons; analysis/phono/sut_integrated_partial_noise.py now sweeps the E96 secondary loads as well as the 47 kΩ baseline.

These are analytical estimates under a flat-transformer/constant-velocity assumption, not real-record overload limits. Grid current, LL1941 loaded frequency response/core behavior, actual T-pad network noise and tolerances remain unresolved. The updated SUT sweep script has been inspected but not executed as a file in this runtime; the reported results were independently recalculated in Python. No ratio or cartridge load is approved.


### DL-103 1:32 loading qualification

The previous rejection of LL1941 1:32 for the DL-103 applied only to the fixed 47 kΩ secondary load (approximately 46.5 Ω reflected, below the cartridge's ≥100 Ω recommendation). The PH-003 selectable-load calculation shows 102 kΩ and 511 kΩ secondary loads give approximately 100.2 Ω and 499.6 Ω, respectively. Thus 1:32 is load-feasible for the DL-103, but remains a nonpreferred alternative to 1:16 for the 40 Ω cartridge until source-impedance matching, loaded response, noise and overload are checked. The 40 Ω secondary-load setting remains unsuitable for the DL-103.


### Q4 model cross-check note

A subsequent model-identity check confirmed the 17.95047 V RMS Q4 boundary is from the ECC83S Koren model used by the reference full-chain script, with the 50 kΩ AC load and the existing 2.00907 mA / 80.76476 V quiescent point. The initial suspicion that this boundary belonged to the ECC99 candidate was a false alarm. The low-frequency report/script now explicitly marks the Quintet Red 1:32 Q4 crossing as a linear-chain extrapolation because Q3 crosses first.


## G2 LL1941 reflected-capacitance sensitivity — 2026-12-01

The 150–300 pF MM/RIAA secondary input-capacitance sweep reflects through the ideal LL1941 ratio as 38.4–76.8 nF at 1:16 and 153.6–307.2 nF at 1:32. The corresponding cartridge-inductance values for a simple 20 kHz LC resonance are 0.825–1.649 mH (1:16) and 0.206–0.412 mH (1:32). A 25 µH illustrative cartridge-inductance assumption gives resonances of 115–162 kHz and 57–81 kHz respectively; this inductance is not verified for either cartridge. The SUT report records the calculation and its limitations. LL1941 winding parasitics and actual loaded response remain unmodelled; no capacitance limit or ratio is approved.


## G2 LL1941 magnetizing-inductance / frequency-response sensitivity — 2026-12-01

The official LL1941 datasheet specifies 10 Hz–100 kHz ±1 dB only for serial 1:16, with a 10 Ω source and open/unloaded secondaries; no equivalent 1:32 response condition is stated. A first-order shunt-Lm model gives an indicative 1:16 lower bound of 0.313–0.363 H, depending on whether the stated 10 Ω includes primary DCR. Under the 0.363 H scenario, the DL-103 / 1:16 20 Hz attenuation ranges from −0.76 dB at 40 Ω loading to −2.33 dB at 500 Ω; Quintet Red remains within about −0.15 dB. These are model sensitivities, not measured transformer properties. The actual Lm and loaded response remain unknown; the flat-SUT overload screen is therefore conditional and conservative for overload if real low-frequency rolloff exists.


### DL-103 1:32 selectable-load noise extension

At 1:32 with 102 kΩ / 511 kΩ secondary loads (approximately 100.2 Ω / 499.6 Ω cartridge load), the 50 kΩ-output-load partial model gives 186.156 / 204.265 µV RMS total output noise and 72.39 / 73.80 dB S/N respectively. The 40.045 Ω setting is included only as a sensitivity case and is below the DL-103 manufacturer's ≥100 Ω minimum. The SUT noise-sweep script now includes DL-103 at both ratios and flags the noncompliant reflected-load cases.


## G2 LL1941 1:16 magnetizing-inductance sensitivity script — 2026-12-01

Added analysis/phono/ll1941_magnetizing_inductance_sensitivity.py to reproduce the first-order 1:16 Lm lower-bound and loaded-load sensitivity. The script explicitly refuses to extrapolate the 1:16 datasheet response condition to 1:32. It reports the simple-model Lm needed for ≤1 dB at 20 Hz and attenuation at 20/50/100 Hz for DL-103 and Quintet Red across the fixed47k and selectable40/100/500Ω cartridge loads. The script has been inspected but not executed as a file in this runtime; its core equations and numerical values were independently evaluated in Python. No transformer Lm measurement or loaded frequency-response measurement exists.


### LL1941 1:32 primary-inductance scaling scenario

For two identical, perfectly coupled primary halves, the ideal series-to-parallel connection change implies \(L_{m,1:32}=L_{m,1:16}/4\). Applying the 0.363 H 1:16 lower-bound scenario gives a hypothetical 0.0907 H in 1:32; the simple loaded model then gives −6.1 to −10.7 dB at 20 Hz for the DL-103 and −1.14 to −1.49 dB for the Quintet Red across 40–500 Ω. This is explicitly an ideal-winding lower-bound scenario, not a 1:32 response prediction. The datasheet specifies no 1:32 frequency response; measurement or validated equivalent-circuit data is required.


## G2 LL1941 loaded magnetizing-inductance requirement envelope — 2026-12-01T15:45:00+02:00

- [x] Generalized the LL1941 low-frequency first-order shunt-Lm calculation to both 1:16 and 1:32 connections and the three PH-003 nominal 40/100/500 Ω cartridge-referred loads.
- [x] Calculated the primary-referred Lm required for ≤1.0 dB attenuation at 20 Hz: DL-103 0.312–0.600 H (1:16) and 0.313–0.585 H (1:32); Quintet Red 0.110–0.132 H (1:16) and 0.098–0.114 H (1:32).
- [x] Cross-checked the 1:32 ideal-winding Lm scaling sensitivity using 0.363 H / 4 = 0.09075 H; predicted first-order 20 Hz loss spans −6.11 to −10.70 dB for DL-103 and −1.14 to −1.49 dB for Quintet Red.
- [x] Added `docs/G2_LL1941_LOADED_LM_REQUIREMENT_REV0_1.md` and `analysis/phono/ll1941_loaded_lm_requirement.py`; indexed both in README.md.

The calculation establishes required Lm, not actual LL1941 Lm or loaded response. The ideal 1:32 scaling is a hypothetical sensitivity only. Leakage inductance, winding capacitance, core loss/nonlinearity, frequency-dependent winding resistance, cartridge reactance and level-dependent core behavior remain excluded. No SPICE simulation, transformer measurement, physical test, circuit approval or G2 gate closure is claimed.


## G2 LL1941 PH-003 secondary-load resistor tolerance screen — 2026-12-01T15:52:00+02:00

- [x] Calculated deterministic worst-case cartridge-referred load ranges for all six 1:16/1:32, 40/100/500 Ω E96 secondary-load networks.
- [x] Compared ±1% and ±5% secondary-load resistor scenarios. Resistor-only error is approximately ±0.94–1.00% for ±1% parts and ±4.70–4.99% for ±5% parts.
- [x] Added `docs/G2_LL1941_LOAD_RESISTOR_TOLERANCE_REV0_1.md` and `analysis/phono/ll1941_load_resistor_tolerance.py`; indexed both in README.md.

Transformer DCR tolerance, relay contact resistance, wiring resistance, cartridge impedance variation and temperature effects remain excluded. This is deterministic corner analysis, not Monte Carlo. No resistor grade, load value, relay topology or circuit is approved.


## G2 E88CC direct-active MC noise sensitivity at JJ typical point — 2026-12-01T16:02:33+02:00

- [x] Re-evaluated the existing Blencowe empirical average-triode noise equation at both the preliminary MM candidate point (1.6313 mA, 4.3784 mS) and the JJ E88CC datasheet typical point (15 mA, 12.5 mS).
- [x] Calculated 200 Hz–20 kHz integrated estimates of 0.55084 µV RMS and 0.70961 µV RMS respectively; the JJ-typical-point estimate is 1.289× the candidate-point estimate.
- [x] Recomputed cartridge-source added-noise penalties: DL-103 13.921/16.050 dB and Quintet Red 21.343/23.530 dB (candidate/JJ typical).
- [x] Added `docs/G2_E88CC_ACTIVE_MC_NOISE_SENSITIVITY_REV0_1.md` and `analysis/phono/e88cc_active_mc_noise_sensitivity.py`; indexed both in README.md.

This is an empirical average-triode model sensitivity, not a JJ-specific noise prediction. No tube noise measurement, SPICE noise simulation, active-MC operating-point design or architecture approval is claimed.


## G2 explicit MM input-network loading model cross-check — 2026-12-01T16:03:15+02:00

- [x] Compared the existing 47 kΩ / single-total-capacitance cartridge model with the explicit candidate input network: 49.3 kΩ, 50 pF fixed shunt, 2.2 µF grid coupling, 1 MΩ grid return and E88CC Miller capacitance.
- [x] Evaluated both JJ typical (31.24 pF Miller) and Koren (49.93 pF Miller) cases at 150/200/250/300 pF total cartridge capacitance.
- [x] Found maximum normalized response-shape difference below 0.003 dB over 20 Hz–20 kHz for all eight cases; the simplified model is adequate for this stated linear loading screen.
- [x] Added docs/G2_MM_INPUT_NETWORK_LOADING_CROSSCHECK_REV0_1.md and analysis/phono/mm_input_network_loading_crosscheck.py; indexed both in README.md.

The calculation uses fixed |Av|=19.1, the existing lumped cartridge R-L model and an assumed 50 pF fixed parasitic. It does not measure assembled input capacitance or establish PH-002. No LTspice simulation, nonlinear tube simulation, physical measurement or circuit approval is claimed.


## G2 MM/MC phono-noise interface-load correction — 2026-12-01T16:28:00+02:00

- [x] Cross-checked the 50 kΩ sensitivity labels in the MM and LL1941 SUT-fed partial-noise reports against the documented G3 relay T-pad source/load arrangement.
- [x] Corrected both reports: the documented maximum-volume interface presents approximately 100 kΩ to the preceding phono output (fixed 50 kΩ series resistor plus 50 kΩ buffer input); 50 kΩ remains a direct-termination sensitivity case only.
- [x] Preserved all original numerical calculations and appended dated clarifications to `docs/G2_MM_INTEGRATED_PARTIAL_NOISE_BUDGET_REV0_1.md` and `docs/G2_MC_SUT_INTEGRATED_PARTIAL_NOISE_SCREEN_REV0_1.md`.
- [x] Re-opened both committed files and confirmed the amendments are present.

Commits: `38d558822145be7b951bb39de4994cd39b9a8d12` (MM report) and `0811d704f9a2596cf45036e0099512b97e74a1e4` (MC/SUT report). These are documentation corrections only. The T-pad, phono loading and circuit values remain proposals; T-pad state-dependent resistor noise, actual source/buffer impedances and parasitics remain open. No SPICE simulation, physical measurement or gate approval is claimed.


## G3 relay T-pad all-code thermal-noise calculation — 2026-12-01T16:40:00+02:00

- [x] Built an independent nodal model of all 128 states of the proposed seven-section 50 kΩ binary T-pad, contracting bypassed sections exactly.
- [x] Confirmed output Thevenin resistance remains 25 kΩ for every code with exact matched sections, 50 kΩ source termination and 50 kΩ buffer termination; numerical deviation from 25 kΩ was below 1.7×10⁻¹⁰ Ω.
- [x] Calculated 20.0097 nV/√Hz at 290 K and 2.8284 µV RMS over 20 Hz–20 kHz at the buffer input.
- [x] Added `docs/G3_TPAD_ALL_CODE_NOISE_REV0_1.md` and reproducible `analysis/volume_control/tpad_all_code_noise.py`; indexed both in README.md.
- [x] Re-opened both new files and the README index after commits.

Commits: `23d6cd175b3cad66e49578bffefea1d880f227dc` (calculation script), `7387fad341e9c5ef0518184ae349d55fb257ce46` (report), and `4677b6c343693dbe64f2a03a522b982d854b18d2` (README index). The numerical nodal cross-check was executed in the analysis runtime; the committed Python script was read back but not executed from the repository runtime. Ideal contacts and exact matched resistor values are assumed. Real relay/contact/parasitic effects, unequal terminations, tube/buffer noise and full output-referred PERF-006 budget remain open. No SPICE simulation, physical measurement or design approval is claimed.


## G3 relay T-pad source-impedance sensitivity — 2026-12-01T16:50:00+02:00

- [x] Evaluated all 128 attenuation codes with external source resistance of 0/100/600/2,200 Ω in series with the fixed 50 kΩ source resistor.
- [x] Confirmed maximum-volume insertion loss changes from −6.0206 dB to −6.2096 dB at the 2.2 kΩ reference case; normalized 0.5 dB binary code law remains invariant in the ideal matched resistive model.
- [x] Calculated output Thevenin resistance and integrated resistor noise for every code; at 2.2 kΩ external source resistance, Rth spans 25.000–25.538 kΩ and noise spans 2.8284–2.8587 µV RMS (20 Hz–20 kHz, 290 K).
- [x] Calculated isolated inter-channel level error of 0.1890 dB for a 0 Ω versus 2.2 kΩ source-resistance mismatch; this consumes part of PERF-009's 0.5 dB budget.
- [x] Added `docs/G3_TPAD_SOURCE_IMPEDANCE_SENSITIVITY_REV0_1.md` and `analysis/volume_control/tpad_source_impedance_sensitivity.py`; indexed both in README.md.

Commits: `3f36a18851c6cdf6e5a7d1e767e9cc8ea0bdc852` (script), `3c5127c7a67c53434d5933105553084bec38e199` (report), and `042c7fdfe3faf013e8bf582e49eecb2bd46cc94f` (README). Nodal calculations were executed in the analysis runtime; committed script read-back/execution from repository runtime remains outstanding. The 2.2 kΩ source is a sensitivity bound, not an actual selected source specification. Actual source selector output impedance, channel mismatch, relay contacts, parasitics and frequency dependence remain open. No SPICE simulation, physical measurement or design approval is claimed.


## G3 relay T-pad output-capacitance budget — 2026-12-01T17:00:00+02:00

- [x] Used the all-code 25 kΩ output Thevenin result to calculate the additional 20 kHz attenuation caused by lumped output-node capacitance.
- [x] Calculated maximum total capacitance of 48.58 pF for a 0.10 dB allocation, 77.48 pF for 0.25 dB and 111.19 pF for the full 0.50 dB PERF-001 allowance.
- [x] Added `docs/G3_TPAD_OUTPUT_CAPACITANCE_BUDGET_REV0_1.md` and `analysis/volume_control/tpad_output_capacitance_budget.py`; indexed both in README.md.

Commits: `301a976aa4c588caf93504fc107135c38a284aae` (script), `74089a3400340daf65e467011a9ab9c4d21d2f39` (report), and `6b4b08c992af80bb905a0608ba191a2e8bbee5c9` (README). This is a lumped single-pole interface constraint, not a complete AC simulation. Actual E88CC buffer input capacitance, relay/layout parasitics and downstream response remain unknown. The 0.10 dB value is a proposed allocation, not an approved requirement. No SPICE simulation, physical measurement or design approval is claimed.


## G3 T-pad / E88CC volume-buffer input-capacitance screen — 2026-12-01

- [x] Extended the matched 50 kΩ T-pad output-node shunt-capacitance limit from 20 kHz to the full PERF-001 upper frequency of 50 kHz.
- [x] Calculated 50 kHz total-capacitance limits at 25.000 kΩ Rth: 19.43 pF for 0.10 dB, 30.99 pF for 0.25 dB and 44.48 pF for 0.50 dB. At the 25.538 kΩ source-impedance sensitivity bound, the corresponding limits are 19.02 / 30.34 / 43.54 pF.
- [x] Estimated candidate E88CC cathode-follower input capacitance at 3.156 pF using JJ datasheet Cgk/Cga and the existing model-derived gm/rp operating-point values. The conservative interelectrode-only bound is 3.1–4.5 pF.
- [x] Calculated 0.00267 dB nominal 50 kHz loss from the 3.156 pF input estimate; other nominal parasitic allowance is approximately 16.28 pF for the proposed 0.10 dB allocation.
- [x] Added `docs/G3_TPAD_BUFFER_INPUT_CAPACITANCE_SCREEN_REV0_1.md` and `analysis/volume_control/tpad_buffer_input_capacitance_screen.py`; indexed both in README.md.

Commits: `9e729880d3c4ae55256e46813083b6a40c5b2060` (report), `0b5a8aefa0eff6fa26e44fcb702262191b49b51d` (script), and `e2210c34e79078fd8a24b086c4c03d84557a42ee` (README). The report and script were re-opened from the repository after creation. The closed-form equations were independently evaluated in the analysis runtime; the repository script itself was not executed in this session. The input-capacitance estimate uses a reused, model-derived E88CC cathode-follower point and excludes the actual tone-network load, socket/PCB/wiring and relay parasitics. No SPICE simulation, physical measurement or design approval is claimed.


## G3 maximum-volume T-pad and E88CC buffer partial noise reassessment — 2026-12-01

- [x] Recomputed the maximum-volume resistor-noise output transfer using the current D-026 MNA line-stage gain (+22.586 dB), candidate 0.959813 E88CC follower gain, proposed −6.00 dB tone-flat loss and proposed −0.62 dB RCA output-stage correction.
- [x] Corrected the stale D-023-dependent RCA pad-noise estimate of 16.61 µV RMS to 17.062 µV RMS over 20 Hz–20 kHz (unweighted), conditional on the current candidate transfer.
- [x] Applied the Blencowe average-ECC88 shot-plus-flicker model at the candidate 12.007 mA / 11.143 mS point: 0.6597 µV RMS grid-referred over 200 Hz–20 kHz; output-referred candidate buffer contribution is 3.979 µV RMS at the RCA connector.
- [x] RSS-combined only like-bandwidth 200 Hz–20 kHz contributions: 16.985 µV pad noise and 3.979 µV buffer noise, giving 17.445 µV RMS partial unweighted output noise.
- [x] Added `docs/G3_VOLUME_CONTROL_PARTIAL_NOISE_REASSESSMENT_REV0_1.md` and `analysis/volume_control/tpad_buffer_partial_noise.py`; corrected Section 11's obsolete output-referred values in `docs/G3_VOLUME_CONTROL_COMPARISON.md`; indexed both new files in README.md.

Commits: `374545c9f78764783abfd83b6857dc0674dbdad3` (report), `a7181dde83a96500dbce7b78f814f808eb44aaa4` (initial script), `b880b553a24081662f33e765f3b768247b034c56` (corrected script transfer reference plane), `00f0dab460d7e939082fa11d076d9302b54f759a` (volume-control comparison correction), and `ba400fe6451d5633c38338e8583b476fc6075dcd` (README). The script was re-opened after correction. The equations were independently evaluated in the analysis runtime. The empirical tube-noise model is not JJ-specific and covers only 200 Hz–20 kHz; the result is not A-weighted and is not a complete PERF-006 budget. Tone-network, D-026 and RCA transfer assumptions remain candidates. XLR output-referred noise remains unresolved. No SPICE noise simulation, physical measurement or design approval is claimed.

Numerical rounding correction after independent recalculation: `4e31408de10f043631ffb811b746baf24076393f` (partial-noise report) and `03b80d597a1764874db9fa220c4a0287c5c4f7d2` (volume-control comparison). Values are rounded from the full-precision calculation; the independent result is 17.0618 µV RMS, reported as 17.062 µV RMS.


## G3 A-weighted maximum-volume partial noise reassessment — 2026-12-01

- [x] Independently evaluated the A-weighted T-pad resistor-noise integral over 20 Hz–20 kHz and the Blencowe average-ECC88 estimate over its restricted 200 Hz–20 kHz model band.
- [x] Cross-checked the 1 kHz A-weighting normalization (+0.00014 dB), expected reduction relative to unweighted noise, common output reference plane and RSS combination.
- [x] Calculated a conditional two-source RCA output partial of 13.90395 µV RMS A-weighted, equivalent to 103.16 dB relative to 2 V RMS. This is not a complete PERF-006 result; it leaves a conditional 32.735 µV RMS RSS allocation only if the stated assumptions hold.
- [x] Added `docs/G3_VOLUME_CONTROL_A_WEIGHTED_PARTIAL_NOISE_REV0_1.md` and `analysis/volume_control/tpad_buffer_a_weighted_noise.py`.

Commits: `eddd5f0e06b7e2364e223a557f3389a1f6c1b00e` (script) and `fae9c336e252553d32f96afd4cdf47f56285bf13` (report). Both files were fetched again from the repository and their content inspected. The equations and reported numbers were independently evaluated in the analysis runtime; the committed script itself was not executed from a project checkout. README index commit: `927ae3471b2274125ea015bdacc402457ede0724`; STATUS commit: `461f9e58cc02d6d25388fc6987d3838c96ed419e`. Both index/status changes were subsequently re-opened from GitHub.

Limitations: the 25 kΩ source is an ideal matched T-pad Thevenin model; transfer gain uses candidate D-026, E88CC buffer, tone-flat and RCA corrections. The Blencowe tube estimate is an average-population model and is not extended below 200 Hz. Tone-network resistor noise, D-026 tube noise, RCA stage noise, source/selector, relay, PSU, heater, layout and other contributions remain excluded. No SPICE simulation, physical measurement, requirement verification or gate approval is claimed.


## G3 D-026 input-load / tone-network output-resistance interface screen — 2026-12-01

- [x] Used the current D-026 MNA's 50 kHz equivalent input capacitances (8.323 pF nominal, 18.661 pF stress) with the 1 MΩ grid return to calculate a passive tone-network output-resistance screen.
- [x] Solved the complex divider analytically for 0.10 / 0.25 / 0.50 dB loading allocations at 50 kHz. Stress-case maximum real output resistance is 9.910 / 21.473 / 36.913 kΩ respectively.
- [x] Independently cross-checked the closed-form limit, C→0 resistive-load limit and illustrative divider losses. Corrected the report's illustrative loss table after a numerical argument-order error was identified; the corrected report was re-opened.
- [x] Added `docs/G3_D026_TONE_NETWORK_RTH_INTERFACE_SCREEN_REV0_1.md` and `analysis/volume_control/d026_tone_network_rth_interface.py`; both were re-opened from GitHub.

Commits: `a67f377241ca5fb1a776a8cdfd6c0eee77423c1b` (script), `07c9fc6a812d63d34437d367b7c62e9938f2b832` (initial report), and `17f5b8c5456f34c676e01dedf1bc1a3f6a99bd9e` (corrected report). README index commit: `927ae3471b2274125ea015bdacc402457ede0724`; STATUS commit: `461f9e58cc02d6d25388fc6987d3838c96ed419e`. Both index/status changes were subsequently re-opened from GitHub.

**Limitations:** pure-resistive tone-network output impedance approximation; D-026 input represented by a parallel 1 MΩ/equivalent-C screening model rather than its full frequency-dependent admittance; 0.10 dB is a proposed allocation, not an approved requirement. No tone topology or component values selected; no SPICE simulation, physical measurement or gate approval claimed.

## G3 James passive tone-network loaded MNA screen — 2026-12-01

- [x] Recovered the complete James passive bass/treble topology and published standard-value component set from Ramón Vargas Patrón's 2004 technical analysis.
- [x] Built a loaded complex nodal-admittance model including the 150 Ω assumed source, split bass/treble potentiometers, all four capacitors, R5, D-026 1 MΩ grid return and 18.661 pF stress equivalent input capacitance.
- [x] Minimax-searched both control positions over 10 Hz–50 kHz. The best flat response is approximately −21.03 dB insertion, with 0.0232 dB peak-to-peak variation; the optimum controls are near 90% track position.
- [x] Calculated four control-corner responses and flat-position output impedance. The 50 kHz output-impedance magnitude is approximately 5.152 kΩ; D-026 stress capacitance adds approximately 0.0044 dB at 50 kHz relative to zero equivalent capacitance.
- [x] Rejected this James component set as the project-leading candidate because the approximately 21 dB loss would reduce the current candidate connector gain to approximately −5.44 dB. Achieving +10 dB net gain would require approximately +38.03 dB active gain after the volume control, about 15.44 dB more than the present D-026 candidate.
- [x] Added `docs/G3_JAMES_TONE_NETWORK_LOADED_MNA_SCREEN_REV0_1.md` and `analysis/volume_control/james_tone_network_loaded_mna.py`; indexed both in README.md.

Commits: `aa4b35f9220f38aa75ab1cd4ba9193e59241751c` (initial script), `c476951ed0f34cb0f1998aaf2f81131a4746076a` (initial report), `35af8e152d20fb857f3075e301316ad30cb0400b` (corrected source-node MNA), `f151d6aac6b4061fca4ddd75ab42e9906449bcb4` (corrected report), and `050a89a64ee737777fe38bfc6e82de1f398cfcf7` (README index). The source-node topology correction was made after inspection identified that the treble C3 branch must connect to the common finite-impedance input node, not directly to the ideal source. The corrected calculation was independently evaluated in the analysis runtime. The committed script was inspected but not executed from a project checkout. No SPICE simulation, physical measurement, resistor-noise integration, component-tolerance analysis, requirements change or G3 gate approval is claimed.

Limitations: 150 Ω is a project screening assumption, not a measured buffer impedance. The D-026 capacitance is a constant equivalent-C approximation, not the complete frequency-dependent input admittance. Ideal linear potentiometer tracks, contacts and parasitics are assumed. The James network is a rejected comparison candidate; continue the low-loss restricted-range topology synthesis.

## G1 D-026 ECC83S series-grid-source tube-noise MNA — 2026-12-01

- [x] Correctly represented each ECC83S section's Blencowe grid-referred voltage noise as an ideal series source between separate external and internal grid nodes, using three MNA auxiliary current unknowns. No grid node is clamped to ground.
- [x] Propagated the Q1/Q2/Q3 independent noise sources through the closed D-026 global-feedback MNA, including coupling networks, grid stoppers, grid returns, tube inter-electrode capacitances, 22 pF compensation, output load and nominal/stress parasitics.
- [x] Integrated unweighted and mathematical A-weighted tube-only noise over 200 Hz–20 kHz. Nominal internal-output RSS: 14.1007 µV RMS unweighted and 11.3209 µV RMS A-weighted; stress: 14.1171 µV RMS and 11.3256 µV RMS.
- [x] Cross-checked the analytic Blencowe Eq. (6) input-noise integral (1.04554 µV RMS per gain triode; 1.02306 µV RMS follower), the Q1 1 kHz series-source transfer (+22.604 dB) against the D-026 closed-loop gain (+22.586 dB), Q3 feedback suppression from 0.9730 V/V open-loop to 0.04335 V/V closed-loop, and integration convergence from 1,001 to 10,001 logarithmic frequency points.
- [x] Added `docs/G1_D026_ECC83_SERIES_GRID_NOISE_MNA_REV0_1.md` and `analysis/line_stage/d026_ecc83_series_grid_noise_mna.py`; indexed both in README.md.

Commits: `165ed64c41863de976c5446f6a9c2abe598cdefd` (script), `b26413c86ca5b9f3d39252cfead01563e4f39a58` (initial report), `c0eebb5860c8157c605c45172cd2d21a6841ce27` (corrected report with feedback-open cross-check), and `6e771b07e00fd6fc95587891ed0818381b79193a` (README index). The MNA formulation and reported numerical results were evaluated in the analysis runtime. The committed script was inspected but not executed from a project checkout. This is a tube-generated partial noise result at the internal D-026 output, limited to 200 Hz–20 kHz; resistor noise, noise below 200 Hz, downstream stages, heater/PSU/layout noise, tube spread and ageing remain excluded. No SPICE noise simulation, physical measurement, PERF-006 verification, design approval or G1 gate closure is claimed.

## G1 D-026 ECC83S resistor thermal-noise MNA — 2026-12-01

- [x] Propagated Johnson-Nyquist noise from all explicit D-026 resistors through the closed-loop augmented MNA using independent Norton current sources.
- [x] Correctly handled resistors embedded in series RC branches using terminal current PSD (4kTR/|Z_{branch}|^2), including feedback resistor, grid stoppers and input coupling branch.
- [x] Used shorted-input noise conditions (0 Ω external source resistance) and 290 K. Nominal/stress grid-stopper and parasitic cases were calculated over 20 Hz–20 kHz and 200 Hz–20 kHz.
- [x] Calculated resistor-only 200 Hz–20 kHz A-weighted RSS of 10.9098 / 15.9076 µV RMS nominal/stress. Combined with the matching-bandwidth D-026 tube-only result, internal-output partial is 15.7221 / 19.5270 µV RMS A-weighted.
- [x] Identified K1 cathode resistor (about 8.51 µV) and G1 grid stopper (6.02 µV nominal, 13.00 µV stress) as dominant resistor-noise terms.
- [x] Added `docs/G1_D026_ECC83_RESISTOR_NOISE_MNA_REV0_1.md` and `analysis/line_stage/d026_ecc83_resistor_noise_mna.py`; indexed both in README.md.

Commits: `14382739cb64f23cf0e138f4da938adec85473e8` (script), `ea17bb84ca0e727e6383cb29c1fa9a0789ec17ea` (report), and `3c92a72017c1ebe324ca7387f52c4da6eb4d65b6` (README index). The resistor-noise MNA equations and reported values were independently evaluated in the analysis runtime. The committed script was inspected but not executed from a project checkout. The result is a D-026 internal-output partial only; downstream stage noise, E88CC buffer, tone network, source selector, relay contacts, heater/PSU/layout noise, microphonics, grid current, tube spread and ageing remain excluded. No SPICE noise simulation, physical measurement, PERF-006 verification, design approval or G1 gate closure is claimed.

## G3 low-loss passive bass/treble network candidate — 2026-12-01

- [x] Re-parameterized the traceable James-family passive topology into a new symmetric/restricted-range candidate; explicitly not represented as a reproduction of ESP Figure 3.
- [x] Candidate values: R1=10 kΩ, R2=R6=20 kΩ linear pots, R3=10 kΩ, R4=680 Ω, R5=1.5 MΩ, C1=C2=51 nF, C3=C4=2.0 nF.
- [x] Loaded complex MNA with 150 Ω assumed source, D-026 1 MΩ // 18.661 pF stress equivalent: flat at 50%/50%, −6.513 dB at 1 kHz; 0.1331 dB peak-to-peak over 10 Hz–50 kHz.
- [x] Control sweep: maximum simultaneous boost +5.662 dB and maximum cut −8.070 dB relative to flat over 10 Hz–50 kHz.
- [x] Output impedance flat: 10.86 kΩ at 20 Hz, 6.13 kΩ at 1 kHz, 2.90 kΩ at 20 kHz and 2.77 kΩ at 50 kHz. Worst D-026 capacitive-load increment across control settings at 50 kHz is 0.0717 dB, below the provisional 0.10 dB allocation.
- [x] Conditional maximum-volume connector gain allocation is +9.076 dB, within PERF-011's +6 to +12 dB range, using current candidate gain terms only.
- [x] 2,000-sample Monte Carlo (seed 20261201; fixed resistors ±5%, pot totals ±20%, capacitors ±10%, wiper positions 0.48–0.52, independent uniform distributions) gives 95th-percentile flat-response ripple 0.438 dB and 99th-percentile 0.494 dB; matched capacitor pairs improve these percentiles to 0.369 / 0.432 dB.
- [x] Added `docs/G3_SYMMETRIC_JAMES_TONE_NETWORK_CANDIDATE_REV0_1.md` and `analysis/volume_control/symmetric_james_tone_network_candidate.py`; indexed both in README.md.

Commits: `0685e93706617fa8abd43382bc37c0f569574845` (script), `3cfb8645f18e3f01d2e7e203e4f42be3ffd8d74f` (initial report), `b6328b8c1398c41b13dc7dc976190ffdb233a72c` (corrected exact sweep extrema), and `2ca01b0c6053db9f9493051e7f689b5870bbcbfd` (README index). The MNA and Monte Carlo results were independently evaluated in the analysis runtime; the committed script was inspected but not executed from a project checkout. The 150 Ω source and constant 18.661 pF D-026 stress load are assumptions. Exact D-026 input admittance, resistor/wiper noise, component production distributions, direct-bypass matching, full-system response and stability integration remain open. No requirements or approved decisions changed; no SPICE simulation, physical measurement or G3 gate approval is claimed.

## G3 passive tone network + D-026 combined MNA — 2026-12-01

- [x] Connected the proposed James-family tone network directly to the D-026 external first-grid node through its actual 0.47 µF input coupling capacitor and grid stopper. Removed the previous separate 1 MΩ // 18.661 pF equivalent-C load to avoid double counting.
- [x] Retained the D-026 three-triode linearization, inter-electrode capacitances, grid returns, coupling networks, 22 pF compensation, 30 kΩ / 22 µF global feedback, 100 kΩ output load and nominal/stress parasitics.
- [x] Flat-control combined response: nominal 1 kHz gain +16.0834 dB, relative response −0.2376/+0.1055 dB over 10 Hz–50 kHz (0.3430 dB p-p); stress +16.0475 dB, −0.0369/+0.1107 dB (0.1476 dB p-p).
- [x] Conditional connector gain allocation: +9.0865 dB nominal / +9.0507 dB stress, within PERF-011's +6 to +12 dB range using current candidate gain terms.
- [x] Recomputed return-ratio stability for flat, both-boost, both-cut and mixed tone settings. Worst stress phase margin 72.59°; worst stress gain margin 21.43 dB. One unity crossover and one descending −180° crossing were found in the 1 Hz–100 MHz scan for each case.
- [x] Checked the determinant-lemma identity at 1 kHz, unity crossover and phase crossover; maximum residual was below 4.21e−10 in the tested scenarios.
- [x] Added `docs/G3_D026_COMBINED_TONE_LINE_STAGE_MNA_REV0_1.md` and `analysis/line_stage/g3_tone_d026_combined_mna.py`; indexed both in README.md.

Commits: `36233e6da6af2898df8a59b4bdd853afb7403c05` (script), `37716fa0822d7d21109150e9fb3cffe86b3fe645` (report), and `1028fb2d19c39a95aed3ae11890caf25d2405459` (README index). The combined MNA, stability and determinant-identity calculations were independently evaluated in the analysis runtime; the committed script was inspected but not executed from a project checkout. The 150 Ω source, 10/50 pF output-stage capacitance cases and 5/15 pF internal stray cases remain assumptions. No SPICE simulation, nonlinear transient analysis, physical measurement, PERF-001/PERF-011 verification, design approval or G1/G3 gate closure is claimed.

## G3 tone + D-026 combined tube/resistor noise MNA — 2026-12-01

- [x] Propagated D-026 ECC83 tube noise through the combined passive-tone + actual D-026 input network using three ideal series grid-noise sources and augmented MNA.
- [x] Propagated all explicit tone-network and D-026 resistor thermal noise through the same combined MNA using independent Norton current sources; correctly treated series-RC branch resistor noise as 4kTR/|Zbranch|².
- [x] Used shorted-input termination through the assumed 150 Ω active-buffer output impedance, but did not count that active equivalent impedance as a Johnson-noise resistor. Temperature 290 K; integration 200 Hz–20 kHz.
- [x] Nominal tube-only A-weighted partial 11.3194 µV; resistor-only 16.0381 µV; combined 19.6304 µV RMS at the internal D-026 output.
- [x] Stress tube-only A-weighted partial 11.3237 µV; resistor-only 19.7462 µV; combined 22.7627 µV RMS at the internal D-026 output.
- [x] Identified tone-network R1/R3, treble-pot track, D-026 K1 cathode resistor and D-026 input grid stopper as dominant resistor-noise contributors.
- [x] Added `docs/G3_D026_COMBINED_TONE_LINE_STAGE_NOISE_REV0_1.md` and `analysis/line_stage/g3_tone_d026_combined_noise_mna.py`; indexed both in README.md.

Commits: `7a786a50168619ea336cdbcbb48250f759ffc035` (script), `a4ca6d2566db51b78fe88f5cccd7752e0822ff03` (report), and `8974eb927b6dfa06d6515f490c6e8dc9a321777a` (README index). The combined MNA and noise integrations were independently evaluated in the analysis runtime; the committed script was inspected but not executed from a project checkout. The result excludes E88CC buffer and T-pad noise, wiper/contact noise, RCA/XLR output-stage noise, PSU/heater/layout noise, noise below 200 Hz, tube spread and ageing. No SPICE noise simulation, physical measurement, PERF-006 verification, design approval or G1/G3 gate closure is claimed.

## G3 maximum-volume T-pad + E88CC + tone + D-026 partial noise budget — 2026-12-01

- [x] Added maximum-volume T-pad resistor noise using Rth=25 kΩ (50 kΩ fixed series resistor || 50 kΩ E88CC grid termination) at 290 K.
- [x] Added the empirical E88CC buffer intrinsic noise estimate (gm=11.143 mS, Ia=12.007 mA, sigma=0.6, K=6.2e−14) and candidate Av=0.959813.
- [x] Propagated both upstream sources through the combined passive-tone + actual D-026 MNA with 150 Ω assumed active-buffer output impedance; the 150 Ω is a termination, not a Johnson-noise source.
- [x] Combined with the existing D-026 ECC83 tube noise and all tone/D-026 resistor noise over the common 200 Hz–20 kHz band.
- [x] Nominal total modeled partial at internal D-026 output: 24.2258 µV RMS A-weighted (30.0767 µV unweighted). Stress: 26.7982 µV RMS A-weighted (33.3796 µV unweighted).
- [x] Conditional RCA partial after candidate −0.62 dB scalar correction: 22.5568 µV nominal / 24.9520 µV stress A-weighted. RCA output-stage noise remains excluded.
- [x] Added `docs/G3_PREOUTPUT_PARTIAL_NOISE_BUDGET_MNA_REV0_1.md` and `analysis/line_stage/g3_preoutput_partial_noise_budget_mna.py`; indexed both in README.md.

Commits: `ab1f97baa6714b354d31426cdfd62c1aaf04cf66` (script), `68ede291ba2e7c139fe5a63f49283dee4896fa5e` (report), and `6a07a4f7c2ef49c1714a6fe7211c50fc8c0559a1` (README index). The integrated noise results were independently evaluated in the analysis runtime; the committed wrapper script was inspected but not executed from a project checkout. The result remains restricted to 200 Hz–20 kHz and excludes E88CC buffer resistor noise, wiper/contact noise, RCA/XLR output-stage noise, PSU/heater/layout noise, noise below 200 Hz, tube spread and ageing. No SPICE noise simulation, physical measurement, PERF-006 verification, design approval or G1/G3 gate closure is claimed.

## Integrated G3 + D-026 + ECC99 RCA MNA — JJ datasheet capacitance correction — 2026-12-01

- [x] Cross-checked the third-party ECC99 Koren capacitances against the JJ datasheet. Koren library: Cgk=2.3 pF, Cga=2.2 pF, Cak=1.0 pF. JJ datasheet: Cg/k=5.8 pF, Cg/a=5.1 pF, Ca=0.91 pF (system I) / 0.81 pF (system II). Rev 0.1 remains a Koren-capacitance sensitivity case only; its integrated input-admittance/response/stability values are superseded for the primary design basis.
- [x] Rebuilt the integrated 32-unknown tone + D-026 + parallel-ECC99 RCA MNA using the JJ datasheet capacitances. Proposed ECC99 input interface: one common 1 MΩ grid return to +96.41 V reference, 1 kΩ stopper per triode, 5/15 pF grid-bus stray.
- [x] Updated ECC99 input impedance: 997.6 kΩ at 1 kHz; 279.4 kΩ at 50 kHz. The 100 kΩ load placeholder is removed and the ECC99 input is explicitly represented.
- [x] Integrated flat response 10 Hz–50 kHz: 0.3373 dB p-p nominal / 0.1554 dB p-p stress. Conditional complete-system gain +9.096 / +9.060 dB. RCA output impedance 69.42 Ω at 20 Hz, 59.26 Ω at 1 kHz and 59.25 Ω at 20 kHz.
- [x] Recomputed D-026 return ratio across tone-control corners: worst stress phase margin 72.98°, gain margin 22.11 dB. Determinant-lemma cross-check residual below 4.0e−11.
- [x] Recomputed integrated RCA noise with T-pad, E88CC, tone-network, D-026 and ECC99 resistor/tube sources. Device partial 22.5896 µV nominal / 24.9857 µV stress A-weighted (200 Hz–20 kHz) using the ECC83-coefficient ECC99 proxy; alternative E88CC-coefficient proxy gives 22.5927 / 24.9885 µV. This includes the 6.8 kΩ E88CC cathode-resistor noise (0.1538 / 0.1532 µV A-weighted). External 10 kΩ load thermal noise is 0.00832 µV A-weighted and is reported separately.
- [x] Added `analysis/line_stage/g3_tone_d026_ecc99_integrated_mna_rev0_2.py`, `docs/G3_D026_ECC99_INTEGRATED_RCA_MNA_REV0_2.md`, `analysis/line_stage/g3_tone_d026_ecc99_noise_mna_rev0_2.py` and `docs/G3_D026_ECC99_INTEGRATED_RCA_NOISE_REV0_2.md`; indexed all in README.md.
- [x] Added a supersession erratum to the Rev 0.1 report. No previous Rev 0.1 arithmetic is claimed to be wrong; its capacitance basis is now only a sensitivity case.

Commits: `60fbff1aada897fdfebd27b789bd4c7970f6799e` (initial Rev 0.2 AC script), `8b84969b5c49c46480e3f18b4a1acbf2df138105` (script clarification), `dd7e0191812b9c17004c1b1f3f0e075574594ab0` (AC report), `f6b1477bfa6cab1d860b2921436f7be3311b718d` (Rev 0.1 supersession erratum), `08aafe0fecf36fe3a5f22ecae5a34d978c06e428` (noise script), `24c6cf818808f292271a53e0d89d4f8dd2fbe596` (external load-noise correction), `dbae9d903a1d6ea0c3ea731e05bfd34fe46ac2ab` (E88CC cathode-resistor noise addition), `1b0e66a1109ef8edbe42fef2be35faaee6393720` (noise report), `995b06d8b284d6da43e8bae7e7aa4d111354816b` (load-noise report correction), `840244dcb247b7054533ded789b9d9db1f5e3f53` (initial E88CC cathode-resistor report update), `b4ea4f0540fdbd986f4efe628fa41d47b478071f` (final noise-script exclusion wording), `e0162d6baa46fc98b086c9f2ca15e3edaf449efe` (noise totals/table correction), `4348ec5d4fdcffb14612b83f0e501894d9299d8c` (final exclusion cleanup), `c904ae5a62c7becb856cb1941dd7eb5258f3e4cd` (README index), and `824dd6e0f72f8760dad98b9a6dc9b0af012c148c` (G4 candidate interface note). Calculations were independently evaluated in the analysis runtime; committed scripts were inspected but not executed from a project checkout. ECC99 noise coefficients remain unverified; the two Blencowe coefficient sets are sensitivity examples only. The 1 MΩ grid return, 1 kΩ stoppers and AC-grounded bias reference remain proposals. No SPICE simulation, physical measurement, PERF-001/PERF-006/PERF-007/PERF-011 verification, design approval or G1/G3/G4 gate closure is claimed.

## D-026 ECC83 → parallel ECC99 RCA nonlinear cascade — 2026-12-01

- [x] Re-ran the D-026 quasi-static nonlinear model with the proposed 1 MΩ ECC99 grid-return load instead of the earlier 100 kΩ calculation placeholder.
- [x] Fed the actual D-026 output waveform, including its H2–H10 content, into the parallel-ECC99 output-stage nonlinear solver. This is a phase-domain cascade calculation, not a SPICE simulation.
- [x] For 1 V RMS RCA output into 10 kΩ: D-026 input 79.128 mV RMS, D-026/ECC99 grid drive 1.07302 V RMS, required source 0.34929 V RMS at maximum volume/flat tone, cascaded THD 0.003713%.
- [x] For 5 V RMS RCA output into 10 kΩ: D-026 input 395.661 mV RMS, grid drive 5.36525 V RMS, required source 1.74654 V RMS at maximum volume/flat tone, cascaded THD 0.018646%.
- [x] Conservative stage-magnitude sums (no harmonic cancellation credited): 0.008704% at 1 V and 0.043791% at 5 V; both below the existing 0.010% / 0.100% limits in the model.
- [x] 1024/2048-point phase-sampling repeat changed cascade THD by 3.0e−8 percentage points at 1 V and 2.5e−7 percentage points at 5 V.
- [x] At 5 V, ECC99 Vgk remains −4.405 to −3.443 V; average/peak plate dissipation is 2.665/2.775 W per section; common 2.8 kΩ cathode-resistor average/peak power is 3.576/4.090 W. Retain 10 W resistor rating class as the minimum candidate starting point, pending thermal review.
- [x] Recorded ECC99 plate-dissipation source ambiguity: accessible JJ-branded datasheet copies state Wa=3.5 W or 5 W without a clear per-section qualifier. Use 3.5 W/section as the conservative working interpretation pending direct current manufacturer confirmation. The calculated 2.775 W/section is below this working limit by 0.725 W.
- [x] Added `analysis/line_stage/g3_d026_ecc99_nonlinear_cascade.py`, `docs/G1_G4_D026_ECC99_NONLINEAR_CASCADE_REV0_1.md`, updated the G4 candidate report and indexed both files in README.md.

Commits: `7f6a0ceac26f09260b4366d0641aef2dc4e4aa60` (cascade script), `f766a8312c5a3bd19f1e951fb801b76bde7e7776` (cascade report), `bf828ac456e10892ae7d5003f62de88722345135` (exact datasheet-copy URLs), `6742f7a12e922ef2c600b0addf742db5ecb022e1` (G4 candidate update), and `bf8b5298d8d3a29243c7ecd4608f338bf3072d60` (README index), `8c33c010f82f4ca00b800bc8a661bc980268dee4` (ECC99 capacitance-copy sensitivity note), `40402b167927ddba3a3a525614f808418ba0491c` (G4 capacitance-copy note), `aeb4bf4c498a11bcbb34ad58f2e3daa111fb984b` (average/peak power script correction), `ea72165c8dfa4c5972dc00422a36cda9bad45cdc` (average/peak power report correction), and `28dd78ea468a75d40b03aec267415b17f1db39a3` (G4 average/peak power correction). The calculations were independently evaluated in the analysis runtime; the committed cascade script was inspected but not executed from a project checkout. No SPICE, physical measurement, full tube/circuit tolerance analysis, design approval or G1/G4 gate closure is claimed.

## ECC99 RCA output-stage deterministic corner screen — 2026-12-01

- [x] Screened 16 divider-tracking corners and 32 fixed-reference ±1 V corners using B+ ±5%, common cathode resistor ±5%, 22 Ω ballast ±1% and 10 kΩ load ±1%.
- [x] Added a tightened candidate screen with common cathode resistor ±1% and independent grid reference ±0.5 V (32 corners). This is a proposal, not an approved tolerance requirement.
- [x] Worst fixed-reference ±1 V output-stage THD: 0.006914% at 1 V and 0.034710% at 5 V. Adding nominal D-026 THD magnitudes without cancellation gives 0.009408% / 0.047341%; the 1 V total-system margin is only 5.9% of the limit before tube spread or D-026 corners.
- [x] Worst divider-tracking average plate dissipation: 3.0985 W/section; worst common cathode resistor average/peak power 4.1435/4.7106 W. Retain 10 W resistor rating class.
- [x] Across the baseline sets, ECC99 output impedance is 57.43–61.13 Ω, quiescent current 16.16–19.71 mA/section, and Vgk remains negative at 5 V output (overall envelope −5.071 to −2.777 V).
- [x] Tightened candidate reduces worst average plate dissipation to 2.9337 W/section and conservative 1 V THD sum to 0.009207%, but does not establish production compliance.
- [x] Added `analysis/rca/ecc99_output_stage_corner_screen.py`, `docs/G4_ECC99_OUTPUT_STAGE_CORNER_SCREEN_REV0_1.md`, updated G4 candidate report and indexed both files.

Commits: `60f7ddfcd371f9b0f2bc023b8c85a794cc896bdf` (initial corner script), `ddaeea649df7b2afc4c6f3d4219e043cb765b78e` (1024-point limiting-corner verification), `0c8b07fd952efb83bfd790ad97df76ccc71c05bd` (tightened tolerance scenario), `62715e5f6725c9fd1e60a7aec6cde729b83d53a1` (divider-mode report correction), `582cd3378a38772c2c3041e450e3bd4e26fa46e7` (corner report), `b00ce98f1ce3de288f92a33ea8a4490cd35e97e0` (G4 candidate update), and `6656add16d2973d9bb48258db481688e463a5330` (README index). Calculations were independently evaluated in the analysis runtime; committed script inspected but not executed from a project checkout. No tube/section spread, ageing, D-026 tolerance corners, bias-reference impedance/noise, SPICE or physical measurements are included. No requirements or approved decisions are changed; G4 remains open.

## G4 ECC99 single-fault finding and isolated-branch proposal — 2026-12-01

- [x] Analyzed the current common-cathode parallel stage with one ECC99 section/cathode path open: the remaining section rises to approximately 35.03 mA and 5.295 W plate dissipation, exceeding the conservative 3.5 W/section working limit.
- [x] Screened a plate-to-cathode short in the current topology: first-order path estimate 88.59 mA and 21.97 W in the common 2.8 kΩ cathode resistor, before PSU source impedance and the healthy section's contribution. High-voltage DC fault protection is required.
- [x] Increasing the 22 Ω ballast sufficiently to protect the remaining section would require approximately 1.48 kΩ and raise normal output impedance to approximately 620 Ω, violating PERF-007.
- [x] Developed an isolated-cathode alternative: independent 5.6 kΩ cathode resistors, separate 22 Ω / 470 µF AC-coupled output branches, and 2 MΩ grid returns per section (1 MΩ equivalent). Normal modeled THD is 0.006187% / 0.031062% at 1 V / 5 V; output impedance is approximately 60.2 Ω at 20 Hz with both branches and 120.4 Ω with one branch unavailable.
- [x] In the isolated-branch alternative, one-section-open fault leaves the remaining section near 17.915 mA and 2.68 W average plate dissipation. A plate-to-cathode short still requires per-section B+ protection (approximately 44.64 mA and 11.16 W in its 5.6 kΩ cathode resistor).
- [x] Recorded remaining hazards: output-coupling-capacitor short can put approximately 100 V DC on the RCA bus; bias-reference overvoltage and grid-return-open faults require explicit protection/redundancy; fuse coordination must include PSU reservoir energy and DC interrupt ratings.
- [x] Added `analysis/rca/ecc99_independent_cathode_branch_proposal.py`, `docs/G4_ECC99_SINGLE_FAULT_AND_ISOLATED_BRANCH_PROPOSAL_REV0_1.md`, updated G4 candidate report and indexed both files.

Commits: `61ad04958eb2ada8013291431d967164c0005729` (initial isolated-branch script), `6e274057346082692035d33f5335d076e2f453d3` (calculate existing open-section fault), `e261d923c56f84cca9f89eefd6b5f441adad6309` (correct parallel branch load sharing), `eef35d1c91f36e39f48ff2d23bc2c7cedb518ef2` (single-fault report), `e6dd7384f79121ca9e9f014a13acfae7aece722f` (correct normal branch-load values), `96ab20d737c186acb7f55efeb0f6defa00f3cb44` (G4 candidate update), and `a26236b8d9e7a10792c4e1267cbc8a4e4e4a5176` (README index). Calculations were independently evaluated in the analysis runtime; committed script inspected but not executed from a project checkout. No requirements or approved decisions are changed. Current common-cathode G4 topology is not accepted as single-fault robust; isolated-branch topology remains a proposal. G4 remains open.

## G4 ECC99 independent-cathode bias-reference tolerance and fault screen — 2026-12-01

- [x] Re-solved the independent 5.6 kΩ cathode-branch DC operating point using the project's third-party ECC99 Koren model over eight deterministic corners: B+ ±5%, VREF ±0.5 V and cathode resistor ±1%.
- [x] Calculated section current 17.566–18.271 mA, average plate dissipation 2.427–2.945 W and midband branch output impedance 117.87–120.72 Ω across the stated corners.
- [x] Compared an ideal B+-tracking divider: it shifts VREF by ±4.82 V and gives 16.847–19.004 mA; it does not meet the previously screened ±0.5 V reference target.
- [x] Screened reference faults: VREF=0 V drives the stage toward cutoff; VREF approaching B+ produces +9.18 V grid-to-cathode in the model and approximately 10.36 W in each 5.6 kΩ cathode resistor. The Koren model omits grid current, so this is not a real fault-current upper bound.
- [x] Identified and corrected an inconsistency in the isolated-branch proposal: the documented one 2 MΩ return per grid was incorrectly described as redundant. Added an erratum; it is not redundant against an open resistor.
- [x] Proposed for further analysis (not selected): two independent 3.9 MΩ returns per grid, plus a 1 MΩ pull-down at the distributed reference node. Calculated 975 kΩ per channel, 487.5 kΩ across stereo, 294.2 µA total reference load and 0.294 V droop at 1 kΩ source resistance.
- [x] Identified a model-derived protection investigation target: worst-case reference clamp no higher than 105 V, with current limiting. No clamp, regulator, resistor or fuse part is selected.
- [x] Added `docs/G4_ECC99_BIAS_REFERENCE_TOLERANCE_AND_FAULT_SCREEN_REV0_1.md` and `analysis/rca/ecc99_bias_reference_fault_screen.py`; indexed both in README.md.

Commits: `c8b3ce45464da88744a8924b03640f81d289ecc7` (initial calculation script), `a87e142c08f866bf536b67cad81a2a825c4265e2` (script newline correction), `024822939a4d21ef2ba46086f329d794e59ac6b7` (report), `0f13c7f676fed174b426a06d3412f937b3afdfcb` (grid-return erratum), and `f307f235e47679f7ed38d63415063c0b39ea30ad` (README index). The equations and reported numerical results were independently evaluated in the analysis runtime; the committed script and reports were re-opened from GitHub and inspected, but the committed script was not executed from a project checkout. The result excludes grid current, tube/section spread, ageing, temperature, reference ripple/noise, PSU source impedance, transient behavior and failure physics. No SPICE simulation, physical measurement, safety review, requirements change or G4 gate closure is claimed. G4 remains OPEN.

## Correction — integrated G3 + D-026 + ECC99 RCA MNA gain/response summary — 2026-12-01

- [x] Audited the Rev 0.2 integrated RCA MNA report against its committed 32-unknown script and found Sections 4/7 had retained gain/response figures from the earlier D-026-only 100 kΩ output-load case, despite the integrated script replacing that placeholder with the proposed 1 MΩ ECC99 grid return.
- [x] Independently reconstructed and evaluated the committed integrated matrix. Corrected RCA gain: +15.8260 dB nominal / +15.7902 dB stress; conditional system gain: +9.4492 / +9.4134 dB.
- [x] Corrected flat response 10 Hz–50 kHz: 0.3940 dB p-p nominal / 0.2074 dB p-p stress. The nominal model margin to the −0.5 dB boundary is only approximately 0.106 dB.
- [x] Reproduced the reported return-ratio margins and output-impedance magnitudes to rounding; no discrepancy was found in those values.
- [x] Added an erratum to `docs/G3_D026_ECC99_INTEGRATED_RCA_MNA_REV0_2.md`. The previous gain/response values are superseded; no requirements or approved decisions changed.

Correction commit: `8459ee1e391b16bb46fe7e31ffa8cd24d1fb39a1`. The 32-unknown matrix, five tone settings, 301-point flat-response sweeps, return-ratio crossings, determinant identity and output-impedance spot checks were independently evaluated in the analysis runtime. The committed script was inspected but not executed from a project checkout. No SPICE simulation, physical measurement or requirement verification is claimed. G1/G3/G4 remain OPEN.

## G4 independent-cathode ECC99 integrated with G3 + D-026 — 2026-12-01

- [x] Built an integrated 31-unknown small-signal MNA for the G3 passive tone network, D-026 feedback line stage and independent-cathode ECC99 output alternative.
- [x] Replaced the common cathode resistor with separate 5.6 kΩ cathode resistors and separate 22 Ω / 470 µF output branches; used JJ datasheet ECC99 capacitances.
- [x] Modeled the corrected proposed grid-return arrangement as 2 x 3.9 MΩ per grid (1.95 MΩ effective); bias reference is ideal AC ground for this screen.
- [x] Flat response 10 Hz–50 kHz: 0.3940 dB p-p nominal / 0.2074 dB p-p stress; conditional system gain +9.4778 / +9.4420 dB.
- [x] D-026 feedback stability across tone corners: worst stress phase margin 72.99°, gain margin 22.11 dB; determinant identity residual below 2.3e−11 in flat nominal/stress checks.
- [x] RCA output impedance with both branches: 60.27 Ω at 20 Hz, 59.68 Ω at 1 kHz and 59.65 Ω at 50 kHz.
- [x] Added `docs/G3_D026_ECC99_INDEPENDENT_BRANCH_INTEGRATED_MNA_REV0_1.md` and `analysis/line_stage/g3_tone_d026_ecc99_independent_branch_mna.py`; indexed both in README.md.

Commits: `7f4a77c5c03a24bd392b70f2d87360bb0583539d` (initial script), `6610c3b51d6c928d8939dcae8dcaa8ba624b3439` (remove invalid one-branch impedance shortcut), `e18c07b9e491f0e5a7ec89712c39a0824b9227a7` (correct output-impedance call signature), `104bb39623e1113498c9ca4f7ef602dbd4bb9900` (report), and `fb428ff6124198f4d577cc73c37385a17b5500f3` (README index). The integrated MNA equations and reported results were evaluated in the analysis runtime; the committed script and report were re-opened from GitHub and inspected, but the committed script was not executed from a project checkout. The result assumes an ideal AC-grounded bias reference and 150 Ω E88CC source resistance. It excludes bias-source impedance/noise/ripple, nonlinear THD/headroom, tube spread, startup, faults, SPICE and physical measurements. No requirements or approved decisions are changed; G3/G4 remain OPEN.

## G4 ECC99 independent-branch output coupling capacitor fault stress — 2026-12-01

- [x] Re-evaluated the plate-to-cathode-short fault against the proposed 470 µF independent output branches.
- [x] Nominal fault: 44.64 mA through 5.6 kΩ and 11.16 W cathode-resistor dissipation; the intact 470 µF capacitor can charge toward 250 V and store 14.69 J.
- [x] Provisional B+ +5% / Rk −1% stress: 47.35 mA, 12.43 W and 262.5 V across the intact 470 µF capacitor; stored energy 16.19 J.
- [x] Identified the earlier 250 V capacitor-rating class proposal as inadequate and withdrew it. Actual maximum B+ is unknown until the PSU high-line/no-load/startup envelope is calculated.
- [x] Added `docs/G4_ECC99_OUTPUT_CAPACITOR_FAULT_STRESS_REV0_1.md` and `analysis/rca/ecc99_output_capacitor_fault_stress.py`; added an erratum to the isolated-branch proposal and indexed both files in README.md.

Commits: `55f3f813479ac5045398baf40922641cd8b1db9f` (calculation script), `18074fd43e23dc66c199bb82e75c34633b23b5ec` (report), `22a2bdc1c8528d55f2a082cc14d555151313739a` (withdraw 250 V proposal), and `5e5ccf12c7f4790888c70a640486862b406a6bef` (README index). The equations and reported numbers were independently evaluated in the analysis runtime; committed files were re-opened from GitHub and inspected, but the committed script was not executed from a project checkout. Actual PSU maximum voltage, capacitor transient rating, thermal time constants, fuse coordination and DC output disconnect behavior remain unresolved. No SPICE simulation, physical measurement, safety review, component selection, requirement change or G4/G5/G6 gate closure is claimed.

## G4 ECC99 output-coupling capacitor short under 10 kΩ load — 2026-12-01

- [x] Re-solved the affected ECC99 section DC operating point with the 470 µF output capacitor shorted, its 22 Ω branch resistor intact and the 10 kΩ RCA load connected.
- [x] Across B+ 237.5–262.5 V, VREF 95.9099–96.9099 V and Rk 5.544–5.656 kΩ, fault current is 27.237–28.129 mA and plate dissipation is 3.787–4.560 W.
- [x] Calculated approximately 98.23–100.21 V DC at the RCA bus, 9.82–10.02 mA into 10 kΩ and up to 1.004 W load dissipation.
- [x] Identified that the capacitor-short fault can exceed the conservative 3.5 W/section continuous working limit, in addition to exposing the connected output to approximately 100 V DC.
- [x] Recorded protection implication: sense the internal output bus before a normally-open, de-energize-to-mute relay; investigate welded-contact fault and DC detector timing. Detector threshold and trip time remain unresolved pending normal DC-offset/warm-up and amplifier-input limits.
- [x] Added `docs/G4_ECC99_OUTPUT_CAPACITOR_SHORT_LOADED_FAULT_REV0_1.md` and `analysis/rca/ecc99_output_capacitor_short_loaded_fault.py`; indexed both in README.md.

Commits: `6d93abb12273d1bba1d21516a05c808d934ea8e7` (calculation script), `b598341eda27e6926e7d49497c7585ef1557f876` (report), and `04b6c55c00b26272b540101a4720403398ea5ecb` (README index). The equations and reported results were independently evaluated in the analysis runtime; committed files were re-opened from GitHub and inspected, but the committed script was not executed from a project checkout. The result is a quasi-static third-party Koren model screen, not thermal transient or hardware validation. No detector/relay component, threshold or trip time is selected. No requirements or approved decisions are changed; G4 and SAFE-004 remain OPEN.

## G3/D-026 + G4 independent-branch ECC99 nonlinear cascade — 2026-12-01

- [x] Extended the D-026 quasi-static phase solver with a nonlinear independent-cathode ECC99 output model, using 975 kΩ total per-channel grid return and two equal 22 Ω / 470 µF output branches into 10 kΩ.
- [x] Calculated 1 V RMS RCA output: required preamp source 0.3341 V RMS; cascaded H2–H10 THD 0.003703%; ECC99 peak plate dissipation 2.704 W/section.
- [x] Calculated 5 V RMS RCA output: required preamp source 1.6705 V RMS; cascaded H2–H10 THD 0.018595%; ECC99 peak plate dissipation 2.785 W/section.
- [x] ECC99 Vgk remains negative over the calculated 5 V RMS waveform (−4.397 to −3.437 V); section current 16.298–19.533 mA.
- [x] Repeated both levels at 2,048 phase samples; output RMS and H2–H10 THD agree with the 1,024-point result to the displayed precision.
- [x] Added `docs/G3_D026_ECC99_INDEPENDENT_BRANCH_NONLINEAR_CASCADE_REV0_1.md` and `analysis/line_stage/g3_d026_ecc99_independent_branch_nonlinear_cascade.py`; indexed both in README.md.

Commits: `a8a215068db99051ace97204ac29e97da8a53017` (initial script), `855e7ad9aefac65e6f13f15a3992daf4c2a81ecc` (script line-break correction), `6dfb4fac69dfb0ac840274e0de0c03e75538b92f` (report), and `a25b479b42d8fe7cb30e1e6fd078dc1077d65e40` (README index). The D-026 and ECC99 equations were independently evaluated in the analysis runtime, including 1,024/2,048-point repeats; committed script and report were re-opened from GitHub and inspected, but the committed script was not executed from a project checkout. The result excludes tube spread, grid current, ageing, parasitics, noise, bias-reference impedance/ripple, startup, fault behavior, SPICE and physical measurements. No requirements or approved decisions are changed; G3/G4 remain OPEN.

## G3/D-026/G4 independent-branch RCA noise budget — 2026-12-01

- [x] Recomputed the integrated 200 Hz–20 kHz A-weighted noise budget for the independent-cathode ECC99 output topology, including T-pad, E88CC tube/cathode resistor, tone network, D-026 ECC83 tube/resistors and ECC99 tube/resistors.
- [x] Device partial: 22.8469 µV nominal / 25.2326 µV stress A-weighted using the ECC83 coefficient proxy for ECC99; 22.8499 / 25.2354 µV using the E88CC coefficient proxy.
- [x] ECC99 output-stage resistor RSS: approximately 0.2994 µV A-weighted; ECC99 tube proxy RSS: 0.4715–0.6028 µV.
- [x] Added a common bias-reference source node to the MNA for noise-transfer analysis. Reference-to-RCA transfer is approximately 0.000500 V/V at 100 Hz (−66.02 dB); A-weighted equivalent white-noise bandwidth 0.003142 Hz over 20 Hz–20 kHz.
- [x] Calculated PERF-006 remaining RSS allocation after the modeled partial: 27.26 µV nominal / 25.06 µV stress. This remains a partial budget, not compliance evidence.
- [x] Added `docs/G3_D026_ECC99_INDEPENDENT_BRANCH_NOISE_MNA_REV0_1.md` and `analysis/line_stage/g3_tone_d026_ecc99_independent_branch_noise_mna.py`; indexed both in README.md.

Commits: `73a897e9d977908e600e8ccbdd4e19c4e71a3fb5` (initial script), `90ae0fc045a4a5e6085ee93d564691837f1e4d04` (script line-break correction), `93af7708714ec20d6ad1ee2cc2b3621cabf4daad` (report), and `e8ac481d54e0719a9daf2a16b2915ab52eb9a3c4` (README index). The MNA/noise equations and reported numbers were independently evaluated in the analysis runtime; committed script and report were re-opened from GitHub and inspected, but the committed script was not executed from a project checkout. ECC99 noise coefficients remain unvalidated proxies; the reference source is idealized; noise below 200 Hz for tube models, source ripple, heater/PSU/layout noise, XLR and physical measurement are excluded. No SPICE noise simulation, complete PERF-006 verification, requirements change or G3/G4 gate closure is claimed.

## G6 candidate RCA output DC monitor filter and trip-time screen — 2026-12-01

- [x] Used the loaded ECC99 capacitor-short fault result (98.23–100.22 V DC at the internal RCA bus) to screen a candidate DC monitor.
- [x] Evaluated two buffered 1 Hz low-pass poles: 5 V RMS / 10 Hz output produces approximately 7.00 mV peak at the detector after a 10:1 divider/filter, versus a 100 mV detector threshold (14.3:1 margin).
- [x] A 100.215 V DC step reaches the candidate ±1 V RCA-equivalent threshold in 23.62 ms; adding an assumed 10 ms relay opening gives 33.62 ms.
- [x] Recorded proposed requirements: monitor before output relay, detect both polarities, latch fault, de-energize-to-mute, and use two independent series disconnect elements per channel against one welded contact.
- [x] Added `docs/G6_RCA_OUTPUT_DC_MONITOR_FILTER_CANDIDATE_REV0_1.md` and `analysis/safety/output_dc_monitor_filter_screen.py`; appended follow-up to G6 hazard register and indexed both files in README.md.

Commits: `cc997ca645b9be3bed850de90b244e5384543e9d` (calculation script), `83739a17ae928d4ca2db7c545413ef90b335e614` (report), `940052702dc20493bd4f133c8185505aa9ff22fc` (README index), and `05868457933ab791fbd764fe79d0b4a89e5453c3` (G6 hazard-register follow-up). Equations were independently evaluated in the analysis runtime; committed files were re-opened from GitHub and inspected, but the committed script was not executed from a project checkout. The 10 ms relay time is an assumption, and the 33.62 ms total is not proven safe for tube/resistor thermal limits. Normal DC offset, warm-up drift, downstream amplifier DC tolerance, comparator tolerances and relay operation remain unresolved. No component selection, safety review or SAFE-004 closure is claimed.

## G4 ECC99 cathode-resistor short fault — 2026-12-01

- [x] Added short-circuit failure of each independent 5.6 kΩ cathode resistor to the single-fault analysis.
- [x] Confirmed that the fault drives Vgk positive while the grid remains at the +96.41 V reference; the output coupling capacitor can remain intact, so the RCA DC detector may not detect the fault.
- [x] Demonstrated Koren-model domain failure at positive Vgk: 1 kΩ partial short gives +1.35 V Vgk and 95.06 mA; 100 Ω gives +24.02 V and 723.9 mA. These are invalid for fault-current sizing because grid current is omitted.
- [x] Identified per-section B+ overcurrent interruption or independently justified current limiting as required design work. Fuse selection is blocked pending maximum B+, PSU source impedance/reservoir energy, tube grid-current data, thermal transient limits and time-current/interrupt-rating evidence.
- [x] Added `docs/G4_ECC99_CATHODE_RESISTOR_SHORT_FAULT_SCREEN_REV0_1.md` and `analysis/rca/ecc99_cathode_resistor_short_fault_screen.py`; appended the single-fault case to the G4 isolated-branch proposal and indexed both files in README.md.

Commits: `78b6716b4f404ae6763afb3975bfdd6f9363c29e` (calculation script), `f4bd5e4fd4022a91171d7bff67c01f70e6a07354` (report), `7a3b99428691b427e3b58346c0c90eac81437050` (G4 single-fault register update), and `f13bffea069fb3bd3574c00c7291ba1ffb139360` (README index). The equations were independently evaluated in the analysis runtime; committed files were re-opened from GitHub and inspected, but the committed script was not executed from a project checkout. Positive-grid Koren outputs are explicitly invalid for protection sizing. No fuse/limiter selection, SPICE simulation, physical measurement or safety review is claimed; G4 remains OPEN.

## G2 LL1941 ratio engineering recommendation — 2026-12-01

- [x] Reconciled the manufacturer's LL1941 1:16 open-secondary frequency-response test with the project's loaded Lm requirements for both 1:16 and 1:32.
- [x] Inferred approximately 0.363 H primary Lm lower bound for the specified 1:16 test (10 Ω source plus 1.6 Ω primary DCR, −1 dB at 10 Hz); ideal parallel-primary scaling gives 0.09075 H for 1:32 as a sensitivity only.
- [x] Compared loaded 20 Hz requirements: 1:16 DL-103 requires 0.312–0.600 H and Quintet Red 0.110–0.132 H; 1:32 DL-103 0.313–0.585 H and Quintet Red 0.098–0.114 H.
- [x] Recommended 1:16 as the more traceable preferred candidate for both cartridges pending actual loaded measurements; 1:32 remains optional only if measured Lm and response meet the requirement with margin.
- [x] Added `docs/G2_LL1941_RATIO_SELECTION_ENGINEERING_RECOMMENDATION_REV0_1.md` and indexed it in README.md.

Commit: `2e93ab5342532fc146984b8802f050ad7e068184` (recommendation), `bd5bf0d17d6ce0b1b0ac6dc3ae8f43345eb54a96` (README index). Manufacturer source is the Lundahl LL1941 datasheet, R101123, linked in the report. The 1:16 Lm value is inferred from its published test condition; 1:32 scaling is ideal sensitivity only. No transformer was measured, no circuit ratio/load was approved, no requirements changed, and G2 remains OPEN.


## G2 LL1941 DL-103 loading recommendation correction — 2026-12-01

- [x] Audited the LL1941 1:16 ratio recommendation against the DL-103 manufacturer's ≥100 Ω minimum recommended cartridge load.
- [x] Found that the earlier text treated 40 Ω as the only setting supported by the inferred 0.363 H Lm scenario, despite 40 Ω being below the cartridge minimum. This was an engineering inconsistency; the 40 Ω setting is not an acceptable DL-103 candidate.
- [x] Independently recalculated 1:16 loaded response: at 100 Ω cartridge load, required Lm is 0.4576 H and the 0.363 H scenario gives −1.4966 dB at 20 Hz; at 500 Ω, required Lm is 0.6003 H and loss is −2.3252 dB.
- [x] Corrected the disposition: no tested DL-103 setting is presently substantiated against both the ≥100 Ω load recommendation and ≤1 dB / 20 Hz model criterion. The physical LL1941 is not declared failed; loaded Lm/complex response measurement is required.
- [x] Confirmed Quintet Red 1:16 first-order results remain 0.1099–0.1322 H required and −0.1018 to −0.1467 dB at the 0.363 H scenario.
- [x] Appended a dated erratum to `docs/G2_LL1941_RATIO_SELECTION_ENGINEERING_RECOMMENDATION_REV0_1.md`; no requirement, approved decision, component selection or G2 gate status changed.

Correction commit: `eea2a99e306d54b0fe887cca6aa00c259088f817`. Calculations were independently evaluated in the analysis runtime using the stated reflected-load and shunt-Lm equations. The report and this status entry were re-fetched from GitHub after commit; the erratum text, status entry and resulting blob SHAs were inspected. No transformer measurement, SPICE simulation or physical test was performed. G2 remains OPEN.


## G2 LL1941 low-voltage bench characterization protocol proposal — 2026-12-01

- [x] Converted the unresolved LL1941 loaded-response/Lm evidence gap into a reproducible proposed bench-characterization protocol.
- [x] Defined both manufacturer winding configurations (1:16 series-primary and 1:32 parallel-primary), measured DCR/turns-ratio/polarity, open-secondary Lm, leakage/capacitance checks, and loaded complex response sweeps.
- [x] Included 7 Ω and 40 Ω cartridge source-resistance proxies and calculated E96 secondary load networks for 40/100/500 Ω cartridge-referred loads. Explicitly marked 40 Ω as an invalid DL-103 operating setting but retained it as a characterization point.
- [x] Added first-order 20 Hz / 1 dB Lm comparison thresholds and emphasized that measured complex response, not Lm alone, controls characterization.
- [x] Added `docs/G2_LL1941_BENCH_CHARACTERIZATION_PROTOCOL_PROPOSAL_REV0_1.md` and indexed it in README.md.

Protocol commit: `24898d7c9e06e1f23aeb9f4aa16be1225d832333`; README index commit: `1fbe3b42c4e8d11e4c81cc8bdbdf3cce3f9bc30e`. This is a proposed low-voltage test plan only. No transformer, fixture or measurement instrument was available or tested; no bench measurement, SPICE simulation, PHONO requirement approval, ratio/load selection or G2 gate closure is claimed. The protocol, README index and status entry were re-fetched from GitHub after commit; their presence and blob SHAs were inspected.


## G2 buffered N1 RIAA independent calculation audit — 2026-12-01

- [x] Independently reproduced the buffered N1 nominal transfer with both series/parallel impedance reduction and a separately formulated five-node complex nodal-admittance matrix.
- [x] Confirmed 1 kHz insertion loss of −20.15154 dB and maximum normalized error of 0.037183 dB over 10 Hz–50 kHz, at 10 Hz. Checked 20/22 Hz and 20/22 kHz values.
- [x] Independently reimplemented the 5,000-trial Monte Carlo (seed 20261129, stated independent-uniform distributions) and reproduced P50/P90/P95/P99/P99.9/max for all three R/C tolerance scenarios to displayed precision.
- [x] Reconfirmed the reference-plane correction: the standalone −20.152 dB 90 Ω-source transfer is not multiplied after the integrated follower gain already calculated into the loaded cathode node; integrated cascade uses −20.080 dB loaded-node-to-grid transfer.
- [x] Added `docs/G2_BUFFERED_N1_RIAA_INDEPENDENT_AUDIT_REV0_1.md` and indexed it in README.md.

Audit commit: `2b088ff4ee7794af1743922d013fc7f4706fba7d`; README index commit: `2f9a86549d1e945831f35fe49fe7d620f841d914`. This was an independent analytical/numerical cross-check of the existing passive network model, not an LTspice run, tube simulation or physical measurement. The Monte Carlo uses the same model assumptions and seed; it is not a worst-case guarantee. Actual E88CC source impedance, ECC83S grid capacitance, tube-parameter correlations and layout parasitics remain unbounded. PH-001 has no numerical maximum RIAA error in the current baseline, so no compliance pass is claimed. The audit report, README index and status entry were re-fetched from GitHub after commit; their content and blob SHAs were inspected.


## G2 E88CC Q2 follower output-resistance correction — 2026-12-01

- [x] Audited the Q2 E88CC follower source-resistance calculation and found the displayed `Rout=1/gm` omitted finite plate resistance and cathode resistance.
- [x] Recalculated the candidate point from the committed Koren equations: gm = 11.14289 mS, rp = 3.13119 kΩ, Rk = 6.8 kΩ; unloaded Rout with plate at AC ground = 86.1377 Ω, versus the earlier 89.743 Ω approximation.
- [x] Corrected `analysis/phono/mm_stage_operating_point.py`, the Q2 operating-point report, the interstage-buffer comparison and the independent RIAA audit.
- [x] Confirmed integrated follower gain already used gm, rp, Rk and explicit load; no integrated 1 kHz gain or loaded-node RIAA transfer changes. The standalone N1 Monte Carlo's rounded 90 Ω source assumption remains inside its ±25% range; its reported nominal/Monte Carlo values are unchanged.

Correction commits: `5c4fa533d747a63fea0427c22175fc9b07bb8d02` (script), `6859b20c0e177714f8452d5ba8460806d8df5e33` (operating-point report), `0db552093b7047c5b75fc26b115582ff08ea1bb1` (buffer comparison), and `bbd9ba735682c0fc00bd9452bd4d503d27c17c2f` (RIAA audit addendum). Exact Q2 gm/rp and Rout were independently recalculated from the Koren equation. No SPICE run, tube measurement or physical test was performed. Actual B+ AC impedance and layout parasitics remain unmodeled. The script, three affected engineering reports and status entry were re-fetched from GitHub after commit; the corrected expression, numerical result, and blob SHAs were inspected.

 
## G2 buffered N1 source-model correction propagated — 2026-12-01

- [x] Replaced the rounded 90 Ω standalone RIAA source model with the corrected Koren-derived Q2 unloaded output resistance of 86.1377187 Ω, calculated using gm + 1/rp + 1/Rk with the plate treated as AC ground.
- [x] Updated the reproducible Monte Carlo script and LTspice-compatible passive-network netlist.
- [x] Recomputed the nominal standalone response: −20.14849 dB at 1 kHz; maximum normalized error 0.034280 dB at 10 Hz.
- [x] Re-ran the three 5,000-trial Monte Carlo scenarios with seed 20261129 and the same stated distributions; results are recorded in the revised interstage comparison and RIAA audit.
- [x] Independently cross-checked the corrected-source response using a five-node complex MNA formulation.

Commits: `651018f06e3d4ce1d1534347b7f93094dca78ee3` (Monte Carlo script), `74cb2871b2499d05033741c16e0f8f501227f71f` (netlist), `8519172bd032ad912c58394c3e78355a46e6d7e0` (interstage comparison), and `cfb2de0793c8cd797edf810580251232387aad21` (independent audit addendum and equation-format correction). The 90 Ω results remain in the audit history but are superseded for the current candidate model. This remains a linear small-signal analytical model; no LTspice run, tube measurement or physical test is claimed. Actual B+ AC impedance and layout parasitics remain unmodeled. The updated script, netlist, interstage comparison, independent audit and status entry were re-fetched from GitHub after commit; the corrected source value, response figures, Monte Carlo results, equation formatting and blob SHAs were inspected.

 
## G2 ECC83S post-RIAA input-capacitance budget — 2026-12-01

- [x] Audited the 170 pF lumped capacitance used at the post-RIAA ECC83S grid against the official JJ ECC83S datasheet.
- [x] Calculated first-order Miller capacitance at Q3 gain 67.1094 V/V: JJ typical Cgk/Cga (1.6/1.7 pF) gives 117.786 pF; third-party Koren model Cgk/Cga (2.3/2.4 pF) gives 165.763 pF.
- [x] Identified that the 170 pF network value is close to the Koren estimate; relative to JJ typical data it includes an unverified 52.214 pF socket/layout allowance. Neither manufacturer typical nor model values are guaranteed maxima.
- [x] Recomputed the buffered N1 nominal response at 117.786–204 pF; the maximum normalized error changes from 0.03217 dB at 117.786 pF to 0.03565 dB at 204 pF, with 0.03428 dB at the retained 170 pF nominal.
- [x] Expanded the 5,000-trial Monte Carlo grid-capacitance envelope to 117.786–204 pF and updated the calculation script, interstage comparison and independent RIAA audit.
- [x] Added `docs/G2_ECC83S_POST_RIAA_INPUT_CAPACITANCE_BUDGET_REV0_1.md` and indexed it in README.md.

Commits: `ef6a7592803cff09b4856461f42f126c1b74a710` (Monte Carlo script), `8f3b5e62e30d87347ae5a17b1a1fdf8c4f04befb` (capacitance budget), `6eea6a8d9eda5e1f264d580014bcd1404a5cd8b1` (interstage comparison), `ef8fdae5279ec583fe7fd2fda3025ed15aaa7096` (RIAA audit), and `a28c1b49d3121291b55ff8bf551703f48cb4b499` (README index). JJ capacitance data are from the official ECC83S datasheet (Cgk 1.6 pF, Cga 1.7 pF, typical). The parasitic allowance remains unmeasured; the uniform capacitance envelope is an engineering assumption, not a production distribution. No SPICE run, physical capacitance measurement, requirement change or G2 gate closure is claimed. The updated calculation script, capacitance budget, interstage comparison, independent audit, README index and status entry were re-fetched from GitHub after commit; the capacitance bounds, Monte Carlo results, source references and blob SHAs were inspected.

 
## G2 ECC83S Miller arithmetic correction — 2026-12-01

- [x] Rechecked the JJ-typical Miller calculation and found the previously entered 117.786 pF was 0.400 pF too high.
- [x] Corrected the calculation: 1.6 pF + 1.7 pF × (1 + 67.1094) = 117.386 pF. Corresponding 170 pF parasitic allowance = 52.614 pF.
- [x] Independently solved the Q3 small-signal input admittance using JJ typical Cgk/Cga/Ca and the existing gm/rp/cathode network; the 1 kHz equivalent input capacitance is approximately 117.403 pF.
- [x] Corrected the Monte Carlo lower capacitance endpoint to 117.386 pF and reran all 5,000-trial scenarios with the same seed and other distributions. Updated percentile values are in the RIAA audit.
- [x] Corrected the capacitance-budget and interstage-comparison reports. The previous 117.786 pF / 52.214 pF values and Monte Carlo table are superseded.

Correction commits: `96e94d6f4979cb72e836d466a9ae946c0e290773` (script), `3ecf3b0424f98f27c94a13549fda58ce9d54edc0` and `4e690169221fa4efe981c124e232596076f11ccb` (capacitance budget), `8ea03ce503226e48d6b21c8d13608dbd6ccf26b1` (interstage comparison), and `7f6cbadbf2c149ddaa74b941794cf42de3a0ead1` (RIAA audit). The arithmetic error changed only the lower capacitance bound by 0.4 pF and shifted the updated Monte Carlo percentiles slightly; the 170 pF nominal response, integrated MM gain and design disposition are unchanged. No SPICE or physical measurement was performed. The revised Monte Carlo script, capacitance budget, interstage comparison, RIAA audit and status entry were re-fetched from GitHub after commit; the corrected 117.386 pF bound, 52.614 pF remainder, updated percentile table, erratum wording and blob SHAs were inspected.


## G2 LL1941 complete MM-interface load reconciliation — 2026-12-01

- [x] Audited the integrated SUT model against the actual MM input network and found the cartridge-load reporting omitted the 1 MΩ grid-return branch, 2.2 µF coupling capacitor, 50 pF fixed shunt and 31.24 pF E88CC input capacitance.
- [x] Corrected the fixed-47 kΩ baseline reflected impedances at 1 kHz: 1:16 = 177.681 − j4.016 Ω (magnitude 177.726 Ω); 1:32 = 44.420 − j1.004 Ω (magnitude 44.432 Ω). Previous 186.0/46.5 Ω values were resistive-only.
- [x] Re-synthesized complete-interface E96 candidates: 1:16 40 Ω = 12.1 kΩ ∥ 47 kΩ; 100 Ω = 59 kΩ ∥ 47 kΩ; 500 Ω = 147 kΩ with 47 kΩ removed. 1:32: 40 Ω = 402 kΩ ∥ 47 kΩ; 100 Ω = 116 kΩ with 47 kΩ removed; 500 Ω = 1.24 MΩ with 47 kΩ removed.
- [x] Confirmed nominal 1 kHz complex loads. The 1:32 / 500 Ω case has significant capacitive reactance (−j141.5 Ω) and is not a purely resistive 500 Ω load.
- [x] Updated `analysis/phono/sut_integrated_partial_noise.py` to report complex reflected load and use corrected E96 arrangements. The fixed 47 kΩ signal/noise values are unchanged; selectable-load noise calculations have not yet been rerun from the committed script.
- [x] Added deterministic ±1%/±5% external-load-resistor corner analysis in `analysis/phono/ll1941_complete_interface_load_tolerance.py` and `docs/G2_LL1941_COMPLETE_INTERFACE_LOAD_TOLERANCE_REV0_1.md`. The 59 kΩ/47 kΩ and 116 kΩ 100 Ω settings remain above the DL-103 100 Ω minimum at the external-resistor-only ±1% corners; winding DCR/contact/layout tolerances remain open.
- [x] Updated the LL1941 bench-characterization protocol and marked the older resistive-only selectable-load, overload and tolerance tables as superseded for the complete MM interface.
- [x] Added `docs/G2_LL1941_COMPLETE_MM_INTERFACE_LOAD_RECONCILIATION_REV0_1.md` and `docs/G2_LL1941_COMPLETE_INTERFACE_LOAD_TOLERANCE_REV0_1.md`; indexed both in README.md.

Commits: `01508de45ab58ae0b77b89826f4ce1fbac71ec77` (integrated SUT script), `620bb5dbb195d5e946901a6079af3df6b78cf29d` (integrated noise report), `4d4f917bcd4db80ce5a70733647331f08e30a842` and `505a2e9133ad31af43a7ca7ba42006058e325142` (load reconciliation), `889a4324f30fc2aaf73efab17f9fec0ff077a4ca` (tolerance script), `fb7b4ba9511bc137c931164bac21a04260e9aca4` (tolerance report), `0b9e9a08b8639885e31bded3ef41b35174956b18` (bench protocol), `24160e9523b901398ced128e5d77e78f7f5d20c7` (old screen supersession notes), `bc2a3330940eaf7db82deacdf57ba5b955406ed4` (old tolerance supersession), `a3016670c01b254fb0d6dafaecec9430bbaaea0c` (Lm requirement clarification), `0346234b33edab28b266ac095aa0da4b3815d98b` and `1b4c7fcd819ffa49944f737d74df2e977511e5d1` (DL-103 100 Ω resistor margin), `30d3e293b8b1fb73519fd76605e97f1092a35b01` (load values in noise report), `ce2c3829d0d798509f95fa7ccd032b8ec54e0b5f` (bench protocol 100 Ω values), `a3c44edfa59d5b782aac47d5a2df15e9e0e3d1f1` (load reconciliation values), `9fb52a18e9cc2659bce14c37e853e13f987c4b53` (tolerance script), `0537aec695fe1a27bac97adb1620b8b440fc22a7` (tolerance report), `cbe3ece2f87ff3c0cf192a77cedd3cf3822cfc4c` (final load reconciliation), and `2ed4197e12e234ebe7c1b590997548b702e0ecbd` (README index). Nominal complex impedances were independently evaluated using direct complex impedance reduction and a two-node nodal solution; resistor corners were calculated in the analysis runtime. The committed Python scripts were not executed from a project checkout. Selectable-load noise, overload and frequency-dependent Lm calculations must be rerun before those settings can be compared or approved. No physical transformer test, SPICE simulation, component selection or G2 gate closure is claimed. The updated SUT script, tolerance script, reconciliation/tolerance reports, integrated-noise report, bench protocol, supersession notes, README index and status entry were re-fetched from GitHub after commit; the 59 kΩ/116 kΩ settings, complex reflected loads, tolerance corners and blob SHAs were inspected.


## G2 LL1941 frequency-dependent cartridge-load sweep — 2026-12-01

- [x] Swept the corrected six E96 load arrangements at 20 Hz, 1 kHz and 20 kHz using the complete MM input network (1 MΩ grid return behind 2.2 µF, 50 pF fixed shunt, 31.24 pF E88CC input).
- [x] Identified that the 1 kHz nominal load labels are not broadband resistive loads. At 20 kHz, the 1:32 / 500 Ω setting becomes 17.018 − j92.754 Ω with the 81.24 pF baseline model; the 1:16 / 500 Ω setting becomes 187.028 − j241.536 Ω.
- [x] Compared 81.24 pF baseline with 150 pF and 300 pF total secondary-capacitance stress cases. The high-load 1:32 settings are highly sensitive to capacitance; 150–300 pF is explicitly treated as an assumed stress envelope, not measured system capacitance.
- [x] Added `docs/G2_LL1941_FREQUENCY_DEPENDENT_LOAD_SWEEP_REV0_1.md`, clarified the capacitance-envelope scope in the older LL1941 report and indexed the new report in README.md.

Commits: `d08b4512282bcc54167a81287fe1c7345b0834a1` (frequency sweep report), `41201e072a46a5ce6f7064387d76d5337f9eac1c` (report notation correction), `35d34cf0dff3507d59ff07a3428665b3f4f63b39` (capacitance-envelope clarification), and `932aba0b9a1f15dcb470b712409794a34d50a896` (README index). The impedance sweep was independently calculated in the analysis runtime using the complete complex network. It is not a transformer transfer-function model and excludes LL1941 leakage/magnetizing inductance, distributed winding capacitance, core loss and cartridge complex impedance. No SPICE or physical test is claimed. The frequency-sweep report, LL1941 source report, README index and status entry were re-fetched from GitHub after commit; the 81.24 pF baseline, 150–300 pF stress-envelope interpretation, 20 kHz impedance results and blob SHAs were inspected.


## G2 LL1941 complete-interface loaded-Lm recalculation — 2026-12-02

- [x] Corrected the LL1941 loaded-Lm calculation to use the six complete MM-interface E96 networks rather than superseded resistive-only target loads.
- [x] Included 1 MΩ grid return, 2.2 µF coupling capacitor, 50 pF fixed shunt, 31.24 pF E88CC input capacitance, transformer winding DCR and both 1:16/1:32 primary connections.
- [x] Recalculated the primary-referred Lm needed for no more than 1.00 dB additional loss at 20 Hz. Corrected DL-103 1:16 requirements are 0.459896 H at the 100 Ω setting and 0.600576 H at 500 Ω; corresponding Quintet Red requirements are 0.123876 H and 0.132218 H. Full 12-case results are in the loaded-Lm report addendum.
- [x] Replaced the stale calculation implementation in `analysis/phono/ll1941_loaded_lm_requirement.py`; the updated script was executed in the analysis runtime. An independently implemented linear-Lm bisection reproduced the 12 roots to better than 1.1×10⁻¹² relative difference.
- [x] Appended the corrected method, results, cross-checks and limitations to `docs/G2_LL1941_LOADED_LM_REQUIREMENT_REV0_1.md`.

This is a first-order analytical requirement calculation, not a measurement or prediction of the physical LL1941's Lm/loaded response. The hypothetical 0.363 H reference remains an inference only. No transformer test, SPICE simulation, component selection, requirement change or G2 gate closure is claimed.


## G2 LL1941 corrected E96 selectable-load Q1/Q2 overload screen — 2026-12-02

- [x] Recalculated the 1 kHz SUT-to-Q1 grid signal for all six corrected complete-MM-interface E96 secondary-load networks, both cartridge proxies and both LL1941 ratios (12 cases).
- [x] Propagated the 5× reference stress signal through the existing phase-resolved Koren Q1/Q2 quasi-static solver, including Q2 cathode tracking.
- [x] Independently repeated the calculation at 4096 and 8192 phase samples; displayed results converge to numerical summation precision.
- [x] Added `analysis/phono/e88cc_mm_selectable_load_headroom.py` and `docs/G2_LL1941_E96_SELECTABLE_LOAD_Q1_Q2_HEADROOM_REV0_1.md`; indexed both in README.md.

The screen shows no Q1/Q2 approximate Vgk=0 crossing at 1 kHz and 5× for the evaluated networks. This is only a first-two-stage analytical screen: Q3/Q4, line-stage overload, full-band RIAA response, grid current, transformer Lm/core behavior and physical response remain unassessed. DL-103 40 Ω rows are sensitivity-only and violate its ≥100 Ω recommended load. No SPICE simulation, physical test, ratio/load approval or G2 gate closure is claimed.


## G2 corrected E96-load full-chain 1 kHz overload screen — 2026-12-02

- [x] Extended the corrected selectable-load SUT input signals through the four-triode E88CC/ECC83S chain and passive N1 RIAA harmonic transfer for ten cartridge/ratio/load combinations that satisfy the cited cartridge minimum-load recommendations.
- [x] Calculated Q3/Q4 Vgk trajectories, Q4 current/dissipation/cathode-resistor power, phono output and H2–H10 THD at the 5×, 1 kHz stress point.
- [x] Repeated all ten cases at 4096 and 8192 phase samples; output/THD and peak-Vgk values converge to floating-point precision.
- [x] Added `analysis/phono/mm_full_chain_selectable_load_1khz.py` and `docs/G2_MM_FULL_CHAIN_SELECTABLE_LOAD_1KHZ_SCREEN_REV0_1.md`; indexed both in README.md.

The screen identifies Q4 as closer to the approximate Vgk=0 marker than Q3 in all ten cases; no positive-grid crossing is predicted at 1 kHz, but grid current is absent from the model. The 1:32 Quintet Red 500 Ω case reaches 9.27 V RMS at the phono output and 0.404% modeled H2–H10 THD under the 5× assumption, making downstream headroom and distortion review mandatory. No full-band overload validation, SPICE run, physical test, ratio/load approval or G2 gate closure is claimed.


## G2 LL1941 corrected E96 selectable-load MC partial noise — 2026-12-02

- [x] Recalculated the SUT source, external secondary-load resistor and 1 MΩ grid-return thermal-noise contributions for all 12 cartridge/ratio/load combinations using the corrected complete-MM-interface E96 networks.
- [x] Used the 100 kΩ output load as the maximum-volume load for the documented 50 kΩ series + 50 kΩ buffer-input T-pad interface; retained 50 kΩ direct termination only as a separate sensitivity case in the existing calculation.
- [x] Independently recomputed the fixed-47-kΩ baseline for DL-103 1:16 and Quintet Red 1:16/1:32; reproduced the existing partial-noise totals and S/N figures to displayed precision.
- [x] Updated `analysis/phono/sut_integrated_partial_noise.py` to print the selectable-load sweep at both 50 kΩ and 100 kΩ output terminations; added `docs/G2_LL1941_E96_SELECTABLE_LOAD_PARTIAL_NOISE_REV0_1.md`.

The new figures remain partial, unweighted 200 Hz–20 kHz analytical estimates. They omit transformer core/magnetic pickup, VREF source noise, hum, heater/B+ coupling, remaining parasitic noise and actual tube noise spread. No SPICE noise simulation, physical measurement, load/ratio approval or G2 gate closure is claimed.


## G2 LL1941 frequency-dependent E96 load sweep reproducibility — 2026-12-02

- [x] Added `analysis/phono/ll1941_frequency_dependent_load_sweep.py` for the six corrected E96 networks at 20 Hz/20 kHz and 150/300 pF total-capacitance stress cases at 20 kHz.
- [x] Independently recalculated the complete complex interface impedances in the analysis runtime; baseline endpoint values agree with the existing frequency-dependent report to displayed precision.
- [x] Linked the corrected E96 selectable-load MC partial-noise, Q1/Q2 overload and four-triode 1 kHz overload reports from the frequency-dependent sweep report.

Actual transformer loaded response, full-band nonlinear overload and physical measurements remain open. The 150/300 pF cases are assumed stress envelopes, not measured system capacitances. No transformer ratio/load approval or G2 gate closure is claimed.


## G2/G3 phono-to-line maximum-volume source-level interface screen — 2026-12-02

- [x] Compared all ten cartridge/ratio/load combinations that satisfy the cited cartridge minimum-load recommendations against the existing 1.746541 V RMS source level used for 5 V RMS RCA output in the D-026 + ECC99 nonlinear cascade.
- [x] Calculated the attenuation required to return each 5× phono stress output to that characterized source level; the highest is 14.50 dB for Quintet Red / 1:32 / 500 Ω.
- [x] Added `analysis/phono/phono_to_line_source_level_interface.py` and `docs/G2_G3_PHONO_TO_LINE_SOURCE_LEVEL_INTERFACE_REV0_1.md`.

This is a level-budget comparison, not a line-stage overload limit. No D-026 nonlinear cascade was run at the higher phono levels; the volume attenuation calculation only returns the source to the previously characterized point. Full cross-stage overload analysis remains open. No ratio/load approval or G2/G3 gate closure is claimed.


## G2/G3 D-026 feasibility warning under corrected MC phono stress levels — 2026-12-02

- [x] Reproduced the D-026 source-to-grid gain reference from the existing 5 V RCA cascade and compared corrected 5× MC phono outputs against it.
- [x] Reimplemented the existing D-026 quasi-static Koren phase solver in the analysis runtime at 512 phases. It converged at 5.286 V RMS external source input and failed at 5.287 V RMS in the stated solver domain; the highest Quintet Red 1:32 / 500 Ω phono stress source is 9.2737 V RMS.
- [x] Added a repository calculation that imports the existing D-026 and phono solvers, plus `docs/G2_G3_D026_PHONO_STRESS_FEASIBILITY_REV0_1.md`.

The solver transition is not a validated hardware overload limit; it depends on bounded cathode-node variables and numerical convergence. Full nonlinear D-026 + ECC99 cascade at actual phono-source levels and exact volume codes remains required. No physical test, SPICE run, performance verification or gate closure is claimed.


## G2/G3/G4 corrected MC phono-to-RCA nonlinear cascade — 2026-12-02

- [x] Propagated seven corrected E96 cartridge/ratio/load cases through the existing D-026 ECC83 and independent-cathode ECC99 RCA quasi-static cascade at 1 kHz and 5× cartridge reference.
- [x] Recorded three Quintet Red 1:32 cases as D-026 solver no-solution results rather than inventing RCA outputs.
- [x] Repeated the highest successfully solved 1:16 Quintet Red / 500 Ω case at 512 and 1024 phase samples; RCA output and THD converge to floating-point precision.
- [x] Added `analysis/phono/phono_to_line_full_cascade_selectable_load.py` and `docs/G2_G3_G4_MC_PHONO_FULL_CASCADE_SCREEN_REV0_1.md`.

The highest solved 1:16 case (Quintet Red / 500 Ω) gives 13.27 V RMS RCA output, 0.05085% modeled H2–H10 THD and 2.907 W ECC99 plate dissipation per section. The highest solved case overall is DL-103 / 1:32 / 500 Ω at 15.08 V RMS, 0.05850% THD and 2.925 W/section. The three 1:32 Quintet Red cases have no D-026 solution in the current model domain. These are 1 kHz quasi-static stress calculations, not a performance pass. The three 1:32 Quintet Red cases remain unresolved because the D-026 solver cannot find a phase solution in its current bounded model domain. No SPICE run, physical measurement, load/ratio approval or gate closure is claimed.


## G2/G3 integrated MC phono + pre-output partial noise estimate — 2026-12-02

- [x] Referred the corrected 100 kΩ-loaded MC phono partial-noise totals to the internal D-026 output using the documented maximum-volume T-pad, E88CC buffer and flat-tone/D-026 MNA gain.
- [x] RSS-combined the propagated phono contribution with the existing nominal/stress G3 pre-output partial-noise results at a common 200 Hz–20 kHz reference plane.
- [x] Added `analysis/phono/g2_g3_integrated_mc_preoutput_partial_noise.py` and `docs/G2_G3_INTEGRATED_MC_PREOUTPUT_PARTIAL_NOISE_REV0_1.md`.

This uses a 1 kHz scalar transfer with the combined MNA response envelope, not a frequency-by-frequency joint PSD propagation. It is not the input-short PERF-006 noise result and excludes RCA/XLR output-stage noise, magnetic pickup, hum, PSU/heater coupling and actual tube noise spread. No PERF-006 verification or G2/G3 gate closure is claimed.


### Integrated MC/pre-output partial-noise script correction — 2026-12-02

- Corrected extraction of the unweighted component from the three SUT input-noise integration result tuples in `analysis/phono/g2_g3_integrated_mc_preoutput_partial_noise.py`.
- Expanded the transfer envelope to span the combined nominal/stress MNA bounds (−0.2376 dB to +0.1107 dB).
- Re-fetched the corrected script and report from GitHub. The integrated noise calculation has not been executed from a repository checkout; the reported table remains an independent analysis-runtime calculation using the stated scalar transfer approximation.


## G2 LL1941 DCR/temperature and broadband load tolerance extension — 2026-12-02

- [x] Extended the complete-interface load-tolerance calculation with an explicitly assumed ±10% winding-DCR envelope at 20 °C, copper α20=0.00393 K⁻¹, and assumed 0–60 °C winding temperature range.
- [x] Calculated the 1 kHz worst-low 100 Ω setting corners: 100.604 Ω (1:16) and 100.821 Ω (1:32) real part with ±1% resistors; ±5% resistors fall below 100 Ω.
- [x] Calculated the 20 kHz worst-low complex loads and |Z| crossovers. Nominal |Z| falls below 100 Ω from 15.47 kHz for 1:16/100 Ω and 3.89 kHz for 1:32/100 Ω; the 1:32/500 Ω case also falls below 100 Ω near 18.82 kHz.
- [x] Added 1 Ω switched-secondary-contact sensitivity (<0.003 Ω cartridge-referred at 1 kHz), cited NIST NBS Circular 31 for annealed-copper α20, and updated the calculation/report.

The ±10% LL1941 DCR tolerance and 0–60 °C winding temperature are assumptions, not manufacturer data or measured winding conditions. The high-frequency complex load is not automatically a violation of the manufacturer's resistive-load recommendation, but it precludes describing these settings as broadband resistive loads. No hardware measurements, load/ratio approval or G2 gate closure are claimed.


## G2 bench protocol threshold reconciliation — 2026-12-02

- Found that Section 6 of `docs/G2_LL1941_BENCH_CHARACTERIZATION_PROTOCOL_PROPOSAL_REV0_1.md` still contained the superseded resistive-only Lm thresholds after the complete-interface recalculation.
- Replaced its threshold table with all 12 corrected E96 cases from `docs/G2_LL1941_LOADED_LM_REQUIREMENT_REV0_1.md`, including both DL-103 40 Ω characterization-only cases.
- Re-fetched the protocol and inspected the corrected table and explanatory text. The stale protocol values are superseded; no underlying calculation result was changed by this documentation correction.
- The bench protocol remains a proposal and still requires the actual low-voltage transformer measurements. No ratio/load approval or G2 gate closure is implied.


## G2 fixed-47-kΩ MC overload report supersession — 2026-12-02

- Found two conclusions in `docs/G2_LL1941_MC_INPUT_OVERLOAD_SCREEN_REV0_1.md` that were scoped to its fixed-47-kΩ baseline but could be misread as applying to the corrected E96 selectable loads: the categorical 1:32 DL-103 below-100 Ω statement and the “1:32 Quintet Red only” recommendation.
- Corrected the report to distinguish its historical fixed-47-kΩ baseline from the corrected E96 100/500 Ω load cases; linked the new Q1/Q2, four-triode full-chain, complex-load and D-026 feasibility reports.
- Re-fetched the corrected report. The old Q2 positive-grid claim remains withdrawn; the newer D-026 solver no-solution result is explicitly classified as a numerical model-domain warning, not a physical failure.


## G2 LL1941 ratio recommendation reconciliation — 2026-12-02

- Found that `docs/G2_LL1941_RATIO_SELECTION_ENGINEERING_RECOMMENDATION_REV0_1.md` still contained the older resistive-only Lm table and the pre-correction DL-103 40 Ω discussion.
- Updated its Section 4 values and Section 5 DL-103 conclusion to the corrected complete-interface E96 results; appended a 2026-12-02 reconciliation table with 1 kHz reflected real loads and corrected Lm requirements.
- Explicitly withdrew the old categorical claim that 1:32 DL-103 is below 100 Ω when using corrected 100/500 Ω E96 settings, while retaining the high-frequency complex-load warning and 1:32 low-frequency measurement requirement.
- Re-fetched the report after commit. The preferred 1:16 candidate recommendation remains unchanged; no ratio or load is approved.


## G2 loaded MC SUT report reconciliation — 2026-12-02

- Found that `docs/G2_LL1941_LOADED_MC_SUT_SCREEN_REV0_2.md` still contained the older resistive-only Lm table in Section 17 and old 102 kΩ/511 kΩ selectable-load wording in Section 8.
- Updated the 1:32 DL-103 selectable-load wording to the corrected 116 kΩ / 1.24 MΩ external networks and appended Section 18 with all 12 corrected complete-interface Lm requirements, the updated 0.363 H / 0.09075 H sensitivity interpretation, broadband complex-load warning and D-026 overload cross-reference.
- The earlier Sections 13–17 remain historical where explicitly superseded; no manufacturer data or physical transformer parameter was changed.
- Re-fetched the report after commit. G2 remains OPEN.


## G2 MC topology comparison selectable-load reconciliation — 2026-12-02

- Found that `docs/G2_MC_TOPOLOGY_COMPARISON.md` still described 102 kΩ/511 kΩ as the selectable 1:32 DL-103 load network and retained pre-complete-interface 1 kHz output/overload figures.
- Updated the 1:32 load wording and appended Section 12 with the corrected 116 kΩ / 1.24 MΩ networks, 1 kHz reflected real loads, 20 kHz complex-load magnitudes, corrected Lm requirements and current 5× cascade disposition.
- Re-fetched the document after commit. Its older Sections 11 and 13–17 are historical fixed/resistive-only calculations where explicitly superseded; no requirement or approved decision was changed.


## G2 LL1941 bench data-sheet template — 2026-12-02

- [x] Added `docs/G2_LL1941_BENCH_DATA_SHEET_TEMPLATE_REV0_1.md` for traceable recording of transformer identity, fixture grounding, four-wire DCR, turns ratio, Lm/leakage, winding capacitance, insulation data, complete E96 load networks, frequency response and level dependence.
- [x] Included corrected complete-interface Lm comparison thresholds and marked DL-103 40 Ω cases as characterization-only.
- [x] Indexed the template in README.md.

The template is unfilled; no transformer measurement or hardware test has occurred. G2 remains OPEN pending measured LL1941 loaded response and explicit review/approval.


## G2 LL1941 critical bench-evidence review — 2026-12-02

- [x] Critically reviewed the corrected complete-interface Lm thresholds, inferred 0.363 H scenario, low-voltage bench protocol and unfilled data-sheet template.
- [x] Independently derived the 0.5 dB incremental-loss sensitivity and solved the complete complex-network roots: 1:16 DL-103 0.669876 H / 0.874762 H and Quintet Red 0.180447 H / 0.192598 H at 100/500 Ω. The 1.456714953 multiplier is only the resistive one-pole approximation.
- [x] Added `analysis/phono/ll1941_lm_margin_sensitivity.py` and `docs/G2_LL1941_CRITICAL_BENCH_EVIDENCE_REVIEW_REV0_1.md`; indexed both in README.md.
- [x] Identified bench-protocol refinements: preserve absolute gain as well as normalized response; control low-frequency core flux using V/f; measure each primary winding before parallel connection; establish an uncertainty budget and guard-band; distinguish one-specimen characterization from production spread.

The 0.5 dB values are sensitivity calculations, not approved requirements. The script reuses the current complete-interface model and regression-checks the 1 dB roots; it has not been executed from a repository checkout in this session. No LL1941 specimen, bench measurement, SPICE simulation, physical test, ratio/load approval or G2 gate closure is claimed. The bench data-sheet template remains unfilled and actual transformer loaded response remains the decisive external dependency.


### LL1941 bench protocol and data-sheet execution clarifications — 2026-12-02

- [x] Appended explicit primary-terminal voltage and absolute-transfer recording requirements to the LL1941 bench protocol.
- [x] Added V/f-controlled low-frequency level guidance; equal primary voltage at 20 Hz produces approximately 50× the core flux of 1 kHz, and 10 Hz approximately 100×, in the linear sinusoidal approximation.
- [x] Added individual primary-winding DCR/polarity checks before 1:32 paralleling, measurement uncertainty budgeting, and single-specimen versus production-spread boundaries.
- [x] Extended the unfilled bench data-sheet template with winding symmetry, absolute transfer, primary-terminal voltage, V/f and uncertainty records.

These are proposed test-execution clarifications, not approved PHONO requirements or pass/fail limits. No physical LL1941 characterization, mains/HV work, insulation test, or G2 gate closure is claimed.


## G2 LL1941 low-voltage fixture architecture proposal — 2026-12-02

- [x] Defined an instrument-agnostic low-voltage measurement architecture for source-impedance emulation, both primary connections, corrected secondary loads, complex transfer metrology, fixture correction and V/f-controlled level sweeps.
- [x] Defined the minimum ten principal ratio/source/load combinations, with DL-103 40 Ω retained only as optional characterization.
- [x] Recorded unresolved terminal-specific wiring and instrument-inventory dependencies; indexed the proposal in README.md.

This is a fixture architecture proposal only. No exact instrument/part selection, terminal wiring drawing, fixture build, measurement, simulation or physical test is claimed. G2 remains OPEN.


### LL1941 manufacturer connection-drawing source check — 2026-12-02

- [x] Opened the primary Lundahl LL1941 datasheet R101123 and inspected its component-side pin layout and separate 1:16 / 1:32 connection drawings.
- [x] Confirmed the manufacturer gives different cartridge-grounding descriptions for the two ratios: primary centre tap for 1:16 and primary “cold” for 1:32; retained the separate unbalanced-input and coax-cartridge grounding notes.
- [x] Added the source and grounding distinction to the low-voltage fixture architecture proposal.

The exact terminal wiring drawing has not yet been created or independently checked against a physical fixture. No wiring has been built or energized. Datasheet connection instructions are not a substitute for fixture inspection or qualified review.


## G2 MC topology recommendation recorded — 2026-12-02

- Completed the outstanding SUT-versus-active MC topology comparison as an engineering recommendation: LL1941 in 1:16 is the working candidate; corrected 100 Ω E96 network is the common nominal-load candidate for DL-103 and Quintet Red.
- Updated D-009 to show that the comparison task is complete while formal user approval remains pending; added proposed D-028 with the technical rationale, limitations and residual evidence.
- Re-fetched `project/DECISIONS.md` and verified D-009 and D-028; the decision-register change is recorded in commit `b700a693b73293336fee3c3b6f36ea2c7e2a4ae6`.
- No transformer measurement, SPICE simulation, physical test, requirement change or G2 gate closure is claimed. PH-003 loading remains proposed; actual LL1941 loaded response remains unverified.


## G2 LL1941 complete-MM-interface termination correction — 2026-12-02

- **Error identified:** several LL1941 MC calculations treated 47 kΩ as the external shunt resistor while also including the 1 MΩ grid-return branch through 2.2 µF. This did not match the actual MM candidate circuit.
- **Root cause resolved:** the MM candidate's physical 49.3 kΩ input resistor is intentional compensation; in parallel with the coupled 1 MΩ grid return it produces approximately 46.957 kΩ real termination at 1 kHz, meeting the nominal 47 kΩ MM load. The 49.3 kΩ resistor must be retained in the 40 Ω and 100 Ω SUT load states.
- **Corrected E96 networks:** 1:16 = 12.1 kΩ ∥ 49.3 kΩ / 59 kΩ ∥ 49.3 kΩ / 147 kΩ with 49.3 kΩ removed; 1:32 = 287 kΩ ∥ 49.3 kΩ / 116 kΩ / 1.24 MΩ, with 49.3 kΩ removed for the final two.
- **Corrected decisive DL-103 result:** 1:16 / 100 Ω label is 104.571 − j1.364 Ω at 1 kHz; required primary-referred Lm for ≤1 dB additional loss at 20 Hz is 0.463302 H. The hypothetical 0.363 H case gives −1.528 dB in the corrected model.
- Corrected the reproducible load, Lm, tolerance, frequency-sweep, partial-noise, Q1/Q2 and four-triode full-chain scripts; added explicit correction sections to their engineering reports. Updated D-028 accordingly.
- Recomputed the changed 1:16/40 Ω, 1:16/100 Ω and 1:32/40 Ω input cases independently in the analysis runtime. Full-chain 1 kHz outputs and noise values were recalculated; 4096/8192 phase convergence was checked for the affected four-triode full-chain cases.
- **Still pending:** rerun the D-026/ECC99 downstream nonlinear cascade at the four corrected source levels identified in its report; the previous affected cascade rows are explicitly superseded and must not be used as current results.
- New common-input/load-bank proposal is indexed in README. It remains a proposal; no exact relay part, schematic/PCB release, physical transformer measurement, SPICE simulation, physical test or safety review is claimed. PH-003 and G2 remain open.

- Added the PH-002 proposed 100 pF total-input-capacitance point to the LL1941 frequency sweep; actual cable/PCB/relay/tube capacitance remains unmeasured and 100 pF remains proposed.


## G2/G3 corrected D-026/ECC99 cascade and LL1941 input integration — 2026-12-02

- Reran the four source levels affected by the corrected 49.3 kΩ + coupled 1 MΩ phono input termination. Three D-026/ECC99 cases converged at 1024/2048 phase samples; the 1:32 Quintet Red / 40 Ω case remains a D-026 bounded-solver no-solution, not a physical clipping result.
- Reproduced the existing 1.746541 V RMS source / 5 V RCA baseline to numerical precision in an independent analysis-runtime implementation. Added the repository rerun script and result report; the committed script has not been executed from a repository checkout in this session.
- Added a functional LL1941 1:16 input/load/grounding integration sheet and indexed it in README. Manufacturer grounding instructions are recorded, including pins 9/8, pin 8 can/core, and the unbalanced-coax pin-2 exception.
- **Still pending:** terminal-by-terminal CAD capture and independent pin/netlist check against Lundahl R101123; reconcile the local input-ground node to the system signal-ground/chassis bond plan before PCB release. The functional sheet is not a PCB-ready schematic.
- No physical transformer measurement, SPICE simulation, PCB implementation, relay test, hum test, safety validation, load approval or G2 gate closure is claimed. G2 remains OPEN.


## G2/G3 corrected D-026/ECC99 cascade and LL1941 pin-level input integration — 2026-12-03

- Repeated all four corrected phono source-level cases with the existing D-026/ECC99 quasi-static Koren equations at 1024 and 2048 phases. C1–C3 reproduce the prior RCA RMS/THD results and remain within the negative-grid domain of the modeled stages.
- Corrected the C4 disposition: the old +0.1 V first-cathode solver lower bound was an arbitrary numerical bound, not a physical constraint. Widening the bound to −1.0 V yields a mathematical solution; a −2.0 V sensitivity rerun agrees. However, the D-026 follower reaches +0.449 V grid-to-cathode and is positive for 29.05% of the 2048 samples. Since the model has no grid-current law, C4's computed 22.54 V RMS RCA / 0.09985% THD is diagnostic extrapolation only and is not a valid cascade prediction.
- Added revision 0.2 calculation script/report with the widened solver domain and explicit positive-grid validity check. The calculations were independently executed in the analysis runtime; the committed script has not been run from a repository checkout in this session.
- Inspected Lundahl LL1941 manufacturer drawing R101123 and transcribed the exact 1:16 pin links: pins 1–4 and 10–7; cartridge input pins 5/2; secondary output pins 6/9; pin 8 can/core. For unbalanced coax, pin 2 is the cartridge return and pins 1+4 are not additionally grounded; pins 9 and 8 connect to input ground.
- Added the revision 0.2 pin-level input/grounding schedule. The local IGND_IN return topology is specified, but the system-wide signal-ground/chassis bond point remains unresolved in G1/G6 and is deliberately not invented. CAD capture, footprint orientation, netlist/ERC and final chassis isolation review remain pending.
- No physical LL1941 measurement, SPICE simulation, PCB implementation, relay test, hum test or safety validation is claimed. No ratio/load approval or gate closure. G2 remains OPEN.


### C4 grid-current model follow-on identified — 2026-12-03

- Inspected the repository's existing curated `simulation/models/JJ_Triodes_Koren.lib`. Its generic TRIODE subcircuit already includes a grid-current branch: diode D3, series resistance RGI, and `DX D(IS=1N RS=1 CJO=10PF TT=1N)`; the JJ-ECC83S instance sets RGI=2 kΩ.
- This is the traceable project model candidate for replacing the plate-only C4 extrapolation. It is a third-party Koren implementation, not a JJ-endorsed model and not independently validated for this large-signal trajectory.
- A coupled phase-domain solver including the external D-026 follower grid stopper, 1 MΩ grid-return branch, grid-current branch, stage-2 plate loading and follower cathode KCL is still required. A partial exploratory implementation was not converged across the full waveform and is not reported as a result.
- C4 remains unresolved; no model-based C4 output/THD is accepted.


## G2/G3 D-026/ECC99 coupled Koren grid-current cascade — 2026-12-03

- Integrated the existing generic Koren D3/RGI branch into the phase-domain D-026 equations. The coupled solver includes the external 1.0 kΩ follower grid stopper, 1.0 MΩ grid return, stage-2 plate loading, stage-2 cathode-current balance, follower grid-node KCL and follower cathode KCL.
- Used the project library values RGI=2.0 kΩ, diode IS=1 nA and RS=1 Ω, with an explicit 27 °C thermal-voltage assumption. CJO and TT remain omitted because this is quasi-static, not transient analysis.
- Recomputed all four corrected phono source cases at 1024 and 2048 phases in an independent analysis-runtime implementation. C1–C3 remain negative-grid; C4 converges with 64.95 µA peak grid current and positive grid voltage for 28.955% of phase samples.
- 2048-phase RCA results: C1 5.698665 V RMS / 0.0193136% H2–H10; C2 10.744340 V RMS / 0.0369566%; C3 12.301221 V RMS / 0.0426176%; C4 22.477507 V RMS / 0.1116866%. Phase-count differences are below 1e-7 V RMS and 2e-6 percentage points THD; maximum coupled KCL residual is below 1.3e-10 A.
- Added `analysis/phono/d026_ecc99_grid_current_coupled_cascade.py` and `docs/G2_G3_D026_ECC99_COUPLED_GRID_CURRENT_CASCADE_REV0_1.md`; indexed both in README. Re-fetched the committed script/report and checked their contents. The committed script has not been executed from a repository checkout in this session; the stated results come from the independent analysis-runtime implementation of the same equations.
- The previous C4 plate-only extrapolation is superseded. The new C4 result is a grid-current-inclusive model estimate, not a validated physical prediction: the generic diode is not a measured JJ ECC83S grid-current characteristic. No tube-specific grid-current validation, SPICE/transient simulation, physical measurement or safety validation is claimed. G2 remains OPEN.

### LL1941 CAD and pin-level electrical audit disposition — 2026-12-03

- Re-inspected the revision 0.2 pin-level schedule against the recorded Lundahl R101123 connection transcription. The scheduled 1:16 links and connections are internally consistent: pins 1–4 primary series link; pins 10–7 secondary series link; pin 5 cartridge hot; pin 2 coax return; pin 6 secondary hot; pins 9 and 8 to IGND_IN.
- The coaxial grounding rule remains explicit: T1_PRI_CT (pins 1+4) is not bonded to IGND_IN; pin 2 is the cartridge return. The shared input/load branches return to IGND_IN. This is a document-level connectivity review only, not a CAD-generated netlist/ERC result.
- Checked the available environment for KiCad/Eeschema command-line tools; neither is installed, and no existing KiCad schematic artifact was found in the repository index. Therefore native CAD capture, symbol/footprint orientation check, generated-netlist continuity audit and ERC have **not** been performed and are not claimed.
- The system signal-ground/chassis bond location remains unresolved in G1/G6. Keep the existing HOLD: do not add a local IGND_IN-to-chassis bond. Relay part selection, contact ratings, fail-safe state, break-before-make timing and footprint checks also remain pending; no PCB release is authorized.


## G2 stereo LL1941/MM input CAD capture — 2026-12-03

- Added a reproducible stereo input schematic generator and project-local KiCad symbol definitions under `scripts/cad/generate_stereo_phono_input.py`. The functional drawing covers left/right MM and MC inputs, LL1941 1:16 pin map, break-before-make source-selection abstractions, 49.3 kΩ termination, 12.1/59.0/147 kΩ selectable-load branches, 50 pF parasitic allowance, 2.2 µF coupling and 1 MΩ grid return, terminating at the existing E88CC MM/RIAA channel interfaces.
- Corrected the output coupling/grid-return net assignment so the capacitor output, 1 MΩ grid return and RIAA interface connector share PHONO_RIAA_IN_L/R. The exported-netlist checker asserts this node and the manufacturer pin assignments.
- IGND_IN remains a named isolated local input return. J_GND_BOUNDARY exposes IGND_IN and PHONO_SIG_GND_TRUNK on separate, unshorted terminals. This sheet adds no local chassis or PE connection and does not resolve the G1/G6 single-point signal-ground/chassis strategy.
- Footprints are deliberately blank. Relay contacts are functional abstractions; relay coil/control circuitry, contact ratings, timing, power-loss state and physical pin/footprint orientation remain unverified. The CAD is not a PCB release.
- KiCad 7.0.11 was installed on the GitHub Actions runner. First workflow run 47002425162 successfully ran the generator but `kicad-cli sch export netlist` failed with “Failed to load schematic file”; consequently no netlist assertion or ERC was executed. This is a real failed check, not a pass.
- Added a second workflow run 47002599739 with the required legacy schematic cache-library file and the corrected generator/netlist checker. At the time of this status update, its KiCad installation step is still in progress; no second-run result is yet available. No generated schematic/netlist/ERC artifact has yet been committed to the repository.
- Current CAD integration note: `docs/G2_STEREO_PHONO_INPUT_CAD_INTEGRATION_REV0_1.md`. The generator and checker are indexed in README. G2 remains OPEN; native CAD load, netlist continuity, ERC, physical footprints and system grounding are not yet verified.


## G2 stereo phono CAD workflow correction and grounding-interface reconciliation — 2026-12-03

- Rechecked the actual GitHub Actions logs. Run 47002599739 installed KiCad 7.0.11, generated the legacy schematic/cache, then failed at kicad-cli sch export netlist with "Failed to load schematic file"; netlist assertions and ERC were skipped. No netlist or ERC pass is claimed from that run.
- Corrected the generated legacy project cache: library-qualified symbol IDs such as TAF:LL1941_10PIN now have corresponding TAF_LL1941_10PIN cache definitions. Generator change commit: 6945a4b89cb9f682ed514ebc9a55a1a07f727a48.
- Confirmed KiCad 9.0.9 was installed successfully in run 47003616752, but its CLI exposes only sch erc and sch export; sch upgrade is not available in that release. The attempted upgrade therefore failed before netlist export. No netlist/ERC pass is claimed.
- Updated the active workflow to the official KiCad 10.0 release PPA, where the kicad-cli sch upgrade command is documented. The current attempt is run 47003773451; at this status update it is still in the KiCad installation step. Native conversion, netlist export, assertions, ERC and generated-artifact commit remain pending.
- Strengthened scripts/cad/check_stereo_phono_netlist.py to check the complete resistor/relay return paths, capacitor and grid-return grounding, exact MC hot-node membership, and continued separation of IGND_IN from PHONO_SIG_GND_TRUNK. This checker has not yet been executed against an actual exported KiCad netlist.
- Removed the obsolete duplicate workflow .github/workflows/phono-input-cad.yml; the active workflow is .github/workflows/phono-input-cad-v2.yml.
- Added the G1/G6 ground-interface reconciliation to docs/G2_STEREO_PHONO_INPUT_CAD_INTEGRATION_REV0_1.md: J_GND_BOUNDARY pin 1 exposes IGND_IN and pin 2 exposes PHONO_SIG_GND_TRUNK as separate nets. G1 does not approve the detailed phono signal-ground/chassis topology; G6 requires PE/chassis bonding independently and defers any signal-ground/chassis bond until current-loop/EMC analysis. No local net tie, chassis bond or PE connection is added. The system-level signal-ground return and chassis bond remain open.
- Indexed the integration record in README. No requirements or approved decisions were changed.

**Current disposition:** native KiCad schematic load/export, actual electrical netlist, netlist assertion execution, ERC, generated CAD/netlist/report commit and final top-level ground-return closure are still pending. G2 remains OPEN. No physical LL1941 measurement, SPICE simulation, PCB release, relay validation, hum test or safety validation is claimed.


## G2 CAD conversion correction — legacy schematic requires Eeschema GUI save — 2026-12-03

- Run 47003773451 installed KiCad 10.0.8 successfully. The CLI help confirmed sch upgrade exists, but applying it to the legacy Eeschema v4 file failed with "Expecting '(' ... line 1"; the command accepts S-expression schematic formats, not the pre-6.0 legacy .sch format. Netlist export, assertions and ERC were skipped. This is a format/tool boundary, not a confirmed electrical defect.
- Added scripts/cad/upgrade_legacy_schematic.py to open the legacy schematic in Eeschema under Xvfb, save the modern .kicad_sch copy, and verify its native file header. The active workflow installs xvfb/xdotool for this conversion.
- Added native symbol-library migration using kicad-cli sym upgrade, producing TAF.kicad_sym from the preserved TAF.lib source.
- Strengthened the XML netlist checker to require exact membership for the transformer pin groups, source nodes, input nodes, selectable-load branches, coupled RIAA input and the complete IGND_IN return set. It also checks that the trunk boundary remains separate.
- Added the compensated MM termination cross-check to the integration note: 49.3 kΩ physical resistor plus the 1 MΩ / 2.2 µF coupled grid-return branch gives approximately 46.957 kΩ effective resistive termination at 1 kHz. This preserves the PH-002 47 kΩ requirement and the existing LL1941 load calculations; do not substitute another 47 kΩ shunt.
- The available MM/RIAA candidate is only a single-channel SPICE netlist; there is no stereo RIAA KiCad sheet in the repository. The input sheet therefore has documented left/right connector-level mapping to the per-channel G1 input, but a complete stereo top-level RIAA CAD/netlist integration remains open.
- Current workflow attempt: run 47004389999, using the serialized active workflow. At this update it is still installing KiCad; GUI conversion, symbol-library migration, actual netlist, exact connectivity assertions, ERC and repository artifact commit remain pending.

**Current disposition:** no actual KiCad netlist or ERC pass is yet established. No generated CAD artifact has been committed. G2 remains OPEN; the top-level stereo RIAA CAD and system ground-return closure remain outstanding. No SPICE simulation, physical LL1941 measurement or safety validation is claimed.


## Headless Eeschema conversion diagnostic — 2026-12-03

- First Xvfb/Eeschema conversion attempt (run 47004178552) failed after 90 s because the automation did not identify a visible Eeschema window; Xvfb reported one visible window with an empty title. No native .kicad_sch was produced, so symbol-library conversion, netlist export, assertions and ERC were skipped.
- Updated scripts/cad/upgrade_legacy_schematic.py to capture window title, class and PID, accept Eeschema class/PID as well as title matching, and include the Eeschema startup log in failures. A tuple-iteration defect in that diagnostic update was corrected in commit f0e4924c191d6a0589ff1ff66c9e30e2efd44608.
- Latest attempt is run 47004595601 using the corrected helper; it is pending. The GUI conversion itself is not yet demonstrated.
- Runs 47004389999 and 47004375804 were superseded/cancelled or failed during earlier workflow revisions; they did not produce CAD artifacts.

**Disposition remains OPEN:** no generated native schematic, KiCad netlist, ERC report or generated-artifact commit exists yet. The workflow is not to be considered passed until a native schematic is actually saved, the netlist checker passes, ERC is reviewed, and the outputs are committed and re-opened.


### Follow-up on the first Eeschema GUI attempt

The uploaded artifact from run 47004178552 was downloaded and inspected. Its conversion log contains only a GTK accessibility/DBus warning; it contains no Eeschema parse/load error. The timeout therefore proves that the automation failed to identify a visible window, not that KiCad rejected the schematic. The diagnostic helper now records window class and PID and matches the Eeschema process PID, so the next run can distinguish a blank-titled editor window from the Xvfb root window. No schematic conversion is claimed from the failed attempt.


### Legacy schematic generator output inspection

The uploaded legacy schematic from run 47004178552 was inspected independently: KiCad legacy v4 header, 33 component instances, 82 net labels, two explicit no-connect markers, and seven custom symbol definitions in both TAF.lib and the qualified project cache. The expected IGND_IN, PHONO_SIG_GND_TRUNK, left/right RIAA input, MC hot and MM hot labels are present. This confirms generator output structure only; it does not prove that Eeschema loaded the file or that the pin coordinates form the intended netlist.


### Generator syntax error and correction — 2026-12-03

- Run 47004595601 installed KiCad 10.0.8 but stopped at the generator step. The MM relay-state annotation was inserted with a literal backslash-n in the Python tuple, causing a SyntaxError at line 132. No schematic was generated in that run; conversion, symbol migration, netlist, assertions and ERC were skipped.
- Corrected the source to use a real line break in commit 531a5547b5ea574b838f52a4b7f6f8c7d852c2fc and re-opened the affected source lines to confirm the tuple syntax is now structurally correct.
- New run 47004815089 is queued against the corrected generator. No CAD/netlist/ERC pass is claimed until this run or a subsequent run reaches and passes those checks.


### Corrected-generator rerun and CI loop guard — 2026-12-03

- The corrected generator source commit 531a5547 was queued as run 47004815089, but that run was cancelled during KiCad installation when the active workflow was updated.
- Added [skip ci] to the generated-artifact commit message so the workflow's own CAD commit cannot recursively trigger another CAD run if KiCad's legacy-to-native conversion emits nondeterministic UUIDs. Workflow change: 115040834a0db63df1b38750d6abeb7a528c5891.
- Latest run 47004899390 is queued against the corrected generator and loop-guarded workflow. Its generator, Eeschema conversion, symbol migration, netlist, assertions, ERC and commit stages have not yet run.


### Latest CAD run state

Run 47004899390 has started against the corrected generator and the active CI loop guard. At the latest check, checkout had completed and the KiCad 10.0.8 installation step was still running; schematic generation and all later checks had not yet started. README now also indexes the Eeschema conversion helper. No generated CAD artifact or verification result is claimed.


## Stereo phono CAD conversion — headless GUI remediation — 2026-12-03

- Run 47004899390 completed with failure. KiCad 10.0.8 installed and the generator produced the legacy v4 schematic plus symbol cache. The conversion helper launched an Eeschema process, but the Xvfb session exposed only its root window (window ID 543, no title/class/PID); Eeschema produced no parse error, only a GTK accessibility-bus warning. The conversion step timed out after 90 s. No native schematic, netlist, ERC report or generated-artifact commit resulted.
- The failed-run artifact (ID 15671199276) was downloaded and inspected. It contains the 13,640-byte legacy schematic, 2,253-byte project symbol library, 2,309-byte cache and a 206-byte Eeschema log. The generator output is present; native conversion is absent.
- Remediation commit be008ea4 adds Openbox, a private D-Bus session and the accessibility bridge package to the CI image; conversion now runs Eeschema inside that managed virtual desktop with NO_AT_BRIDGE=1.
- Remediation commit 0c091df changes window enumeration to include all X11 windows and expands timeout diagnostics to capture the X11 window tree and matching process list. It does not weaken the native-file header check or bypass Eeschema.
- Workflow run 47083487777 is queued/running against these changes. Await its actual conversion, netlist, assertion and ERC evidence before updating acceptance status.

**Current disposition:** legacy source generation is repeatable; Eeschema native conversion remains unproven. Electrical netlist, ERC, generated-artifact commit, stereo RIAA top-level integration and G1/G6 signal-ground trunk closure remain pending. No simulation, physical measurement or safety validation is claimed.


### Eeschema window activation failure and correction — 2026-12-03

- Run 47083487777 confirms the Openbox/D-Bus environment resolved the original window-discovery timeout: Eeschema produced a candidate X11 window (ID 4194305) within 12 seconds. The helper then failed at window activation; no native .kicad_sch was saved, and all later checks were skipped.
- Artifact 15707531917 was downloaded and inspected: it contains the generated legacy schematic and symbol libraries, but no native schematic; the Eeschema stdout/stderr log is empty. The activation exception, not an Eeschema parse diagnostic, terminated the job.
- The window search had been broadened to include unmapped X11 windows. This could select a hidden Eeschema-owned window that cannot be activated. Commit 247b4c1 restores the only-visible filter now that Openbox is present, while retaining window-manager activation with direct-focus fallback and expanded timeout diagnostics.
- New run is queued against commit 247b4c1. Native conversion remains unproven until a non-empty S-expression .kicad_sch is produced and reopened by KiCad CLI for netlist/ERC.


### Legacy source pin-coordinate cross-check

The failed-run legacy schematic/cache artifact was independently parsed against its seven custom symbol definitions. All 84 declared symbol pins across 33 component instances resolve to exactly one generated net label or one explicit no-connect marker: 82 labelled pin positions plus the two intended LL1941 pin-3 no-connects. No unlabelled symbol pin positions were found. This is a generator-coordinate/source-file cross-check only; it is not a KiCad-exported electrical netlist and does not replace the required exact XML netlist assertions.


### First-run KiCad Setup dialog identified — 2026-12-03

- Run 47083952719 reached Eeschema but timed out before creating the native schematic. Its captured X11 window list identifies the blocking first-run dialog as **KiCad Setup** and the editor title as **untitled [Unsaved] — Schematic Editor**.
- The helper's dialog handler did not include the exact "KiCad Setup" title. Its editor-title test also incorrectly excluded the legitimate "Unsaved" title because it searched for the substring "save". These two automation defects explain why the editor did not receive the save command while the setup dialog remained open.
- Commit 0e697c1 adds KiCad Setup to the first-run dialog default-action handler and recognizes any Eeschema Schematic Editor window regardless of the unsaved title marker. The helper still requires a real non-empty native .kicad_sch file with the correct S-expression header before succeeding.
- The next workflow run will test this correction. No native schematic/netlist/ERC/commit is claimed yet.


### KiCad Setup modal remains active despite global Enter — 2026-12-03

- Run 47084538451 again reached Eeschema but no native schematic was saved. The final window list shows both KiCad Setup and untitled [Unsaved] — Schematic Editor still present under the Eeschema process. The default global Enter action did not dismiss the setup window; the editor remained behind the modal.
- Commit f648d69 changes the helper to send Return directly to the setup window, then Escape and a window-close request if that same dialog remains. The Ctrl+S command is also sent directly to the editor window instead of relying on global keyboard focus. The native-file existence and S-expression header checks remain mandatory.
- Next workflow run will test direct-window interaction. No native schematic/netlist/ERC/commit is claimed yet.


### KiCad Setup window-close created a secondary confirmation — 2026-12-03

- Run 47085100483 failed to save the native schematic. After the helper sent Return and Escape to the KiCad Setup window, it then sent WM_DELETE_WINDOW; the resulting visible window list contains a new Confirmation dialog and the editor still titled untitled [Unsaved]. The close request therefore created a secondary modal rather than completing setup.
- Removed the window-close request. The helper now captures a root X11 screenshot (XWD) and full window tree if saving still fails; the CI artifact includes that screenshot for direct visual diagnosis. The setup and save keystrokes are sent to their target windows.
- Commits 1f37223 and 7ad6e7f apply the helper and artifact changes. Next run will identify the actual setup dialog controls from the screenshot if the direct-key handling still fails.
- No native schematic/netlist/ERC/commit is claimed.


### Independent recomputation of compensated MM termination — 2026-12-03

The 46.957 kΩ real / 46.970 kΩ magnitude termination figure is correct for the full input model; a resistors-only parallel check is insufficient. Recomputed at 1 kHz from the actual network: R49 = 49.3 kΩ to IGND_IN in parallel with C_SH = 50 pF and the series 2.2 µF coupling capacitor followed by (1 MΩ ∥ 31.24 pF E88CC Miller estimate). The resulting complex input impedance is 46,956.751 − j1,126.302 Ω, magnitude 46,970.256 Ω. The 81.24 pF total capacitance is the 50 pF fixed allowance plus 31.24 pF Miller estimate. The calculation agrees with analysis/phono/mm_full_chain_selectable_load_1khz.py; no load-value correction is required. Updated the two G2 load-reconciliation paragraphs to state these capacitance assumptions explicitly.
