# Decision Register

**Rule:** proposals are not approved decisions. Add new entries; do not silently rewrite history.

| ID | Topic | Current state | Rationale / next action |
|---|---|---|---|
| D-001 | Primary analog signal path | Confirmed: tube-based | Preserve original requirement; auxiliary semiconductor circuits permitted |
| D-002 | Stereo architecture | Confirmed: two channels | Keep channel symmetry and crosstalk visible in design |
| D-003 | Output stage strategy | Preferred: separate tube RCA and XLR stages | Compare against shared-buffer architecture later |
| D-004 | True-balanced XLR | Confirmed function; implementation open | Compare active differential and transformer-coupled; impedance-balanced alone is insufficient |
| D-005 | B+ rectification | Confirmed: vacuum-tube rectifier | Choose only after load/transformer/rectifier calculations |
| D-006 | Tone controls | Confirmed: passive bass/treble with physical DIRECT bypass | Calculate insertion loss and gain compensation |
| D-007 | Remote controls | Confirmed: remote adjusts volume only | Do not add remote input/tone/gain functions without approval |
| D-008 | Volume implementation | Open | Compare motorized potentiometer and relay attenuator |
| D-009 | MC topology | Engineering comparison complete; LL1941 1:16 SUT recommended as the working candidate; formal user approval remains pending | See proposed D-028 and `docs/G2_MC_TOPOLOGY_COMPARISON.md`; do not treat the recommendation as an approved topology or G2 gate closure |
| D-010 | Heater supply | Open | Compare AC/DC and reference/elevation |
| D-011 | PHONO supply | Open | Compare shared rectifier with dedicated filtering vs separate supply |
| D-012 | Bluetooth module/codec | Open | Select module and codec after interface/noise requirements |
| D-013 | Safety conformity route | Open | Identify sales/use jurisdiction and qualified assessment path |
| D-014 | Numerical performance proposal set | Not approved | Resolve conflicts/conditions with user before baseline freeze |

## Decision record standard

### Recordkeeping convention

- **Project decision-record time zone:** `Europe/Vilnius` (Vilnius, Lithuania), as specified by the user.
- For new records, use ISO 8601 local date-time with the explicit UTC offset, for example `2026-11-29T18:30:00+02:00`. The offset must match the date (Vilnius uses UTC+02:00 in standard time and UTC+03:00 during daylight-saving time).
- If the exact time of a historical event or approval is not evidenced, retain a date-only value or state that the time is not recorded. Never infer or backfill a time.
- This is a recordkeeping convention, not a technical design decision and does not create a new D-ID.

### Required fields for each material decision

- **ID and recorded date/time:** unique sequential D-ID; Vilnius local time with explicit UTC offset when known.
- **Title / decision statement:** concise statement of exactly what is being decided.
- **Status:** Proposed / Approved / Rejected / Superseded. A proposal is not an approval.
- **Decision owner and approval evidence:** identify the user's explicit approval and its evidence; do not infer approval from discussion or assistant recommendations.
- **Context and affected requirement IDs:** cite the relevant SYS/IN/CTRL/OUT/PERF/PH/PSU/SAFE/EMC/SIM/DATA IDs.
- **Options considered:** include defer/no-change where relevant; state what was not evaluated.
- **Technical rationale and evidence:** separate sourced facts, calculations, simulations, physical measurements, and engineering judgment. Include equations, units, operating conditions, tolerances, margins, source title/revision/date and exact relevant parameters where applicable.
- **Assumptions, limitations and unresolved items:** make uncertainty explicit; identify evidence still required.
- **Implications:** safety (including single-fault behavior), performance, reliability/ageing, compatibility, manufacturability, serviceability and cost, as applicable.
- **Reversibility and consequences:** explain downstream effects and the cost/risk of changing the decision later.
- **Affected project files and verification:** list documents, schematics, models or test artifacts to update; state what was actually checked.
- **Supersedes / superseded by:** link the prior or replacement D-ID; do not erase the historical record.

### Entry handling

- Add new entries; do not silently rewrite approved history.
- Keep proposals visibly Proposed until the user explicitly approves them.
- Approved records are immutable in substance. Correct factual errors with a dated amendment or a new superseding record, preserving the original audit trail.
- Existing legacy entries are retained as recorded. Missing historical fields must not be fabricated; add a clearly dated amendment only when new evidence becomes available.
- A GitHub commit records a repository change; it is not evidence of a separate backup, engineering verification, or gate approval.



| D-015 | Revised master prompt | Approved by user on 2026-11-29 | Approval covers the revised English master prompt as the project working baseline; it does not automatically approve open numerical targets, loading values, jurisdiction or implementation choices. |


## User design guidance (not a technical requirement or architecture approval)

**Recorded:** 2026-11-29

- **Design philosophy:** Balanced — pursue high-end performance with engineering pragmatism.
- **Cost philosophy:** Cost-conscious — control cost and avoid unjustified expense.
- **Constraint:** This guidance does not authorize changing, weakening, or reinterpreting any confirmed requirement or approved performance target. In particular, the original THD target and all safety requirements remain unchanged unless the user explicitly approves a formal revision.
- **Application:** When comparing candidate architectures and components, show measurable performance, safety/reliability implications, lifecycle and availability considerations, and total cost. Prefer the least-cost option that demonstrably meets the approved requirements with adequate engineering margin; do not select a cheaper option that compromises safety, correctness, or confirmed performance.
- **Status:** Guidance only. It does not select a circuit topology, component, performance target, or implementation.

## D-016 — Input interfaces and source selection

**Date:** 2026-11-29  
**Status:** Approved by user

- Two stereo RCA LINE inputs.
- No balanced XLR inputs.
- Bluetooth is an independent, separately selectable source.
- Input/source selection is manual.
- Input signal switching uses relays.

**Scope and constraints:** This decision confirms the source interface and selection method only. It does not authorize remote input selection; remote control remains volume-only. Relay type, contact arrangement, control circuit, grounding, mute sequencing, and failure-state behavior remain engineering design items. The confirmed balanced XLR output requirement is unchanged.

**Evidence:** Explicit user answers in the project conversation on 2026-11-29.


## D-017 — Line preamplifier target performance specification

