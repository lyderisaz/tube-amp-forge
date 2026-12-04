# JJ Electronic E88CC / 6922 Datasheet — Markdown Transcription

**Document type:** Manufacturer datasheet transcription  
**Manufacturer:** JJ Electronic  
**Tube:** E88CC / 6922, RF double triode  
**Source:** [Official JJ Electronic E88CC PDF](https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf)  
**Source length:** 2 pages  
**Source revision/date:** Not stated on the PDF  
**Transcribed:** 2026-11-30T10:09:46+02:00  
**Pinout correction:** 2026-11-30T10:11:18+02:00  
**Status:** Text and diagram information transcribed; characteristic plots described, not numerically digitized

> This Markdown file is a structured transcription of the manufacturer PDF, not a replacement for the original controlled source. For exact pin geometry, graph interpretation, ordering information and any ambiguity, consult the linked PDF. Decimal commas in the original have been rendered as decimal points.

## 1. Identification

| Item | Manufacturer information |
|---|---|
| Type | E88CC |
| Equivalent designation shown | 6922 |
| Description | R.F. double triode |
| Base | NOVAL (9-pin miniature) |

## 2. Base pin connections

The manufacturer's base diagram identifies the following connections. Pin numbering and electrode assignments below are transcribed from the drawing; verify against the original diagram before wiring.

| Pin | Connection |
|---:|---|
| 1 | Anode / plate, primed triode section (a′) |
| 2 | Grid, primed triode section (g′) |
| 3 | Cathode, primed triode section (k′) |
| 4 | Heater (f) |
| 5 | Heater (f) |
| 6 | Anode / plate, unprimed triode section (a) |
| 7 | Grid, unprimed triode section (g) |
| 8 | Cathode, unprimed triode section (k) |
| 9 | Internal electrostatic screen between triode sections (s) |

The manufacturer drawing marks pins 4 and 5 as heater connections (f), and pin 9 with the printed designation f_c. The functional pin assignment for the E88CC/6922 is pins 4 and 5 = heater and pin 9 = internal electrostatic screen between the triode sections; pin 9 is **not** a heater connection or heater centre tap. The two triode sections have separate anode, grid and cathode connections: pins 1–3 are the primed section (a′, g′, k′), and pins 6–8 are the unprimed section (a, g, k).

## 3. Heater data

| Parameter | Symbol in source | Value |
|---|---:|---:|
| Heater voltage | \(U_f\) | 6.3 V |
| Heater current | \(I_f\) | 300 mA |

The datasheet does not state a heater-voltage tolerance in the two-page document.

## 4. Typical characteristics

The manufacturer gives the following typical operating point:

| Parameter | Symbol in source | Value |
|---|---:|---:|
| Anode voltage | \(U_a\) | 90 V |
| Grid voltage | \(U_g\) | −1.3 V |
| Anode current | \(I_a\) | 15 mA |
| Transconductance | \(S\) | 12.5 mA/V |
| Internal/anode resistance | \(R_i\) | 2.6 kΩ |
| Amplification factor | \(\mu\) | 33 |

**Interpretation note:** These are the manufacturer's stated typical characteristics at the stated operating point. They are not guaranteed minimum/maximum production limits and do not define a complete tube model.

## 5. Limiting values

The symbols below are retained as printed. The source does not provide explanatory prose for every subscript, so this transcription does not silently reinterpret them.

| Parameter | Symbol in source | Value |
|---|---:|---:|
| Anode voltage, zero-grid designation | \(U_{a0}\) | 550 V |
| Anode voltage at zero anode current | \(U_a(I_a=0)\) | 400 V |
| Anode voltage | \(U_a\) | 220 V |
| Conditional anode voltage with \(W_a < 0.8\,W\) | \(U_a(W_a<0.8\,W)\) | 250 V |
| Anode dissipation | \(W_{aR}\) | 1.5 W |
| Grid 1 dissipation | \(W_{g1R}\) | 0.03 W |
| Cathode current | \(I_k\) | 20 mA |
| Grid voltage | \(U_g\) | −100 V |
| Grid-circuit resistance | \(R_g\) | 1 MΩ |
| Heater-to-cathode voltage, positive cathode relative to heater | \(U_{+k/f-}\) | 120 V |
| Heater-to-cathode voltage, negative cathode relative to heater | \(U_{-k/f+}\) | 60 V |
| Cathode-to-heater resistance | \(R_{k/f}\) | 20 kΩ |

**Important rating caution:** The 250 V entry is explicitly conditional in the manufacturer's notation on anode dissipation being below 0.8 W. It must not be treated as an unconditional 250 V operating rating. The 220 V and 250 V entries, the 1.5 W dissipation limit, current limits, heater-to-cathode limits and all simultaneous operating conditions must be checked together against the original manufacturer documentation and the actual circuit.

