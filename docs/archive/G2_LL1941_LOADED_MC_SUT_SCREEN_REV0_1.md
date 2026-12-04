# G2 — LL1941 Loaded MC SUT Gain, Loading and Noise Screen

**Revision:** 0.1  
**Status:** Analytical engineering screen; proposal only, no transformer or MC load approved  
**Gate:** G2 PHONO MM/MC  
**Recorded:** 2026-11-30T21:09:00+02:00 (Europe/Vilnius)  
**Calculation script:** `analysis/phono/ll1941_loaded_screen.py`

## 1. Objective and affected requirements

Refine the existing ideal-ratio LL1941 MC step-up transformer (SUT) comparison by including the published primary and secondary winding DC resistances, the provisional 47 kΩ secondary load, representative cartridge source resistances, and the existing 41.34 dB MM/RIAA gain candidate.

Affected requirements: PH-001 through PH-005, IN-003, SYS-002, PERF-006, PERF-011/012 and DATA-001.

This note does not approve the 47 kΩ secondary load, MC cartridge envelope, LL1941 selection, ratio-switching arrangement, gain, or phono overload limits.

## 2. Source data and assumptions

### Manufacturer data

Lundahl catalogue 2020.05, LL1941 entry:
- Two primary windings, each 0.8 Ω DC resistance.
- Two secondary windings, each 105 Ω DC resistance.
- Series/series connection: 1:16.
- Parallel/series connection: 1:32.
- Published response: 10 Hz–100 kHz ±1.0 dB with 10 Ω source and open-circuit secondaries (no load).
- Amorphous cobalt core, dual-coil structure, mu-metal housing.

The published response condition is not the loaded cartridge condition evaluated here. The catalogue does not provide the complete equivalent-circuit parameters required for a reliable loaded frequency-response simulation in this calculation.

### Cartridge reference cases

- Denon DL-103: 0.3 mV at 1 kHz, 50 mm/s; 40 Ω electrical impedance at 1 kHz; recommended load at least 100 Ω when not using a transformer.
- Ortofon MC Quintet Red: 0.5 mV at 1 kHz, 5 cm/s; 7 Ω DC internal impedance; recommended load greater than 20 Ω.

The cartridge impedances are treated as purely resistive at 1 kHz for this screen. This is an approximation, not a broadband cartridge model.

### Explicit assumptions

- Secondary load: 47.0 kΩ, provisional.
- Temperature: 293.15 K.
- MM/RIAA gain after the SUT: 41.34 dB at 1 kHz, from the existing analytical MM candidate.
- Following line gain: +10.0 dB, provisional G1 gain-budget case only.
- Transformer ideal turns ratio plus published winding DCR; no leakage inductance, magnetizing inductance, interwinding capacitance, core loss, frequency-dependent winding loss or magnetic pickup.
- Noise comparison uses a flat 20 kHz rectangular bandwidth and all resistances at the same temperature. It excludes tube noise, hum, RIAA weighting and cartridge impedance variation with frequency.

## 3. Calculation method

For turns ratio (n=N_s/N_p), primary winding resistance (R_p), secondary winding resistance (R_s), cartridge source resistance (R_c), and secondary load (R_L):

[
R_{cart}=R_p+rac{R_L+R_s}{n^2}
]

The secondary Thevenin resistance is:

[
R_{th,s}=n^2(R_c+R_p)+R_s
]

The loaded secondary voltage gain relative to the cartridge open-circuit voltage is:

[
A_v=nrac{R_L}{R_L+R_{th,s}}
]

The secondary output-noise resistance, with all resistors at the same temperature, is:

[
R_{noise}=R_{th,s}parallel R_L
]

[
e_n=sqrt{4kTR_{noise}}, qquad
V_{n,20k}=e_nsqrt{20,000}
]

The phono and system outputs are then calculated from the loaded secondary voltage using the stated 41.34 dB and +10.0 dB gains.

## 4. Loaded results

The series-connected secondary resistance is 210 Ω in both configurations. Primary DCR is 1.6 Ω at 1:16 and 0.4 Ω at 1:32.

| Cartridge / ratio | Cartridge load | Loaded voltage gain | Secondary signal | Phono output | System output |
|---|---:|---:|---:|---:|---:|
| DL-103, 1:16 | 186.0 Ω | 13.00 V/V (22.28 dB) | 3.899 mV | 0.455 V RMS | 1.439 V RMS |
| DL-103, 1:32 | 46.5 Ω | 16.98 V/V (24.60 dB) | 5.094 mV | 0.594 V RMS | 1.879 V RMS |
| Quintet Red, 1:16 | 186.0 Ω | 15.22 V/V (23.65 dB) | 7.610 mV | 0.888 V RMS | 2.808 V RMS |
| Quintet Red, 1:32 | 46.5 Ω | 27.45 V/V (28.77 dB) | 13.726 mV | 1.602 V RMS | 5.064 V RMS |

The 1:32 DL-103 case fails its stated minimum 100 Ω loading recommendation and is not an acceptable setting for that reference cartridge. The 1:16 setting meets both cited cartridge loading recommendations.

The 1:32 Quintet Red case gives approximately 8.0 dB more signal at the MM input than the 5.5 mV 2M Red reference used in the MM gain design. Its internal-stage overload margin is not established; the fact that volume attenuation occurs downstream does not protect the phono stages ahead of the volume control.