**Recorded:** 2026-11-29T20:58:28+02:00 (Europe/Vilnius)  
**Status:** Approved by user

**Decision statement:** Adopt the user's “Tube Line Preamplifier — Target Performance” specification as the approved line-stage performance baseline. This decision does not declare any target achieved or verified.

**Context and affected requirements:** PERF-001 through PERF-014; IN-007; OUT-001 through OUT-004; SYS-001/SYS-002. The targets apply to the line preamplifier. They do not automatically redefine MM/MC phono-stage performance requirements.

**Approved target values and conditions:**
- Frequency response: 10 Hz–50 kHz, +0/−0.5 dB, at 1 V RMS output into 10 kΩ.
- THD: ≤0.01% at 1 kHz, 1 V RMS into 10 kΩ; ≤0.03% at 20 Hz and at 20 kHz, each at 1 V RMS into 10 kΩ.
- Maximum output: ≥5 V RMS at 1 kHz into 10 kΩ at ≤0.1% THD.
- S/N: ≥95 dB A-weighted, referred to 2 V RMS output; inputs shorted and volume at maximum.
- Output impedance: ≤150 Ω from 20 Hz to 20 kHz.
- Crosstalk: ≤−80 dB at 1 kHz, 1 V RMS into 10 kΩ.
- Channel balance: ≤0.5 dB across the normal operating range of the volume control.
- LINE input impedance: ≥47 kΩ per line input; 100 kΩ preferred.
- Line-stage gain: 6–12 dB; exact gain to be selected based on source levels and power-amplifier sensitivity.
- General conditions: THD uses a 1 kHz sine stimulus unless otherwise stated, with the stated output/load; nominal mains voltage after warm-up. User specified a 22 Hz–22 kHz THD measurement bandwidth and A-weighting for S/N.

**Measurement-method conflict requiring resolution:** The specified 22 Hz–22 kHz THD bandwidth is not suitable for both edge-frequency THD tests as written. At 20 Hz, the fundamental lies below the 22 Hz lower cutoff. At 20 kHz, the 2nd and higher harmonics lie above the 22 kHz upper cutoff. Therefore, the numeric limits are approved, but the analyzer bandwidth / harmonic-integration method for PERF-003 and PERF-004 remains unresolved. Do not claim these tests pass using the stated bandwidth without an agreed technically valid method. This clarification does not change the approved THD limits.

**Other implementation details left open:** exact gain within 6–12 dB; channel-balance range endpoints; crosstalk drive/termination convention; detailed S/N analyzer integration settings; confirmation whether 10 kΩ is the minimum required operating load for both RCA and XLR outputs.

**Options considered:** Adopt the supplied target specification as written; defer performance baseline; alter or relax individual targets. The user explicitly supplied the specification as final, so the supplied numeric targets are adopted without relaxation. Measurement-method conflicts are recorded as unresolved rather than silently edited.

**Technical evidence:** Explicit user specification in the project conversation dated 2026-11-29. No circuit calculations, simulation, or physical measurements are represented by this decision.

**Implications:** These targets govern subsequent line-stage architecture, gain budgeting, output-stage selection, and verification planning. THD, bandwidth, noise, crosstalk, channel tracking, input/output impedance and headroom must be designed and verified against the stated conditions. Safety requirements are unchanged.

**Affected files:** `docs/REQUIREMENTS.md` updated in the same change sequence. `docs/MASTER_PROMPT.md` remains the user-approved project mission prompt; this D-017 and the requirements matrix provide the detailed line-stage numerical baseline.

**Approval evidence:** User message beginning “Final specification — Tube Line Preamplifier — Target Performance” on 2026-11-29.

**Supersedes:** Replaces provisional/open line-stage performance conditions previously recorded in PERF-001 through PERF-010. It does not supersede phono-specific requirements or the overall project safety rules.


## D-018 — Frequency-specific THD measurement bandwidth

**Recorded:** 2026-11-29T21:02:12+02:00 (Europe/Vilnius)  
**Status:** Approved by user

**Decision statement:** Approve frequency-specific analyzer bandwidths for the line-stage THD tests without changing any numeric THD limit or test level:
- 1 kHz THD: 22 Hz–22 kHz.
- 20 Hz THD: 10 Hz–200 kHz.
- 20 kHz THD: 10 Hz–200 kHz.

**Context and affected requirements:** PERF-002, PERF-003, PERF-004 and PERF-014. The approved THD limits remain ≤0.01% at 1 kHz and ≤0.03% at 20 Hz and 20 kHz, each at 1 V RMS output into 10 kΩ. General conditions remain nominal mains after warm-up.

**Options considered:** Retain 22 Hz–22 kHz for all three tests; use frequency-specific bandwidths; change the numeric THD limits. The user approved frequency-specific bandwidths. No numeric target was changed.

**Technical rationale:** A 22 Hz lower cutoff would exclude the 20 Hz fundamental, while a 22 kHz upper cutoff would exclude harmonics above 22 kHz in the 20 kHz test. The 10 Hz–200 kHz bandwidth includes the 20 Hz fundamental and provides a substantially wider measurement range for the 20 kHz harmonic test. The actual harmonic orders included in the reported THD, analyzer filter response, noise/residual treatment and analyzer settings must still be stated in the test procedure; bandwidth alone does not fully define a THD measurement.

**Assumptions and limitations:** “10 Hz–200 kHz” is the analyzer measurement bandwidth, not a claim that every harmonic up to 200 kHz is resolved with equal accuracy. The test procedure must define harmonic integration and account for analyzer bandwidth/filter roll-off and noise floor. No analyzer, simulation or physical test has yet been performed or verified by this decision.

**Implications:** Preserve the numeric limits and 1 V RMS / 10 kΩ test condition. Apply the specified bandwidth by test frequency in requirements and subsequent verification records. Safety requirements and project gate status are unchanged.

**Affected files:** `docs/REQUIREMENTS.md` and this decision register.

**Verification performed:** Current versions of both files were fetched from the repository before editing. The requirement rows and open-item text were updated; this decision entry records the user's explicit approval.

