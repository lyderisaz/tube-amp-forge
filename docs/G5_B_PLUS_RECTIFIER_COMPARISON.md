# G5 B+ Rectifier and Power-Domain Comparison

**Revision:** 0.9  
**Status:** Preliminary component screening; no rectifier or PSU topology approved  
**Gate:** G5 power supply (preliminary analysis)  
**Date:** 2026-11-30T18:27:22+02:00 (revision 0.9)

## 1. Objective and affected requirements

Screen practical vacuum-tube rectifier candidates for the mandatory tube-rectified B+ supply, and compare a shared rectifier with separately filtered phono/line/output/indicator branches against dedicated phono rectification.

Affected requirements: PSU-001/002, PH-005, EMC-001, SAFE-001/002/003, IND-001 and SYS-002.

## 2. Confirmed requirements and open inputs

### Confirmed
- B+ shall use a vacuum-tube rectifier (PSU-001).
- A separate filtered phono supply branch is required (PH-005).
- Heater supply topology, rectifier type, B+ rail values and transformer size remain open.
- Two 6E5 indicators add 0.60 A at 6.3 V heater load and a material target-current load.
- The active audio tube complement and operating points are not yet selected.

### Important limitation

A rectifier cannot be selected by its headline maximum DC current alone. The transformer secondary voltage, capacitor/choke input topology, first reservoir capacitance, effective series resistance per anode, mains frequency, load current, startup, regulation and temperature all determine whether a datasheet operating point is valid.

## 3. Manufacturer rectifier candidates

The following data are from current JJ Electronic datasheets. The table shows representative capacitor-input operating points, not universal maximums.

| Rectifier | Heater | Capacitor-input operating examples | Main implications |
|---|---:|---|---|
| 5Y3S | 5 V, 2.0 A (10 VA) | 2×350 V AC, 20 µF, 50 Ω, 125 mA DC, 360 V DC; 2×500 V, 10 µF, 140 Ω, 84 mA, 560 V DC | Directly heated; relatively modest current; higher heater VA and significant voltage drop; data example uses smaller reservoir capacitance |
| EZ81 / 6CA4 | 6.3 V, 1.0 A (6.3 VA) | 2×250 V AC, 2×150 Ω, 50 µF, 160 mA DC, 245 V DC; 2×350 V, 2×230 Ω, 50 µF, 150 mA, 352 V DC; 2×450 V, 2×310 Ω, 50 µF, 100 mA, 497 V DC | Indirectly heated; useful current capability for a preamp; 6.3 V heater rail; first-cap limit 50 µF |
| GZ34S / 5AR4 | 5 V, 1.9 A (9.5 VA) | 2×300 V AC, 2×75 Ω, 60 µF, 250 mA DC, 330 V DC; 2×400 V, 2×125 Ω, 60 µF, 250 mA, 430 V DC; 2×500 V, 2×175 Ω, 60 µF, 200 mA, 560 V DC | Indirectly heated; high current capacity; 5 V heater winding; 60 µF maximum reservoir capacitor in datasheet |
 
The JJ datasheets also show choke-input examples:
- 5Y3S: 10 H at 2×350 V gives 150 mA DC and 245 V DC.
- EZ81: 10 H at 2×250/350/450 V gives 180/180/150 mA DC and 199/288/378 V DC.
- GZ34S: 10 H at 2×300/400/500/550 V gives 250/250/250/225 mA DC and 250/330/420/465 V DC.

These are operating examples with specific transformer and filter conditions. Do not interpolate them into a design without the manufacturer's full rating charts and the actual circuit.

## 4. Preliminary comparison

### 5Y3S

**Advantages**
- Lower DC output current can be suitable for a genuinely low-current preamplifier.
- Directly heated rectifier.
- May provide a lower B+ under appropriate transformer/filter conditions.

**Disadvantages**
- The 5 V / 2 A heater consumes 10 VA.
- The JJ capacitor-input examples are limited to 125 mA at 2×350 V / 20 µF and 84 mA at 2×500 V / 10 µF.
- Directly heated construction means startup and B+ rise behavior must be assessed carefully.
- Not a leading choice until total B+ load and B+ voltage are known.

### EZ81 / 6CA4