The loaded model reduces gain materially compared with the ideal-ratio estimates in the previous MC comparison. In particular, DL-103 at 1:16 produces approximately 1.44 V RMS after the provisional line gain, not the previous idealized 1.77 V RMS. This is not a requirement failure: 2 V RMS is the S/N reference, not a minimum output requirement.

## 5. Source-plus-transformer thermal-noise screen

| Cartridge / ratio | Secondary noise density | Flat 20 kHz noise | Signal/noise |
|---|---:|---:|---:|
| DL-103, 1:16 | 11.95 nV/√Hz | 1.690 µV RMS | 67.26 dB |
| DL-103, 1:32 | 18.90 nV/√Hz | 2.673 µV RMS | 65.60 dB |
| Quintet Red, 1:16 | 6.10 nV/√Hz | 0.862 µV RMS | 78.92 dB |
| Quintet Red, 1:32 | 10.40 nV/√Hz | 1.471 µV RMS | 79.40 dB |

These figures include cartridge source resistance, LL1941 winding DCR and the 47 kΩ secondary load in the simplified equivalent resistance. They exclude the MM tube stage's input-referred noise, hum, resistor noise elsewhere in the RIAA chain and frequency-dependent RIAA weighting. They are not predicted system S/N results and cannot be compared directly with PERF-006's A-weighted system measurement.

## 6. Comparison with direct active MC gain

Using the provisional 2.00 V RMS system reference and +10 dB line gain, the phono output target is:

[
V_{phono}=rac{2.00}{10^{10/20}}=0.6325 V_{RMS}
]

The required net phono gains are:
- DL-103, 0.3 mV: 66.48 dB.
- Quintet Red, 0.5 mV: 62.04 dB.

Relative to the existing 41.34 dB MM/RIAA candidate, a direct active MC pre-gain block placed ahead of the MM/RIAA chain would need approximately:
- 25.14 dB additional gain for the DL-103 reference.
- 20.70 dB additional gain for the Quintet Red reference.

This is gain arithmetic only. It does not demonstrate that a tube-only MC input can achieve sufficiently low input-referred noise, adequate overload margin, stable operation or acceptable hum. No validated tube-noise model or measured input-noise data are available in the current evidence package. A direct active tube MC topology therefore remains an open comparison, not rejected.

## 7. MM input capacitance budget issue

The current MM netlist includes a fixed 50 pF input shunt capacitance, described as socket/wiring/connector parasitics. The E88CC model-based Miller estimate is approximately 49.9 pF. Their nominal sum is approximately 99.9 pF before allowance for relay contacts, grid stopper, layout variation, tube spread and measurement uncertainty.

Therefore, the current 100 pF preamplifier input-capacitance proposal has effectively zero nominal margin in the present model. Reduce and explicitly allocate the fixed parasitic budget, or revisit the input-stage gain/capacitance design. The 100 pF value remains proposed, not approved; external tonearm/interconnect capacitance must still be added when checking total cartridge loading.

## 8. Engineering disposition

1. Retain LL1941 1:16 as the conservative SUT working configuration for the two cited cartridge examples.
2. Retain 1:32 only as an optional high-gain configuration for suitably low-impedance cartridges; it is not suitable for the cited DL-103.
3. Do not freeze LL1941, 47 kΩ secondary loading or relay ratio switching.
4. Keep direct active tube MC gain as a live alternative until a defensible input-noise and overload comparison is available.
5. Prioritize a complete MM input-capacitance budget and nonlinear overload analysis before declaring either MC route adequate.

This is an engineering recommendation under the user's delegated engineering workflow, not an approved component decision or G2 gate approval.

## 9. Limitations and next calculations

- Obtain the complete LL1941 equivalent-circuit data or manufacturer confirmation of loaded response with representative cartridge source impedances and the actual MM input load.
- Model cartridge impedance versus frequency, transformer magnetizing/leakage inductance, winding capacitance and core behavior; assess low-frequency flux and high-frequency resonance.
- Calculate overload from groove-velocity cases through each phono stage, including the 1:32 Quintet Red case.
- Develop an input-referred noise model for the E88CC MM input and compare it with the direct active MC stage; do not infer tube noise from the Koren DC model.
- Resolve MM connector capacitance with an explicit parasitic budget and component/layout envelope.
- Compare a switched loading network against a fixed SUT ratio; evaluate contact resistance, parasitic capacitance, grounding and switching transients.
- Complete PHONO B+ ripple/noise coupling comparison in G2/G5.

No LTspice/SPICE simulation, physical transformer measurement, hardware noise measurement, qualified safety review or gate approval was performed.

## 10. Sources

1. Lundahl Transformers, *Catalogue 2020.05*, LL1941 entry: https://www.lundahltransformers.com/wp-content/uploads/catalogue/Catalogue_20200514.pdf
2. Denon, *DL-103 Owner's Manual*, specification table: https://www.denon.com/on/demandware.static/-/Library-Sites-denon_apac_shared/default/dw78e89003/downloads/dl-103-owners-manual-global.pdf
3. Ortofon, *MC Quintet Red* official product specifications: https://ortofon.us/products/mc-quintet-red
4. Existing project MM/RIAA candidate: `docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md`, `simulation/phono/mm_phono_candidate.cir`.

**Evidence classification:** LL1941 and cartridge data are manufacturer specifications. Loaded gain, reflected loading and thermal-noise values are first-order analytical calculations. Cartridge source-resistance simplification and flat bandwidth are assumptions. Topology recommendation is engineering judgment. No simulation or measurement is claimed.