**Approval evidence:** User message on 2026-11-29: “approve 10 Hz–200 kHz for the 20 Hz and 20 kHz THD tests, while retaining 22 Hz–22 kHz for the 1 kHz test?”

**Supersedes:** Resolves the THD bandwidth-method conflict recorded in D-017. D-017's numeric performance targets remain unchanged.


## D-019 — Unified harmonic-THD bandwidth and separate audio-band THD+N

**Recorded:** 2026-11-29T21:14:00+02:00 (Europe/Vilnius)  
**Status:** Approved by user

**Decision statement:** Use the audio analyzer's standard THD function for all three line-stage harmonic-THD acceptance measurements, with a 10 Hz–200 kHz measurement bandwidth at 20 Hz, 1 kHz and 20 kHz. Include harmonic orders 2 through 10, provided each harmonic lies within the analyzer measurement bandwidth.

**Approved acceptance limits and conditions:**
- 1 kHz: THD ≤0.01%, at 1 V RMS output into 10 kΩ.
- 20 Hz: THD ≤0.03%, at 1 V RMS output into 10 kΩ.
- 20 kHz: THD ≤0.03%, at 1 V RMS output into 10 kΩ.

**Separate audio-band characterization:** Report THD+N over 22 Hz–22 kHz at 1 kHz, 1 V RMS output into 10 kΩ. This is a separate characterization metric and is not used for the 20 Hz or 20 kHz harmonic-THD acceptance tests.

**Reporting requirements:** For every harmonic-THD result, record the analyzer model, harmonic range actually included, measurement bandwidth, stimulus frequency, output level, load impedance and measured channel. The separate THD+N result must be identified as such and report its 22 Hz–22 kHz bandwidth and corresponding test conditions.

**Context and affected requirements:** PERF-002 through PERF-004, PERF-013 and PERF-014; new characterization requirement PERF-015. Numeric THD acceptance limits and output/load conditions are unchanged.

**Options considered:** Retain the former frequency-specific bandwidths; use 10 Hz–200 kHz for all three harmonic-THD tests; use 22 Hz–22 kHz only for a separately reported audio-band THD+N metric. The user explicitly approved the latter unified method.

**Technical rationale and limitations:** A common 10 Hz–200 kHz bandwidth avoids excluding the 20 Hz fundamental and captures the broad harmonic range relevant to the 20 kHz test. The standard analyzer THD algorithm is specified, but the analyzer model is not yet selected. At 20 kHz, harmonic orders 2–10 span 40–200 kHz; the 10th harmonic lies at the nominal upper bandwidth boundary. Actual analyzer filter response, roll-off, residual/noise treatment and effective accuracy near 200 kHz must therefore be checked against the selected instrument's documentation. “Within bandwidth” does not guarantee equal measurement accuracy near a filter cutoff.

**Open implementation details:** Select the analyzer model and document its THD algorithm, effective filter response, harmonic inclusion behavior, residual/noise treatment and relevant measurement limits. No analyzer, simulation or physical measurement has been performed by this decision.

**Implications:** Apply 10 Hz–200 kHz to all three harmonic-THD acceptance tests. Report the 1 kHz / 22 Hz–22 kHz THD+N characterization separately; do not substitute it for harmonic THD or apply it as the 20 Hz/20 kHz acceptance metric. Safety requirements and project gate status are unchanged.

**Affected files:** `docs/REQUIREMENTS.md` and this decision register.

**Verification performed:** Current versions of both files were fetched from the repository before editing. The requirements matrix and decision register are updated in this change sequence; post-commit fetch verification is required. No test or instrument configuration was performed.

**Approval evidence:** User's explicit “Question3 answer” message on 2026-11-29.

**Supersedes:** Supersedes D-018's frequency-specific bandwidth selection. D-017's numeric performance targets remain unchanged; its historical measurement-method conflict is resolved by this record.


## D-020 — Output-stage constraints and interface clarifications

**Recorded:** 2026-11-29  
**Status:** Approved user constraints; implementation choices remain open

**Decision statement:** The user confirmed the following constraints and interface definitions for the RCA and XLR audio output stages:

1. **Tube-only output stages:** The active audio output stages shall use vacuum tubes only. This restriction applies to the output-stage signal path; it does not prohibit semiconductors in auxiliary control, relay-drive, protection, muting or power-supply functions already permitted by SYS-002.
2. **XLR voltage reference:** The specified XLR output voltage is measured differentially between XLR pins 2 and 3. The 5 V RMS maximum-output acceptance target in PERF-005 is therefore to be demonstrated as a differential voltage for XLR. Per-leg voltage, phase symmetry and common-mode voltage must also be reported.
3. **Power-amplifier compatibility:** Outputs must be suitable for connection to either tube-based or solid-state power amplifiers. This is a functional compatibility requirement, not a defined numerical load envelope. Representative input resistance, input capacitance and interconnect cable loads still require engineering definition.
4. **Global negative feedback:** Global negative feedback is permitted in the output stage, but is not mandatory. Its use must be justified by analysis of distortion, output impedance, noise, stability, overload recovery and single-fault behavior.
5. **RCA topology delegated for engineering recommendation:** The user asks the engineering assistant to choose whether RCA should use a dedicated single-ended tube buffer or be derived from a shared output stage, based on the project end goals. No topology is approved by this clarification; the assistant must compare the alternatives and provide a recommendation supported by calculations, source data and (where appropriate) simulation.

**Context and affected requirements:** SYS-002, OUT-001 through OUT-004, new OUT-006 through OUT-010, PERF-005 and PERF-007. The previously approved separate RCA/XLR tube-stage preference (OUT-004 / D-003) remains in force as the preferred starting architecture, but is not a substitute for the requested comparison.

**Options considered:** Tube-only output signal stages versus semiconductor-assisted audio output stages; dedicated RCA buffer versus shared-stage derivation; feedback versus no-global-feedback implementations. The user explicitly selected tube-only output stages, confirmed differential XLR voltage measurement, permitted global feedback, and delegated the RCA topology recommendation to engineering analysis.