**Advantages**
- 6.3 V / 1 A heater, which may simplify the heater transformer arrangement.
- JJ specifies 150–160 mA DC in capacitor-input examples with a 50 µF reservoir and 150–230 Ω effective resistance per anode.
- Indirectly heated, which can provide a useful B+ warm-up delay.
- Datasheet example at 2×250 V AC produces 245 V DC at 160 mA, close to a plausible preamplifier B+ rail.

**Disadvantages**
- 50 µF maximum reservoir capacitance; the actual first capacitor and effective resistance must obey the datasheet.
- The heater adds 1 A to the 6.3 V heater winding.
- It may be insufficient if the final tube complement/output stages demand more than its valid operating envelope.

**Preliminary status:** Leading candidate for detailed sizing if the eventual total B+ load and transformer conditions fit the JJ datasheet.

### GZ34S / 5AR4

**Advantages**
- Higher current capability, with 250 mA capacitor-input examples at 2×300/400 V AC.
- Indirectly heated.
- 60 µF maximum reservoir capacitor in the JJ datasheet.
- More headroom for a higher-current tube complement.

**Disadvantages**
- Requires a separate 5 V / 1.9 A heater winding (9.5 VA).
- Can be unnecessarily large for a modest-current preamplifier.
- Higher secondary voltage and lower rectifier drop can result in excessive B+ if the transformer is not designed for the actual load.
- Its startup and no-load B+ behavior still require analysis.

**Preliminary status:** Keep as the higher-current alternative if the final audio/output tube complement pushes the EZ81 outside its valid design envelope.

## 5. B+ power-domain architecture

### Option A — One tube rectifier, separate downstream filtered branches

One mandatory tube rectifier feeds a main reservoir/filter network. Separate downstream branches feed:
- phono stages (low-noise, dedicated filtering);
- line and tone stages;
- RCA output stage;
- XLR output stage;
- 6E5 target/plate supplies;
- any auxiliary tube circuits.

**Advantages**
- One rectifier and one HV secondary.
- Lower cost, size and heater burden.
- Separate RC/LC filtering and star/branch returns can reduce coupling without multiple rectifiers.

**Disadvantages**
- All branches share transformer and rectifier source impedance.
- Current transients from output stages can modulate the common reservoir.
- The phono branch needs adequate rejection and return-path isolation.

### Option B — Dedicated phono transformer and tube rectifier

A separate transformer/rectifier supplies the phono stages, while the main tube rectifier supplies the rest of the preamplifier.

**Advantages**
- Stronger supply-domain separation and reduced shared impedance between phono and high-current stages.
- Phono B+ can be optimized independently for voltage, ripple and startup.
- May improve hum/noise margin in a very sensitive MC/MM input.

**Disadvantages**
- Additional transformer, rectifier tube, heater winding, reservoir/filter components, cost, size and magnetic field sources.
- More complex PE/chassis/grounding and single-fault analysis.
- A separate transformer can worsen magnetic coupling if placed poorly.
- The benefit must be demonstrated by noise/hum analysis and measurement, not assumed.

### Preliminary recommendation

Start with **one tube rectifier and independently filtered/decoupled downstream branches**, including a dedicated phono branch and a separately decoupled indicator branch. Evaluate a separate phono transformer/rectifier only if calculated ripple rejection, shared-source impedance or measured hum/noise cannot meet the phono target with the shared source.

This is an engineering starting point, not an approved PSU decision.

## 6. 6E5 indicator load integration

The dual 6E5 heater load is 0.60 A at 6.3 V (3.78 VA). The target-current data vary by RCA revision:
- 1944 RCA sheet: 0.8 mA at 125 V and 2 mA at 250 V.
- RCA RC-17 (1954): 3 mA at 200 V and 4 mA at 250 V.
- Earlier RCA/Cunningham data: approximately 4.5 mA per tube at 100/200/250 V.

Use 4.5 mA per tube as the preliminary conservative typical planning value until the actual 6E5 manufacturer/revision is selected. At 250 V, the two targets plus triode plate currents require approximately 9.38–9.48 mA total, about 2.35–2.37 W DC. This is not a guaranteed maximum. The actual target voltage, current, plate resistor dissipation and heater-cathode limit must be checked against the selected tube datasheet.

## 7. Transformer and filter sizing method

