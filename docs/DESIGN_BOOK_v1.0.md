# Tube Preamplifier — Design Book v1.0

Date: 2026-12-05 · Status: complete circuit definition for build; **simulated, not built or measured; safety review open**.
Notation: values are per channel unless stated. Resistors metal film 1 % unless stated; signal-path coupling capacitors film. "S" = verified in SPICE (`docs/SPICE_VERIFICATION_v1.0.md`); "C" = calculated; "P" = specified, unverified.

## 1. Signal flow

```
LINE1, LINE2 ──────────────────────────┐
MM ── E88CC/RIAA/ECC83S ───────────────┤  5-way relay   ┌ 7-bit T-pad ┐   E88CC     tone / DIRECT     D-026        ECC99        RCA relay ─ RCA out
MC ── LL1941 1:16 ── (MM chain) ───────┼─ selector ───▶ │ 50k ladder  │─▶ buffer ─▶ (James net / pad) ─▶ 3×ECC83S ─▶ follower ─┬─ mute ─── RCA
Bluetooth (analogue out) ──────────────┘                └─────────────┘                    +global FB                      │
                                                                                                              XLR stage ◀──┘ (select) ─ mute ─── XLR
```
RCA and XLR are alternative modes (OUT-003): one output relay set selects the active connector.

## 2. Inputs and selector

- LINE 1, LINE 2: RCA, input impedance 100 kΩ (to ground, ahead of the coupling capacitor), 2.2 µF film coupling after the selector (S).
- MM: 47 kΩ effective load (49.3 kΩ in series with the 1 MΩ grid return, per D-028), 100–150 pF selectable loading (wire-link jumper pads; cartridge dependent); see section 3.
- MC: Lundahl LL1941, 1:16 series-primary/series-secondary connection, selectable secondary load 40/100/500 Ω (100 Ω default) per D-028; feeds the MM input.
- Bluetooth: pre-built Bluetooth 5 audio receiver module with analogue stereo output (2 V RMS class), fed from the control supply; 1 kΩ series resistor and 100 kΩ load per channel into the selector. P
- Selector: five DPDT signal relays (gold-clad contacts, 12 V coil), one per source; the unselected inputs are shorted to ground through the unused relay contacts. Only one relay is energised; the control firmware changes the input only while muted. P

## 3. Phono (MM chain, also behind the MC step-up) — S for gain and RIAA, C for the rest

Per channel, B+ 250 V (input and post-RIAA stages) and 180 V (RIAA follower), DC heaters.

| Part | Value |
|---|---|
| Cartridge model used | 1.3 kΩ, load 49.3 kΩ ‖ 50 pF |
| V1 E88CC, input triode | plate 100 kΩ to 250 V, cathode 1.5 kΩ (unbypassed), grid 1 MΩ, input coupling 2.2 µF |
| V1 E88CC, RIAA follower | plate 180 V, grid 1 MΩ to +80 V reference, cathode 6.8 kΩ; coupling from V1 plate 22 µF |
| Buffered N1 RIAA network | 22 µF to R1 10.2 kΩ; R2 806 Ω ‖ C2 100 nF; C1 293 nF to ground; 2.2 µF to next grid, 1 MΩ grid return |
| V2 ECC83S, post-RIAA gain | plate 180 kΩ to 250 V, cathode 1.5 kΩ with 470 µF bypass |
| V2 ECC83S, output follower | grid 1 MΩ to +80 V, cathode 40.2 kΩ, coupling 22 µF into the selector (100 kΩ load) |
| Operating points (SPICE) | V1 plate 86.9 V, follower cathode 81.6 V, V2 plate 124.0 V, output follower cathode 80.8 V |

C1 293 nF is formed as 270 nF + 22 nF (1 %, film); C2 100 nF film 1 %.

## 4. Volume control (relay attenuator) — C

Seven matched 50 kΩ T-pad sections, selected by DPDT relays (section or straight-through), 128 steps of 0.5 dB from 0 to 63.5 dB. Resistors 0.1 % E192; calculated from `analysis/volume_control/tpad_ladder_values_v1_0.py`:

| Section | Series R (each of two) | Shunt R |
|---|---:|---:|
| 0.5 dB | 1.43 kΩ | 866 kΩ |
| 1 dB | 2.87 kΩ | 432 kΩ |
| 2 dB | 5.76 kΩ | 215 kΩ |
| 4 dB | 11.3 kΩ | 105 kΩ |
| 8 dB | 21.5 kΩ | 47.5 kΩ |
| 16 dB | 36.5 kΩ | 16.2 kΩ |
| 32 dB | 47.5 kΩ | 2.52 kΩ |

A fixed 50 kΩ series resistor feeds the ladder; the E88CC buffer grid termination (50 kΩ to the +80 V reference) is the ladder's load. Worst step error 0.07 dB; stereo tracking 0.05 dB (calculated, 0.1 % resistors); input-impedance deviation 0.3 %. Both channels are switched from one control word. Multi-bit changes happen only while muted (section 8).

## 5. Volume buffer and tone / DIRECT — S