**Technical rationale and limitations:** These are user constraints, not evidence that any candidate circuit meets the approved performance targets. “Suitable for tube-based or solid-state power amplifiers” cannot be reduced to a universal load value without defining representative amplifier input impedances, capacitances and cable conditions. The existing PERF-007 target of ≤150 Ω from 20 Hz to 20 kHz remains unchanged. This record does not reinterpret that limit as a per-leg XLR impedance requirement; per-leg and differential impedance definitions need explicit interface analysis. Likewise, the 5 V RMS XLR target is differential (pins 2–3), not 5 V RMS per leg.

**Implications and required engineering work:** Compare tube-only active differential XLR topologies (dedicated differential tube stage and single-ended voltage stage plus active tube phase splitter) against the transformer-balanced alternative retained under D-004. Evaluate feedback and no-global-feedback variants where technically credible. Compare dedicated RCA tube buffering against shared-stage derivation. For each candidate, assess gain, differential/per-leg swing, current, headroom, THD at the approved frequencies and bandwidth, noise, output impedance, balance/CMRR, capacitive-load stability, power dissipation, tube count, heater/B+ demand, serviceability and compatibility with representative power-amplifier loads. Do not select tube types or operating points before datasheet-based calculations.

**Safety and reliability:** Tube-only audio output stages do not reduce the project's hazardous B+ risk. Include stored energy, heater-to-cathode limits, insulation, thermal design, startup/shutdown muting and single-fault behavior. Any global feedback loop requires stability analysis over load and component/tube variation; feedback must not conceal unsafe or unstable fault behavior.

**Approval evidence:** User's answers in the project conversation dated 2026-11-29: “tube only output”; RCA topology delegated to engineering judgment; “Y” to differential XLR measurement between pins 2 and 3; outputs must suit tube or solid-state power amplifiers; “Y” to permitting global negative feedback.

**Affected files:** `docs/MASTER_PROMPT.md`, `docs/REQUIREMENTS.md`, `project/DECISIONS.md` and `project/STATUS.md`.

**Verification performed:** Repository files were fetched from the current default branch before editing. The clarification is recorded as constraints and open engineering work only. No circuit calculation, simulation, measurement, topology selection or safety review is claimed. G0 and G4 remain open.


## D-021 — Approval of consolidated requirements baseline and G0 closure

**Recorded:** 2026-11-29 (Europe/Vilnius; exact approval time not recorded)
**Status:** Approved by user

**Decision statement:** The user explicitly approves `docs/FINAL_REQUIREMENTS.md` revision 0.4 as the project requirements baseline. This approval closes G0 — Requirements closure — based on the completed consistency review and the controlled requirements/measurement definitions.

**Context and affected requirements:** The complete consolidated baseline in `docs/FINAL_REQUIREMENTS.md`, including SYS-001/002, IN-001 through IN-007, CTRL-001 through CTRL-003, IND-001, OUT-001 through OUT-010, PERF-001 through PERF-015, PH-001 through PH-005, PSU-001/002, SAFE-001 through SAFE-004, EMC-001, SIM-001 and DATA-001, with statuses and later-gate assignments as recorded in the approved baseline.

**Options considered:** Approve revision 0.4 as the controlled baseline; defer approval; request further baseline changes. The user selected approval.

**Rationale and evidence:** G0 consistency review was completed and the controlled documents were reconciled before the user's approval. The user's explicit message states: “I approve docs/FINAL_REQUIREMENTS.md revision 0.4 as the project requirements baseline.” This is governance approval; it is not evidence that any circuit has been designed, calculated, simulated, measured, safety-reviewed or built.

**Assumptions, limitations and unresolved items:** All open implementation choices, proposals, and later-gate dependencies remain open exactly as identified in revision 0.4. Approval does not select a circuit topology, component, tube operating point, power-supply implementation, safety jurisdiction or construction method, and does not relax any requirement.

**Implications:** G0 is closed. G1 system architecture work is authorized to proceed under the approved baseline. Subsequent gates remain subject to their own exit evidence and explicit approvals where required. No safety-critical design freeze or construction authorization is implied.

**Affected files:** `project/DECISIONS.md`, `project/STATUS.md`, and `docs/FINAL_REQUIREMENTS.md` (status/change-history metadata only; baseline technical requirements unchanged).

**Verification performed:** The current repository versions of the governing project documents were fetched before recording this approval. Post-update fetch verification is required. No circuit calculation, simulation, physical measurement or safety review is claimed.

**Approval evidence:** User message in this project conversation dated 2026-11-29 explicitly approving `docs/FINAL_REQUIREMENTS.md` revision 0.4 as the project requirements baseline.

**Supersedes:** None.


## D-022 — Conservative XLR output-impedance design target

**Recorded:** 2026-11-30T10:50:31+02:00 (Europe/Vilnius)  
**Status:** Engineering-selected working target under user's delegated engineering authority; verification open

**Decision statement:** Carry an XLR design target of no more than 60 Ω per driven leg and no more than 120 Ω differential from 20 Hz to 20 kHz. This deliberately satisfies either plausible interpretation of PERF-007 (per-leg or differential) with margin. PERF-007 itself remains unchanged at ≤150 Ω.

**Context and affected requirements:** OUT-002, OUT-006, OUT-007, OUT-009, OUT-010 and PERF-007.

**Options considered:** Design only to ≤150 Ω differential; design only to ≤150 Ω per leg; or adopt a stricter paired target. The stricter paired target is selected for development because the requirement's measurement convention remains unspecified and the stricter target avoids relying on that ambiguity.

**Technical rationale and evidence:** Existing preliminary active-ECC88 analysis estimates approximately 177–180 Ω differential open-loop, approximately 88.5–90 Ω per leg under ideal symmetry. Using the scalar screening relation Zout,CL ≈ Zout,OL/(1+T), reducing 90 Ω to 60 Ω requires T ≥0.50. This is a screening calculation only; the actual differential/common-mode feedback system requires multi-loop AC and stability analysis.

**Assumptions and limitations:** Symmetrical legs; preliminary small-signal output-impedance estimate; no validated tube model, physical tail source, output parasitics, feedback schematic, LTspice analysis or physical measurement. The 60 Ω/120 Ω targets are design targets, not verified performance.