The transformer must be selected only after the actual circuit load is known. Required steps:
1. Sum B+ current by stage at the chosen operating points, including both 6E5 targets and triode plates.
2. Select the rectifier and input-filter topology.
3. Choose transformer secondary RMS voltage to achieve the required loaded B+ after rectifier drop and filter losses.
4. Calculate the effective series resistance per anode, including transformer winding resistance and any external resistor, against the rectifier datasheet.
5. Check reservoir capacitance against the rectifier maximum and calculate charging-pulse current, transformer RMS current and capacitor ripple current.
6. Calculate B+ ripple and branch attenuation at 100/120 Hz and harmonics, using the actual mains frequency.
7. Check no-load/high-mains B+, low-mains/maximum-load B+, regulation, warm-up, startup overshoot and discharge behavior.
8. Size transformer VA using actual winding RMS currents and temperature-rise ratings. Do not equate DC load current to secondary RMS current.
9. Check rectifier heater winding and all audio-tube/6E5 heater windings, including heater voltage under load and startup.
10. Check fusing, inrush, thermal behavior, stored energy, bleeders and fault cases.

## 8. Safety and reliability

- B+ can be lethal and capacitors can retain dangerous energy after power-off. A bleeder resistor is not proof of discharge.
- Require a qualified person, appropriately rated instruments, a defined discharge procedure and voltage verification before any service.
- Rectifier tube/socket, transformer secondary, reservoir capacitor and filter components must be rated for worst-case no-load and fault voltages.
- The rectifier must not be operated outside the manufacturer's reservoir-capacitance, peak-current, PIV, series-resistance or thermal limits.
- Protective earth must be bonded to chassis; never disconnect PE to cure hum.
- Single-fault analysis must include open/shorted filter capacitors, rectifier arcing, failed bleeder, failed series resistor, heater-to-cathode fault and transformer insulation failure.

## 9. Preliminary recommendation and unresolved decisions

- If the 6E5 target rail is supplied by a passive branch and the final XLR driver current is near the lower end of its 5–13 mA/triode envelope, the **JJ EZ81** may remain a lower-heater-burden candidate, but it is not the conservative choice.
- Carry the **JJ GZ34S** as the leading rectifier candidate for the revised 120–160 mA base B+ load. If the optional 0D3/VR150 branch is adopted, the current 5.22 kΩ (2 × 2.61 kΩ) series-string scenario raises the total B+ load to approximately 126.6–189.8 mA; this is only a screening estimate and must be recalculated with the final 6E5 load and branch conditions.
- Keep both candidates open until the actual transformer, first capacitor, effective series resistance, B+ envelope and complete tube operating points are calculated.
- Do not select the 5Y3S unless a lower-current, higher-drop supply is justified by the final B+ operating point.
- Use one tube rectifier initially, with separate filtered phono, line/output and 6E5 branches. A dedicated phono transformer/rectifier remains an alternative to be decided after ripple/noise calculations.
- Do not select transformer VA, secondary voltage, first capacitor or choke until the complete tube complement and operating points are established.

## 10. Sources

- JJ Electronic 5Y3S datasheet: https://www.jj-electronic.com/images/stories/product/rectifying_tubes/pdf/5y3s.pdf
- JJ Electronic EZ81 datasheet: https://www.jj-electronic.com/images/stories/product/rectifying_tubes/pdf/ez81.pdf
- JJ Electronic GZ34S datasheet: https://www.jj-electronic.com/images/stories/product/rectifying_tubes/pdf/gz34s.pdf
- JJ Electronic rectifier product family: https://www.jj-electronic.com/en/rectifying-tubes
- RCA 6E5 sheet, 1944: https://rtellason.com/tubedata/6E5.PDF
- RCA Receiving Tube Manual RC-17 (1954): https://www.scribd.com/document/1036578977/RCA-Receiving-Tube-Manual-RC-17-1954

**Evidence classification:** Rectifier and indicator values are from manufacturer datasheets/manuals. Comparisons are engineering judgment. No complete power budget, transformer selection, SPICE simulation, physical measurement or qualified safety review is claimed.


## 11. Interaction with the optional 0D3 / VR150 indicator regulator

The Tung-Sol 0D3/VR150 data specify a 150 V nominal operating voltage, a 5–40 mA continuous operating-current range, a minimum 185 V DC anode supply to ensure starting, and 2 V regulation over 5–30 mA (4 V over 5–40 mA). The 150 V absolute voltage tolerance and load regulation are separate specifications.