- E88CC cathode follower: plate 180 V, grid to +80 V through the ladder termination, cathode 6.8 kΩ, output 22 µF. Cathode DC 81.65 V. The unused triode section: grid to cathode through 100 kΩ, cathode grounded, plate unconnected.
- Tone network (James family), pots at 50 % = flat, loss about −6.4 dB: R1 10 kΩ, bass pot 20 kΩ linear (C1 = C2 = 51 nF to its wiper), R3 10 kΩ, R4 680 Ω, R5 1.5 MΩ, treble pot 20 kΩ linear, C3 = C4 = 2.0 nF. Use film/NP0-type capacitors at 1–2 %.
- DIRECT: a DPDT relay replaces the network with a resistive pad of series 10 kΩ and shunt 9.09 kΩ (about −6.45 dB), so the level matches with the tone path flat. The relay also disconnects the pots.

## 6. Line stage D-026 and RCA output — S

| Stage | Values |
|---|---|
| Input | 0.47 µF, grid 1 MΩ |
| Gain stage 1 and 2 (ECC83S) | plate 68 kΩ to 250 V, cathode 2.26 kΩ unbypassed, interstage 0.47 µF with 1 MΩ grid returns, **5 pF** across stage-2 grid–plate |
| Follower (ECC83S) | grid 1 MΩ to +80 V, cathode 40.2 kΩ, 220 µF output coupling, 1 MΩ bleeder |
| Global feedback | output node → 30 kΩ → 22 µF → stage-1 cathode |
| RCA output stage | 1 µF coupling, 2 × ECC99 sections in parallel (same tube), grids 1.95 MΩ to +96.41 V, 22 Ω per cathode into a common 2.8 kΩ, 220 µF output capacitor, 10 kΩ minimum load |

Operating points (SPICE): stage-1 cathode 1.750 V, plate 197.3 V, follower cathode 80.77 V, ECC99 common cathode 99.9 V. The unused ECC83S triode sections are terminated as in section 5; the unused ECC99 half is not present (both halves are used).

## 7. XLR output stage — S

Active ECC88 differential driver, one channel, 180 V:

- Input: 4.7 µF, 10 kΩ to the pair grid A; grid B has 10 kΩ to ground.
- Pair: two E88CC sections, plates 10 kΩ to 180 V, tail from a **tube current source**: an E88CC section with its grid at −50 V and a 6.07 kΩ cathode resistor to the −150 V rail (16.4 mA). One current-source tube serves both channels (one section each).
- Followers: second E88CC, grids direct from the pair plates, cathodes 10 kΩ to ground, 470 µF output capacitors, 1 MΩ output DC returns.
- Feedback: each output leg through 11 kΩ to its own pair grid (symmetrical). Differential gain 0.06 dB; Zout 47 Ω per leg, 14 Ω differential; the differential load is 10 kΩ.
- Requires a −150 V auxiliary rail (35 mA) and a −50 V bias reference (divider from −150 V, 1 µF bypass). Added transformer winding: 130 V AC / 0.1 A.
- CMRR depends on tube and 0.1 %-resistor matching and was not demonstrable in simulation. The two 11 kΩ feedback and the two 10 kΩ input/ground resistors are 0.1 %.

## 8. Output relays, mute and protection — P (values from the G6 candidate, calculated)

- Output relays: DPDT per connector set; contact opens ≤10 ms after trip.
- DC monitor on the internal RCA and XLR buses before the relays: 900 kΩ / 100 kΩ divider, two buffered 1 Hz low-pass poles, window comparator ±0.1 V after the divider (±1 V bus). Normal 10 Hz audio at 5 V RMS gives about 7 mV of detector ripple. Trip time for a 100 V fault is about 24 ms (calculated).
- Mute: closed at power-up for at least 40 s (GZ34S and tube warm-up), on any trip, at reset or loss of control power, and around every volume-bit and input change. Relay coil flyback diodes on every coil.
- 12 V relay supply from the control winding.

## 9. 6E5 indicators — P

Per channel: pickup after the mute relays through a 1 MΩ buffer, precision full-wave detector (attack 1 kΩ × 10 µF, release 30 kΩ × 10 µF), drive to the 6E5 control grid through a protective series resistor and clamp; 6E5 target rail 150 V from a 0D3/VR150 with a 5.22 kΩ (2 × 2.61 kΩ, 10 W) series string from the 250 V rail; plate resistor 1 MΩ. Calibrate at commissioning against the connector level.

## 10. Control — P

3.3 V microcontroller with I²C port expanders and four ULN2803-type driver ICs for 25 relay coils (5 selector, 14 ladder, 2 DIRECT, 4 output/mute), rotary encoder for volume, IR receiver for the volume-only remote (no input select by remote, IN-006), tone and DIRECT switches, state held in non-volatile memory. Firmware rules: mute before any multi-bit change; default to mute and minimum volume on reset; relays released when the supply fails.

## 11. Power additions to `G5_POWER_SUPPLY_DESIGN_v1.0.md`

Added windings: 130 V AC / 0.1 A (−150 V rail, silicon bridge, shunt regulator) and 12 V AC / 1.0 A (relays and logic). Heater winding A is now 3.1 A of its 3.5 A (ECC99 1.6 A, five E88CC 1.5 A). Tube count: 6 ECC83S, 9 E88CC, 2 ECC99, 2 6E5, 1 GZ34S, 1 0D3.

## 12. Grounding

Star point at the chassis PE bond. Separate returns for phono, line and output; heater reference at +30 V through its own divider, bypassed to the star; no signal return through chassis; rectifier and regulator wiring away from the phono input; PE never lifted.