**Implications:** Carry the active ECC88 differential tube stage with two tube cathode-follower legs as the leading XLR candidate and design feedback toward the conservative target. Retain the LL1970 transformer option as a fallback comparison until full low-frequency, THD, impedance and stability evidence is available. Report per-leg, differential and common-mode impedances separately.

**Approval / delegation evidence:** User's instruction in this project conversation on 2026-11-30: “Make decisions yourself to reach the final requirements.” This is a delegated engineering selection for continued design work, not user approval of a completed schematic, safety review or phase gate.

**Affected files:** `docs/G1_XLR_OUTPUT_IMPEDANCE_CONSERVATIVE_TARGET_SCREEN_REV0_1.md`, `docs/G1_XLR_DIFFERENTIAL_DRIVER_CALCULATIONS_REV0_1.md`, `project/STATUS.md`, `README.md`.

**Verification performed:** The new calculation note, decision entry, README index and STATUS entry were fetched again from the default branch and checked for the recorded content. No simulation, measurement or safety review occurred.


## D-023 — Do not carry the present ECC83S line stage as the final design baseline

**Recorded:** 2026-11-30T10:52:03+02:00 (Europe/Vilnius)  
**Status:** Engineering rejection of this candidate as the baseline; redesign required

**Decision statement:** The present unbypassed ECC83S common-cathode gain stage followed by an ECC83S cathode follower, at the documented 250 V / 47 kΩ / 2.26 kΩ / 40.2 kΩ candidate values and without a feedback loop enclosing the gain stage, shall not be carried forward as the final line-stage baseline. Preserve it as a comparison/reference candidate only. Develop a lower-distortion tube-only line-stage architecture with explicit feedback boundaries and verify it against the connector-level requirements.

**Context and affected requirements:** SYS-002, PERF-001 through PERF-007, PERF-011, OUT-007 and SIM-001.

**Options considered:** Retain the current candidate unchanged; retain it only as a reference; or attempt to recover its upstream distortion using downstream-only feedback. The candidate is retained only as a reference. Downstream-only feedback is not assumed to cancel distortion generated upstream of its loop.

**Technical rationale and evidence:** The analytical quasi-static JJ ECC83S Koren calculation reports 0.09885% H2–H10 THD at 1.000 V RMS internal follower output into the proposed 1 MΩ output-stage input load, approximately 9.9 times the PERF-002 numerical limit of 0.01%. At 5.000 V RMS internal output it reports 0.50165%, approximately five times the PERF-005 limit of 0.1%. A separate representative 2.1 V RMS LINE / maximum-volume / maximum-boost case predicts approximately 13.1–13.25 V RMS internal follower output and 1.42–1.47% THD. These are model-derived internal-node estimates, not connector-level test results. The JJ ECC83S Koren model has not been validated against manufacturer curves over the signal trajectory, so the results are a strong design warning rather than a definitive measured failure.

**Assumptions and limitations:** The rejection applies to the present circuit and operating-point candidate without an enclosing feedback loop; it does not reject the ECC83S tube type in every possible circuit. Model validation, exact tone network, output-stage input impedance, complete feedback topology and connector-level simulation remain outstanding.

**Implications:** Redesign the common line/tone gain/recovery stage around a lower-distortion tube topology and a fully defined feedback boundary. Preserve the approved 6–12 dB connector-to-connector gain requirement and all THD limits. Recalculate gain distribution, noise, headroom, tone-network loading, output-stage drive and B+ / heater budgets after the replacement candidate is specified.

**Approval / delegation evidence:** User's instruction on 2026-11-30: “Make decisions yourself to reach the final requirements.” This is an engineering rejection of a candidate under delegated authority, not a change to any user-approved requirement or a phase-gate approval.

**Affected files:** `project/DECISIONS.md`, `project/STATUS.md`, and the evidence report `docs/G1_ECC83S_LINE_STAGE_GAIN_AND_TONE_EXTREMA_SCREEN_REV0_1.md`.

**Verification performed:** The supporting calculation report and current governing documents were fetched from the repository before recording this decision. The decision and status updates require post-write fetch verification. No SPICE simulation, physical measurement or safety review occurred.


## D-024 — Carry the ECC99 single-ended cathode follower as the preferred RCA output candidate

**Recorded:** 2026-11-30T10:56:22+02:00 (Europe/Vilnius)  
**Status:** Engineering-selected candidate under delegated authority; complete circuit and verification open

**Decision statement:** Carry one JJ ECC99 per channel, one triode section per channel, as the dedicated RCA cathode-follower output stage. Working point: B+=250 V, Rk=5.6 kΩ, grid reference=+96 V, nominal Ia≈17.85 mA, Vk≈99.94 V, and 220 µF output coupling into the defined 10 kΩ acceptance load. Keep the second triode section's disposition explicitly open until the complete schematic is drawn.

**Context and affected requirements:** OUT-001, OUT-003, OUT-004, OUT-006, OUT-007, OUT-008, PERF-001…005, PERF-007, PERF-011.

**Options considered:** Dedicated ECC99 follower; E88CC follower; shared output-stage derivation; paralleling both ECC99 sections. ECC99 is selected for further work because its JJ typical point provides a relatively high gm/current driver, its model agrees closely with the JJ typical-point gm/rp values, and the single-section candidate avoids doubling the B+ current by paralleling both sections. A dedicated stage preserves the separate-output architecture preference.

**Technical rationale and evidence:** Quasi-static Koren calculation at 1 kHz and 10 kΩ gives 0.00858% H2–H10 THD at 1 V RMS and 0.04315% at 5 V RMS. Model-derived small-signal stage output resistance is about 97.4 Ω; with 220 µF output coupling the first-order magnitude at 20 Hz is about 103.9 Ω. The Q-point is approximately 17.85 mA, 150.06 V anode-to-cathode, 2.678 W plate dissipation. The model's gm=9.66 mA/V and rp=2.345 kΩ are close to JJ's 9.5 mA/V and 2.3 kΩ typical values. These are analytical estimates, not connector-level system compliance evidence.

**Assumptions and limitations:** Ideal 1 kHz coupling-capacitor short; 10 kΩ load; Koren model with no tube spread, noise, ageing, capacitance effects, grid current or parasitics in the nonlinear calculation. The 1 V THD estimate has narrow margin to PERF-002. Heater reference, unused triode termination, DC fault protection, feedback boundary and thermal/single-fault analysis remain open.