The updated G3 indicator analysis uses a provisional 240–350 V upstream B+ range, 144.5–155.5 V regulator-output envelope, and 1.8–9.5 mA total 6E5 load at 150 V. A candidate series string is 2 × 2.61 kΩ, 1%, 10 W (5.22 kΩ total):

- Minimum regulator current: (240 − 155.5) / 5.22 kΩ − 9.5 mA = **6.69 mA**.
- Maximum regulator current at the assumed minimum 6E5 load: (350 − 144.5) / 5.22 kΩ − 1.8 mA = **37.57 mA**.
- With the 6E5 load disconnected, regulator current is 39.37 mA, below the 40 mA maximum for the nominal string; detailed resistor tolerance/fault analysis remains required.
- Maximum total series-string dissipation: (350 − 144.5)² / 5.22 kΩ = **8.09 W**, approximately 4.05 W per resistor.

The branch current is 16.19–39.37 mA and includes both 6E5 load and regulator current. The revised base B+ estimate of 120–160 mA already includes approximately 9.38–9.48 mA for the unregulated indicator load. Replacing that allowance with the regulated branch gives a screening total of approximately **126.6–189.8 mA**. Do not add the entire branch current on top of the existing 6E5 load.

Consequences:
- The GZ34S remains the leading rectifier candidate. The 189.8 mA upper screening estimate is below its 250 mA capacitor-input examples, but transformer/filter conditions, startup and rectifier RMS current remain to be established.
- The 5.22 kΩ series string requires voltage-rated, thermally derated resistors and physical clearance. The 2 × 2.61 kΩ / 10 W arrangement is a candidate class, not a final selection.
- The 0D3 current must be checked against the actual 6E5 target/plate load at 150 V and tube variation. The 185 V minimum starting-supply condition must be checked at low mains and during cold start.
- An open/removed regulator can allow the 6E5 target rail to rise toward upstream B+; the interlock feature alone is not assumed to protect against every internal failure. A separately analyzed overvoltage clamp/disconnect or equivalent single-fault protection is required.

This remains a conditional architecture proposal, not an approved regulator choice or completed PSU design.


## 12. Rectifier-current screen update after D-022/D-025 — 2026-11-30T10:59:52+02:00

The earlier 120–160 mA base-current estimate is superseded for the current preferred output architecture:
- D-025 RCA parallel-section ECC99: 71.38 mA stereo nominal (replaces the former 36 mA allowance).
- Active ECC88 XLR differential stage: 72.52 mA nominal stereo; 66.8–78.2 mA over the modelled 5 V output swing (replaces the former 20–52 mA transformer-driver allowance).

Keeping the other prior branch estimates (ECC83S MM+line 11.10 mA, E88CC MM 27.31 mA, E88CC volume buffers 16–24 mA, 6E5 9.38–9.48 mA) gives a revised screening total of **201.97–221.47 mA DC**. At nominal XLR current the range is 207.69–215.79 mA. These are summed DC loads only, not rectifier RMS current, peak current or transformer VA.

**Disposition:** EZ81 is no longer a viable leading candidate for this current preferred architecture: its cited capacitor-input examples are 150–160 mA. Carry GZ34S as the leading rectifier candidate, but do not select it or size a transformer until the actual secondary voltage, reservoir capacitor, effective series resistance, filter topology, ripple, no-load/high-mains voltage and transformer regulation are calculated. The 221.47 mA upper DC estimate is below the GZ34S 250 mA examples at specific 2×300/400 V AC conditions but leaves only 28.53 mA nominal current margin before tolerance and peak-current constraints; the 2×500 V / 200 mA example is insufficient.

The optional 0D3/VR150 branch is not included in the baseline candidate. Substituting its prior 16.19–39.37 mA branch envelope for the 9.38–9.48 mA indicator load produces a screening total of **208.78–251.36 mA**. That reaches/exceeds the 250 mA GZ34S examples and has no acceptable margin; do not adopt the regulator without redesigning and revalidating the supply.

No PSU architecture, rectifier operating point, transformer secondary, reservoir capacitor or transformer VA is selected by this arithmetic update.


## 13. Rectifier-current screen update after D-026 — 2026-11-30T18:27:22+02:00

