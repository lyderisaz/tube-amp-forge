# G5 Power Supply Design v1.0

Date: 2026-12-05 · Status: engineering-selected design under delegated authority (D-029); analytical only, no SPICE, no measurement, no safety review.
Calculation: `analysis/power/psu_design_v1_0.py` (output saved as `G5_POWER_SUPPLY_CALCULATION_OUTPUT_v1.0.txt`).

## 1. Decisions

| Item | Choice | Reason |
|---|---|---|
| B+ rectifier | JJ GZ34S, full-wave, capacitor-input | Load is 203.4–222.9 mA; the EZ81 is not supported (its datasheet examples stop at 150–160 mA). GZ34S datasheet point 2×300 V AC, 2×75 Ω, ≤60 µF, 250 mA, 330 V DC; the load is 89 % of that current. |
| Raw filter | C1 = 47 µF / 450 V (≤60 µF limit), R1 = 150 Ω / 25 W, C2 = 470 µF / 450 V | Ripple at C2 is 1.07 V pp at full load. |
| Rails | Series-pass MOSFET regulators: 250 V (96.6–96.7 mA), then 180 V (106.8–126.2 mA) from the 250 V rail | Semiconductors are permitted in power functions (SYS-002). Removes mains-tolerance and ripple from the tube circuits. |
| Island decoupling | 1 kΩ / 470 µF per sensitive branch (phono first) | Ripple at the phono island is 3.6 µV pp at 100 Hz assuming 60 dB regulator rejection (36 µV at 40 dB). |
| Heaters | Phono domain: regulated DC 6.3 V / 1.2 A (LM338-type, 8 V AC winding). All other tubes: 6.3 V AC on two windings. All heater references elevated **+30 V DC**. | The DC heater serves the hum-critical first stages. +30 V satisfies every heater-cathode limit (section 3). |
| Mains | 230 V / 50 Hz, protective earth to chassis, primary fuse, NTC inrush limiter | The fuse value is set from the final transformer data sheet. |

## 2. Voltages, currents, dissipation (first-order, mains ±10 %)

- Raw rail 297 / 330 / 363 V. Vx after R1: 263.6 / 296.6 / 329.6 V at full load. Headroom over 250 V at low mains: 13.0 V.
- Worst-case dissipation: R1 7.5 W, 250 V pass element 18.4 W, 180 V pass element 8.8 W (34.7 W total chain loss against 46.9 W delivered). Pass devices need a heatsink sized for about 20 W each, with mica insulation.
- Phono DC heater regulator: 2.7–5.5 W across the mains range, headroom ≥2.3 V at low mains (marginal for an LM338-class part; use a low-dropout regulator or a 9 V winding if bench tests show dropout).

## 3. Heater-cathode check at +30 V

All eight tube groups pass at run and at warm-up (cathode at 0 V, heater already elevated). Worst case: E88CC follower in the XLR stage, Vk−Vh = 70.2 V against its 120 V limit; E88CC input stages Vh−Vk about 28 V against 60 V.

## 4. Transformer specification (custom wound, EI or R-core with screens)

| Winding | Spec |
|---|---|
| Primary | 230 V, 50 Hz, electrostatic screen to PE |
| HV | 300-0-300 V AC, ≥0.35 A rms per half, regulation ≤6 % |
| GZ34S heater | 5.0 V / 2.0 A, insulated for the rectifier working voltage |
| Heater A (output) | 6.3 V / 3.5 A, centre tap |
| Heater B (line/tone/6E5) | 6.3 V / 3.0 A, centre tap |
| Phono DC heater feed | 8.0 V / 2.0 A |

Rated heater VA 66.9 against a 49.82 VA nominal load. The HV winding rating comes from the manufacturer's capacitor-input derating, which the winder must confirm.

## 5. Protection and safety measures carried into the design (not reviewed)

- Stored energy about 70 J at the no-load peak (467 V). Bleeders: 33 kΩ total (2× 68 kΩ / 3 W) discharge the rails to 60 V in about 65 s worst case. A bleeder does not prove safety; verify with a rated meter before service.
- GZ34S warm-up delays B+; add relay output mute for at least 40 s after switch-on and on DC-fault detect.
- Fuse every secondary, PE bonded to the chassis, never lifted.

## 6. Not verified

First-order scaling of raw voltage with mains and load (no rectifier-transformer simulation); datasheet point not interpolated; regulator rejection (60 dB) is an assumption to be proven by simulation and measurement; heater DC-regulator dropout; mains transformer parameters are specifications, not a purchased part. The G6 safety review remains open.