**Implications:** Stereo B+ current for this stage is approximately 35.7 mA; heater demand is 1.60 A at 6.3 V (10.08 VA). A 220 µF output capacitor and fail-safe post-capacitor mute/DC monitor must be included in the eventual safety design. Preserve the 10 kΩ acceptance load; do not assume it is the only possible real-world load.

**Approval / delegation evidence:** User instructed on 2026-11-30: “Make decisions yourself to reach the final requirements.” This is a working engineering selection, not approval of a complete schematic, safety review or phase gate.

**Affected files:** `docs/G4_OUTPUT_STAGE_COMPARISON.md`, `docs/G4_RCA_ECC99_CATHODE_FOLLOWER_SCREEN_REV0_1.md`, `analysis/rca/ecc99_cathode_follower_screen.py`, `README.md`, `project/STATUS.md`.

**Verification performed:** The analytical equations were evaluated with Python/NumPy/SciPy; the committed reproduction script, report and repository records were fetched again and content-checked. The committed script itself has not been separately executed from a checkout. No SPICE simulation, physical measurement or safety review occurred.


## D-025 — Prefer a parallel-section ECC99 RCA cathode follower

**Recorded:** 2026-11-30T10:58:39+02:00 (Europe/Vilnius)  
**Status:** Engineering-selected candidate under delegated authority; verification open  
**Supersedes:** D-024 as the preferred RCA working candidate; D-024 remains historical

**Decision statement:** Carry one JJ ECC99 per channel with both triode sections paralleled for the dedicated RCA cathode-follower output stage. Each section uses a 22 Ω cathode ballast resistor into the common output node; the node returns through 2.8 kΩ. Working point: B+=250 V, grid reference≈+96.41 V, approximately17.85 mA per triode, common output node≈99.94 V, and 220 µF output coupling.

**Context and affected requirements:** OUT-001, OUT-003, OUT-004, OUT-006, OUT-007, OUT-008, PERF-001…005, PERF-007 and PERF-011.

**Options considered:** Single ECC99 triode per channel (D-024); parallel both sections without ballast; parallel both sections with 22 Ω individual cathode ballast. The ballasted parallel candidate is preferred for further development because the analytical model predicts improved THD margin and lower output impedance without adding a tube or heater load. Ballast adequacy and section mismatch still require validation.

**Technical rationale and evidence:** Quasi-static Koren calculation at 1 kHz, 10 kΩ load, 8192 phases predicts 0.00621% H2–H10 THD at 1 V RMS and 0.03116% at 5 V RMS. Small-signal estimate including 220 µF coupling is approximately69.43 Ω at20 Hz. Per-triode plate dissipation is approximately2.671 W at Q and peaks at2.775 W in the modelled 5 V case. Stereo B+ current is approximately71.38 mA; heater demand remains1.60 A /10.08 VA. These are analytical estimates, not simulation, measurement or connector-level system compliance.

**Assumptions and limitations:** Identical ECC99 sections, ideal coupling capacitor at1kHz, 10kΩ load, third-party Koren model, no section mismatch/aging/noise/parasitics in the nonlinear result. The output cap must be rated for the worst-case B+ single-fault envelope. Heater reference, output DC fault protection, mute, thermal derating and single-fault analysis remain open.

**Approval / delegation evidence:** User instructed on2026-11-30: “Make decisions yourself to reach the final requirements.” This is a working engineering selection, not approval of a complete schematic, safety review or phase gate.

**Affected files:** `docs/G4_RCA_ECC99_PARALLEL_CATHODE_FOLLOWER_SCREEN_REV0_1.md`, `analysis/rca/ecc99_parallel_cathode_follower_screen.py`, `docs/G4_OUTPUT_STAGE_COMPARISON.md`, `README.md`, `project/STATUS.md`.

**Verification performed:** Analytical equations were evaluated with Python/NumPy/SciPy; the committed reproduction script and repository records are to be fetched and content-checked. No SPICE simulation, physical measurement or safety review occurred.


## D-026 — Select a two-stage ECC83S global-feedback line-stage candidate for further development

**Recorded:** 2026-11-30T18:24:18+02:00 (Europe/Vilnius)  
**Amended:** 2026-11-30T18:53:47+02:00 (MNA input-admittance reference-plane correction and current artifact links)  
**Status:** Engineering-selected candidate under user's delegated authority; circuit verification and G1/G3 closure open

**Decision statement:** Carry a tube-only line/tone recovery candidate comprising two cascaded ECC83S common-cathode gain stages followed by an ECC83S cathode follower, with global negative feedback from the AC-coupled output to the first gain-stage cathode. The two gain stages and follower are enclosed by the feedback loop. This replaces the D-023-rejected one-gain-stage/follower candidate as the preferred line-stage working architecture; D-023 remains historically correct for the rejected circuit.

**Provisional values:** Both gain triodes use 250 V B+, 68 kΩ plate resistors and 2.26 kΩ unbypassed cathode resistors. The follower uses 250 V B+, +80 V grid DC reference and 40.2 kΩ cathode resistor. The global feedback path uses 30.0 kΩ and a provisional 22 µF series coupling capacitor. Carry a 22 pF local Miller-compensation capacitor across the second-stage grid and plate. Interstage coupling is provisionally 0.47 µF, and output coupling provisionally 220 µF. The calculation load at the output-stage input is 100 kΩ. These are candidate values, not a released schematic or component approval.

**Context and affected requirements:** SYS-002, PERF-001 through PERF-007, PERF-011, OUT-006, OUT-007 and SIM-001. The approved 6–12 dB gain range and all numeric performance requirements remain unchanged.

**Options considered:** Retain the D-023-rejected single ECC83S gain stage plus follower; use two ECC83S gain stages with an ECC88 follower; or use two ECC83S gain stages and an ECC83S follower inside global feedback. The latter is selected for further work because its modelled 1 kHz distortion is lower than the earlier unfeedbacked candidate, it meets the provisional gain allocation, and its B+ current is approximately 20 mA stereo lower than the ECC88-follower alternative while retaining the same nominal 7.56 VA line-stage heater load.