D-026 adds a two-stage ECC83S global-feedback line stage with ECC83S cathode follower, contributing **7.114 mA stereo** on the provisional 250 V domain. The updated conditional system B+ current is therefore **203.404–222.904 mA**, split across provisional rails as 96.590–96.690 mA at 250 V and 106.814–126.214 mA at 180 V. These are summed DC load currents, not rectifier RMS current or transformer VA.

The cited GZ34S 250 mA capacitor-input examples are 27.096 mA above the upper DC screening current. This difference is not a design margin: transformer regulation, high mains, tube spread, startup, first-capacitor charging, effective series resistance, rectifier peak current and temperature remain uncalculated. EZ81 remains unsupported at this load. Carry GZ34S as the leading rectifier candidate for G5 calculations only; do not approve or rate it from this current comparison.

If the optional 0D3/VR150 branch replaces the 9.38–9.48 mA unregulated indicator load, the updated screening range becomes approximately **210.21–252.79 mA**. Its upper case exceeds the cited 250 mA GZ34S examples, before design margin. Keep the regulator excluded from the baseline candidate unless the complete supply is redesigned and revalidated.

No rectifier operating point, transformer secondary, reservoir capacitor, filter topology, winding RMS current, transformer VA or safety behavior is selected by this update. G5 remains OPEN.


## PHONO branch RC isolation follow-on — 2026-11-30T23:10:12+02:00

See docs/G2_PHONO_BPLUS_BRANCH_RC_SCREEN_REV0_1.md for a conditional calculation using the current candidate stereo PHONO loads (24.014 mA on the 180 V follower domain and 8.676 mA on the 250 V gain domain). A nominal 250 V-to-180 V resistor dropper would require approximately 2.915 kΩ, dissipate 1.681 W and exhibit ±7 V / ±14 V rail shift for illustrative ±10% / ±20% current changes. Ideal two-section RC ripple attenuation was calculated for both domains, but actual source impedance, transformer regulation, stage supply sensitivity, capacitor parasitics and startup/fault behavior remain open.

This does not select shared or dedicated rectification, a transformer, rectifier, B+ rail, resistor or capacitor. G5 remains OPEN.

## G2 ECC99 PHONO follower load update — 2026-11-30T23:59:50+02:00

The exploratory G2 redesign replaces the former ECC83S final phono follower with one ECC99 per channel, both triode sections paralleled. The conditional nominal Q4 current rises from 4.0181 mA stereo to 9.4973 mA stereo. The revised PHONO rail loads are 14.1592 mA at 250 V and 24.0137 mA at 180 V, for 7.8623 W nominal DC power.

The system candidate therefore rises from 203.404–222.904 mA to **208.883–228.383 mA DC**, with a 250 V rail of 102.069–102.169 mA and 180 V rail of 106.814–126.214 mA. The upper current is 21.617 mA below the cited 250 mA GZ34S capacitor-input examples, but this is not a design margin. The optional 0D3/VR150 case would rise to approximately 258.27 mA and remains excluded.

See docs/archive/G2_ECC99_PHONO_FOLLOWER_POWER_IMPACT_REV0_1.md for the full conditional rail-by-rail calculation. The ECC99 Q-point is not yet validated against JJ curves; no rectifier or transformer selection follows from these DC sums.


## G2 ECC99 PHONO follower bias-sweep correction — 2026-11-30T23:59:58+02:00

The previous addendum used the initial −7.0 V ECC99 model point. The subsequent bias sweep carries −7.5 V as the provisional target. The stereo Q4 current is therefore 5.00496 mA, not 9.4973 mA. The revised system B+ candidate is **204.391–223.891 mA DC**, split as 97.577–97.677 mA at 250 V and 106.814–126.214 mA at 180 V. The revised PHONO rail currents are 9.66683 mA at 250 V and 24.01368 mA at 180 V, with 6.73917 W nominal PHONO DC power.

Revision 0.1 of docs/archive/G2_ECC99_PHONO_FOLLOWER_POWER_IMPACT_REV0_1.md is superseded by revision 0.2 at docs/G2_ECC99_PHONO_FOLLOWER_POWER_IMPACT_REV0_2.md. These remain conditional Koren-model DC sums; no rectifier or transformer selection follows.