## 6. Interelectrode capacitances

The manufacturer lists values separately for triode systems I and II.

| Capacitance | Symbol in source | System I | System II |
|---|---|---:|---:|
| Grid-to-cathode | \(C_{g/k}\) | 3.1 pF | 3.1 pF |
| Anode-to-cathode | \(C_a\) | 0.18 pF | 0.18 pF |
| Grid-to-anode | \(C_{g/a}\) | 1.4 pF | 1.4 pF |

These are datasheet values; actual in-circuit capacitance also depends on wiring, socket, layout and external loading. The datasheet does not state measurement conditions or tolerances for these capacitances.

## 7. Mechanical drawing

The first page includes a tube outline with three dimension callouts:

| Dimension callout | Printed value |
|---|---:|
| Maximum horizontal dimension | 22.0 |
| Maximum body-height dimension | 49.2 |
| Maximum overall-height dimension, including pins | 56.3 |

The drawing does not print a unit alongside these callouts in the extracted image. They are conventionally understood as millimetres for this tube outline, but the original drawing should be consulted before mechanical design; this transcription does not elevate that convention into a separately specified unit.

## 8. Characteristic graphs (page 2)

The second page contains two plots. The curves are reproduced in the source PDF, but their coordinates have **not** been extracted into numerical data in this Markdown transcription.

### 8.1 Transfer characteristics

- Plot title: **TRANSFER CHARACTERISTICS**
- Function label: \(I_a=f(-U_{g1})\)
- Horizontal axis: grid voltage \(U_g\), volts; displayed range approximately −4 V to 0 V.
- Vertical axis: anode current \(I_a\), mA; grid extends to approximately 22 mA.
- Three curves are labelled by anode voltage: 60 V, 90 V and 120 V.

### 8.2 Plate characteristics

- Plot title: **PLATE CHARACTERISTICS**
- Function label: \(I_a=f(U_a)\)
- Horizontal axis: anode voltage \(U_a\), volts; displayed range approximately 0 V to 190 V.
- Vertical axis: anode current \(I_a\), mA; displayed range approximately 0 mA to 22 mA.
- The characteristic curves are labelled for grid voltages 0 V, −1 V, −2 V, −3 V, −4 V, −5 V and −6 V.
- A dashed curve is also shown in the graph; its label appears as a maximum-anode-dissipation curve. Consult the PDF for the exact graphical annotation and interpretation.

### 8.3 Digitization status

No pixel-to-axis calibration, curve-point extraction, uncertainty estimate or numerical fit is included here. Do not use visual estimates from the graph as exact operating-point data. The separate [G1 ECC88 curve-digitization and Koren-validation protocol](../G1_E88CC_CURVE_DIGITIZATION_AND_KOREN_VALIDATION_PROTOCOL_REV0_1.md) defines the reproducible process for that work.

## 9. Engineering use in Tube Amp Forge

This transcription is a source reference for calculations involving candidate E88CC stages. It does not approve an E88CC operating point, tube selection, circuit topology, B+ rail, heater arrangement or XLR implementation.

For each proposed stage, independently verify at minimum:

- Anode-to-cathode voltage and anode dissipation for each triode section.
- Cathode current against the manufacturer's limit and the actual shared-cathode/current conditions.
- Grid dissipation and grid-circuit resistance.
- Heater voltage/current and heater-to-cathode voltage under startup, steady-state and fault conditions.
- Simultaneous application of voltage, current and dissipation limits, including tolerances and startup transients.
- Thermal conditions, tube variation, ageing and single-fault behavior.

The published typical point alone is not sufficient to validate nonlinear distortion, headroom, mismatch, noise or small-signal parameters over a complete operating region.

## 10. Source and transcription record

- Manufacturer: JJ Electronic
- Source title: E88CC R.F. double triode (also marked 6922)
- Source URL: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf
- Source pages: 1–2
- Retrieval/inspection: PDF opened from the official JJ Electronic URL; both pages visually inspected.
- PDF revision/date: not printed in the retrieved document.
- Source-file SHA-256: not recorded; the PDF bytes were not available in the calculation runtime during this transcription.
- Transcription method: structured manual transcription from browser-extracted PDF text and visual inspection of both rendered pages.
- Verification: numerical text was cross-checked against the rendered first page; pinout and graph labels were checked against the rendered second-page image.
- Not performed: original PDF archival in this repository, cryptographic hash, curve digitization, Koren fitting, simulation or physical measurement.

**Primary-source authority:** The linked manufacturer PDF remains authoritative if any transcription discrepancy is found.