**Technical rationale and analytical evidence:** The third-party JJ-ECC83S Koren model was solved quasi-statically. Each gain triode is estimated at 0.77408 mA, 1.749 V cathode, 197.36 V plate and 0.151 W plate dissipation. Each follower is estimated at 2.00907 mA, 80.765 V cathode and 0.340 W plate dissipation. At 1 kHz with 30.0 kΩ feedback and 100 kΩ output-stage input load, the calculated active gain is 13.558 V/V (+22.644 dB). The first-stage plate gain with feedback is −0.771 V/V, giving a first-order Miller input-capacitance estimate of approximately 4.61 pF using Cgk=1.6 pF and Cga=1.7 pF.

A 512-phase quasi-static calculation gives line-stage H2–H10 THD of 0.002390% at 1.073 V RMS line-stage output and 0.012093% at 5.365 V RMS. A 1024-phase repeat gives 0.002390025% and 0.012093002%, confirming phase-sampling convergence to the displayed precision. Combining these separate line-stage results with D-025's separate ECC99-stage model results by conservative THD-magnitude addition gives 0.008600% at 1 V RMS connector output and 0.043253% at 5 V RMS connector output. This is a separate-model bound, not a cascaded system simulation or compliance result.

**Gain and power implications:** With the provisional 6.02 dB T-pad loss, 6.00 dB passive-tone flat loss / matched DIRECT reference pad and D-025 RCA transfer of −0.612 dB, the ideal-source quasi-static net gain allocation is +10.012 dB. The small-signal MNA gives +9.954 dB nominal and +9.885 dB stress with the explicit source/grid-stopper cases. For mode matching, carry −0.612 dB as the D-022 XLR closed-loop output-transfer target; its feedback network is not yet designed. The line-stage stereo B+ current is approximately 7.114 mA at the provisional 250 V domain, with 7.56 VA heater load. Conditional system totals including this candidate are 203.404–222.904 mA across 250 V / 180 V domains, 43.374–46.891 W nominal B+ DC load, and 40.32 VA audio/indicator heater load. These exclude PSU losses, winding RMS-current waveform, startup, tolerance, tube variation and thermal margins; the rectifier and transformer remain G5 work.

**Assumptions and limitations:** The model is third-party Koren data and has not been validated against JJ curves throughout the actual operating trajectories. The nonlinear quasi-static calculation treats coupling and feedback capacitors as AC shorts at 1 kHz and omits tube capacitances in the waveform solution, noise, grid current, tube spread, ageing, mismatch, heater effects and parasitics. A separate small-signal MNA screen with the 22 pF stage-2 grid-to-plate compensation estimates 85.80° / 72.29° phase margin and 29.24 / 22.26 dB gain margin in nominal/stress cases, with 10 Hz–50 kHz line-stage response of 0 to −0.368 / −0.155 dB. This is not SPICE or physical stability verification. The MNA and THD models do not establish complete-system response, THD at 20 Hz / 20 kHz, noise, crosstalk, channel balance, overload recovery or compliance.

**Safety and reliability:** The candidate retains hazardous 250 V B+. Heater-to-cathode stress, startup/shutdown, unused-triode termination, feedback-capacitor open/short behavior, coupling-capacitor faults, mute behavior, thermal derating and single-fault response remain open. No safety review or construction authorization is implied.

**Approval / delegation evidence:** User's instruction in this project conversation: “Make decisions yourself to reach the final requirements.” This is an engineering-selected working candidate under delegated authority, not user approval of a complete circuit, safety review or G1/G3 gate closure.

**Affected files:** `docs/G1_ECC83S_GLOBAL_FEEDBACK_LINE_STAGE_CANDIDATE_REV0_4.md`, `docs/G1_ECC83S_GLOBAL_FEEDBACK_AC_MNA_REV0_3.md`, `analysis/line_stage/ecc83_global_feedback_line_stage_screen.py`, `analysis/line_stage/ecc83_global_feedback_ac_mna.py`, `docs/G1_SYSTEM_ARCHITECTURE.md`, `docs/G1_INTEGRATED_LINE_STAGE_AND_POWER_RECONCILIATION.md`, `docs/G1_SOURCE_AND_GAIN_BUDGET.md`, `docs/G3_PASSIVE_TONE_CONTROL_ANALYSIS.md`, `docs/G1_REMAINING_WORK_REVIEW.md`, `project/STATUS.md`, `README.md`.

**Verification performed:** The nonlinear analytical model was evaluated in Python/NumPy/SciPy at 512 and 1024 phase samples. The small-signal MNA was evaluated interactively in Python/NumPy/SciPy; its return-ratio determinant identity was cross-checked to below 2e−10 residual. The reports and scripts were created and fetched from the repository for content inspection; the committed scripts were not separately executed from a checkout in this runtime. No LTspice/SPICE simulation, physical measurement or qualified safety review occurred.

**Supersedes:** D-023 remains in force for the rejected original single-gain-stage/follower circuit. D-026 selects a different candidate; it does not alter the requirements baseline or close G1/G3.


## D-027 — User approval of G1 system architecture baseline

**Recorded:** 2026-11-30T21:08:18+02:00 (Europe/Vilnius)  
**Status:** User-approved G1 architecture baseline; detailed implementation and downstream gates remain open  
**Approving authority:** User, explicit approval in project conversation on 2026-11-30: “approve”

**Decision statement:** The user explicitly approves `docs/G1_ARCHITECTURE_DECISION_PACKAGE.md` revision 0.1 as the G1 system-level architecture baseline. Approval covers the six material architecture statements in Section 8: (1) dedicated preamplifier PSU, separate from any power-amplifier supply, with internally segregated PHONO, line/output, indicator and low-voltage/digital domains; (2) dedicated RCA and true-balanced XLR output stages, selectable so only the selected mode is connected; (3) D-022/D-025/D-026 retained as working line/RCA/XLR candidate blocks for downstream engineering, not frozen circuits; (4) common stereo volume and physical passive-tone DIRECT behavior, while T-pad, buffer and reference-pad implementations remain proposals; (5) approximately +10 dB net connector-to-connector line-gain design target within PERF-011, subject to complete loaded analysis; and (6) 10 kΩ remains the mandatory performance-test load, without silently defining it as the minimum normal operating load.

**Scope and exclusions:** This approval passes G1's system-architecture gate only. It does not amend the approved requirements baseline, approve detailed component values or complete circuit schematics, freeze candidate circuits, select transformer/rectifier/heater implementation, approve construction, or pass G2–G8. All limitations and unresolved items in the approved package remain in force. In particular, tone-network synthesis, XLR feedback/impedance and load envelope, PSU sizing, heater partition, safety/EMC review, integrated simulation and physical verification remain assigned to their downstream gates.

**Evidence:** The approved package revision 0.1 and its six explicit review statements in Section 8. The user's approval was unambiguous in direct response to the request to approve that package.

**Affected files:** `docs/G1_ARCHITECTURE_DECISION_PACKAGE.md`, `project/DECISIONS.md`, `project/STATUS.md`.


## D-028 — LL1941 1:16 MC step-up transformer working-candidate recommendation

**Recorded:** 2026-12-02  
**Status:** Proposed engineering selection; user approval pending  
**Decision owner:** Engineering assistant under the user's delegated instruction to make engineering choices; this record is not user approval.

**Recommendation:** Carry the Lundahl LL1941 in its 1:16 series-primary / series-secondary connection as the MC step-up-transformer working candidate. Carry the corrected 100 Ω E96 secondary network as the common nominal-load candidate for the Denon DL-103 and Ortofon Quintet Red. Retain 500 Ω only as an optional loading case for further review; do not use the 40 Ω setting with the DL-103. Do not carry 1:32 as the default implementation.

**Context and affected requirements:** IN-003, PH-003, PH-004 and the G2 PHONO gate. PH-003's selectable-load range remains proposed; this recommendation does not approve the load range or resistor values.

**Technical rationale and evidence:**
- The LL1941 manufacturer datasheet (R101123) documents 1:16 and 1:32 connections, winding resistances and a 1:16 response condition of 10 Hz–100 kHz ±1 dB with a 10 Ω source and open secondaries. This is the more traceable low-frequency basis; it is not proof of loaded response in this preamplifier.
- The SUT-versus-active comparison is recorded in `docs/G2_MC_TOPOLOGY_COMPARISON.md`. The LL1941 SUT path has been carried through the candidate MM/RIAA chain, corrected E96 load model, partial-noise estimate and 1 kHz overload/cascade screens.
- The corrected complete-interface model gives approximately 104.571 − j1.364 Ω cartridge-referred load at 1 kHz for 1:16 with the 59 kΩ ∥ 49.3 kΩ network. The 49.3 kΩ connector resistor, together with the coupled 1 MΩ grid return, gives approximately 47 kΩ effective MM termination at 1 kHz. This is nominal calculation, not measured loading.
- The 1:16 / 100 Ω DL-103 case requires 0.463302 H primary-referred magnetizing inductance in the current 20 Hz / 1 dB incremental-loss model. At the hypothetical 0.363 H scenario, the corrected model predicts −1.528 dB incremental loss for this case. The 0.363 H scenario is an inference from a different manufacturer test condition, not a measured LL1941 value; therefore DL-103 loaded low-frequency performance remains unverified.
- The 1:32 connection adds approximately 6.02 dB ideal voltage gain and materially increases downstream stress. The current 1:32 Quintet Red 5× cases exceed the demonstrated D-026 solver range. These are analytical warnings, not physical failure findings.
- The corrected partial-noise screen (using the 49.3 kΩ physical input resistor and 1 MΩ grid-return branch) shows a modest S/N improvement at 500 Ω over 100 Ω, while the 500 Ω setting raises signal and overload demand. The 100 Ω setting is therefore the preferred common compromise, not a proven global optimum.

**Assumptions and limitations:** Cartridge impedances are resistive proxies; the 5× cartridge-output stress factor is not an approved groove-velocity limit. Tube models are third-party Koren fits with material E88CC mismatch. Noise estimates cover only the stated partial 200 Hz–20 kHz band. No physical LL1941 measurement, SPICE simulation, hardware overload/noise test or safety review has been performed.

**Required follow-on:** Complete the final MC input/grounding and selectable-load implementation against the manufacturer's connection drawing; close the PH-003 load definition; obtain loaded-response evidence for the actual LL1941 specimen; complete full-band phono/line overload and noise analyses. G2 remains OPEN until its required evidence and explicit approval are present.

**Affected evidence:** `docs/G2_MC_TOPOLOGY_COMPARISON.md`, `docs/G2_LL1941_RATIO_SELECTION_ENGINEERING_RECOMMENDATION_REV0_1.md`, `docs/G2_LL1941_COMPLETE_MM_INTERFACE_LOAD_RECONCILIATION_REV0_1.md`, `docs/G2_LL1941_LOADED_LM_REQUIREMENT_REV0_1.md`, `docs/G2_LL1941_E96_SELECTABLE_LOAD_PARTIAL_NOISE_REV0_1.md`, `docs/G2_MM_FULL_CHAIN_SELECTABLE_LOAD_1KHZ_SCREEN_REV0_1.md`, and `docs/G2_G3_G4_MC_PHONO_FULL_CASCADE_SCREEN_REV0_1.md`.

**Supersedes:** No prior approved decision. D-009's original comparison task is complete; its approval state remains open.


## D-029 — Power supply: GZ34S, regulated rails, +30 V heater elevation

**Recorded:** 2026-12-05  
**Status:** Engineering-selected under the user's delegated authority; analytical only, no safety review

**Decision:** GZ34S capacitor-input rectifier (2×300 V AC); C1 47 µF, R1 150 Ω, C2 470 µF; series-pass MOSFET regulators at 250 V and 180 V; 1 kΩ/470 µF island decoupling; regulated DC heaters for the phono domain and AC heaters elsewhere, all referenced +30 V; 33 kΩ bleeders.  
**Evidence:** `docs/G5_POWER_SUPPLY_DESIGN_v1.0.md`, `analysis/power/psu_design_v1_0.py`.  
**Supersedes:** the open EZ81/GZ34S and AC/DC heater choices in the G5 comparison notes.
