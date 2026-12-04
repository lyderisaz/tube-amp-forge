# G2 — Direct Active MC Input Noise and Gain Budget

**Revision:** 0.2  
**Updated:** 2026-11-30T22:29:22+02:00 (Europe/Vilnius)  
**Status:** Analytical feasibility budget; no active tube topology selected  
**Gate:** G2 PHONO MM/MC  
**Recorded:** 2026-11-30T21:09:00+02:00 (Europe/Vilnius)  
**Calculation script:** `analysis/phono/active_mc_noise_budget.py`

## 1. Objective

Quantify the source-noise floor and required additional gain for a direct active MC stage ahead of the existing 41.412 dB MM/RIAA candidate. This defines a measurable noise target for the active tube alternative without inventing a tube-noise figure.

Affected requirements: PH-003/004, IN-003, SYS-002, PERF-006/012 and DATA-001.

## 2. Inputs and assumptions

| Cartridge | Reference output | Source resistance used |
|---|---:|---:|
| Denon DL-103 | 0.3 mV RMS at 1 kHz, 5 cm/s | 40 Ω at 1 kHz |
| Ortofon MC Quintet Red | 0.5 mV RMS at 1 kHz, 5 cm/s | 7 Ω DC resistance |

Assumptions:
- Temperature 293.15 K.
- Source impedances treated as purely resistive for the thermal-noise screen.
- System reference output 2.00 V RMS.
- Provisional line-stage gain +10.0 dB.
- Existing MM/RIAA gain +41.412 dB at 1 kHz.
- Active MC pre-gain is inserted ahead of the existing MM/RIAA chain.
- Noise sources are uncorrelated and compared at the input; no tube-noise, grid-current, hum, resistor-network, RIAA-weighting or bandwidth contribution is included.

The 2 V value is the project's S/N reference, not a required nominal phono output. The 10 dB line gain remains a G1 gain-budget assumption, not a frozen value.

## 3. Cartridge source thermal noise

[
e_{n,source}=sqrt{4kTR_s}
]

| Cartridge | Source noise density |
|---|---:|
| DL-103, 40 Ω proxy | 0.8047 nV/√Hz |
| Quintet Red, 7 Ω proxy | 0.3366 nV/√Hz |

The DL-103's 40 Ω is manufacturer electrical impedance at 1 kHz, not explicitly its DC winding resistance. The Ortofon 7 Ω is specified DC resistance. The resistive assumption is only a first-order comparison.

## 4. Active-stage noise limits

For uncorrelated source and amplifier noise, total noise power increases by:

[
Delta N=10log_{10}left(1+left(rac{e_{n,amp}}{e_{n,source}}ight)^2ight)
]

To limit the amplifier's added noise penalty to 1 dB:

[
e_{n,amp}leq e_{n,source}sqrt{10^{0.1}-1}
]

| Cartridge | Maximum active-stage input noise for 1 dB penalty | For 3 dB penalty |
|---|---:|---:|
| DL-103 | 0.4095 nV/√Hz | 0.8028 nV/√Hz |
| Quintet Red | 0.1713 nV/√Hz | 0.3358 nV/√Hz |

These are stringent design targets. They do not prove a tube stage cannot meet them, but no current project evidence supplies a validated ECC88/E88CC input-noise model or measurement at these source impedances. The Koren DC triode model cannot be used to claim noise performance.

## 5. Required additional gain

For a 2.00 V RMS system reference and +10.0 dB line gain:

[
V_{phono,target}=rac{2.00}{10^{10/20}}=0.63246 V_{RMS}
]

[
G_{phono}=20log_{10}left(rac{V_{phono,target}}{V_{cartridge}}ight)
]

| Cartridge | Required total phono gain | Additional gain ahead of 41.412 dB MM/RIAA chain |
|---|---:|---:|
| DL-103 | 66.48 dB | 25.07 dB |
| Quintet Red | 62.04 dB | 20.63 dB |

At these respective gains, both reference cartridges produce approximately 5.38 mV RMS at the input of the shared MM/RIAA chain. This is close to the 5.5 mV MM reference case. It is gain allocation only; no active-stage circuit, noise, distortion, overload or stability result is implied.

## 6. SUT comparison implications

The active-stage noise limits above can be compared with the first-order LL1941 loaded screen in `docs/archive/G2_LL1941_LOADED_MC_SUT_SCREEN_REV0_1.md`. A SUT reduces the following tube stage's input-referred noise when referred back to the cartridge by approximately the turns ratio, while adding winding DCR and secondary-load noise. The 1:32 option gives 6.02 dB more transformation of the following stage's input noise than 1:16, but its reflected cartridge load and phono-stage signal level must remain acceptable.

A fair comparison must integrate the cartridge's frequency-dependent impedance and the complete RIAA-weighted noise spectrum. The current flat-band resistive estimates are screening values only.

## 7. Engineering disposition and next work

- Keep direct active tube MC gain as a live alternative, but do not claim it is competitive until input-referred noise is calculated from a justified tube-noise model or measured.
- Use 0.409 nV/√Hz (DL-103) and 0.171 nV/√Hz (Quintet Red) as provisional 1 dB added-noise design screens, not approved requirements.
- Determine the actual cartridge population and acceptable phono S/N/noise criterion before choosing gain and loading.
- Develop an ECC88/E88CC candidate with explicit source impedance, grid-return network, cathode degeneration, heater arrangement and gain; calculate noise with a validated model or obtain manufacturer/measurement evidence.
- Check peak groove-velocity overload at the first active device and every subsequent stage. Volume attenuation downstream cannot correct phono-stage overload.
- Compare complete RIAA-weighted noise for active MC and LL1941 SUT, including transformer DCR, MM-stage noise, hum and power-supply coupling.

No LTspice/SPICE noise simulation, physical noise measurement, qualified safety review or G2 gate approval was performed.

## 8. Sources

- Denon DL-103 official owner manual: https://www.denon.com/on/demandware.static/-/Library-Sites-denon_apac_shared/default/dw78e89003/downloads/dl-103-owners-manual-global.pdf
- Ortofon MC Quintet Red official product page: https://ortofon.us/products/mc-quintet-red
- Existing project gain and SUT analyses: `docs/G2_MM_PHONO_STAGE_ANALYSIS.md`, `docs/G2_MC_TOPOLOGY_COMPARISON.md`, `docs/archive/G2_LL1941_LOADED_MC_SUT_SCREEN_REV0_1.md`.

**Evidence classification:** Cartridge specifications are manufacturer data. Thermal-noise and gain figures are analytical calculations. Source-resistance simplification and the 1 dB/3 dB added-noise limits are explicit assumptions/design screens. No tube noise or circuit performance is claimed.


## 9. Shared MM/RIAA gain correction — 2026-11-30

The MM/RIAA gain used for this budget is corrected from 41.34 dB to 41.412 dB after removing a double-counted 90 Ω E88CC follower source impedance. The required total phono gains and cartridge thermal-noise densities are unchanged. The additional active MC gain ahead of the MM chain is now 25.066 dB for the DL-103 and 20.629 dB for the Quintet Red. Each gives approximately 5.376 mV RMS at the MM-chain input for the 2 V system reference and provisional +10 dB line gain.


## 10. Candidate E88CC input-noise feasibility follow-on — 2026-11-30T23:10:12+02:00

The follow-on screen in docs/G2_ACTIVE_MC_E88CC_INPUT_NOISE_FEASIBILITY_REV0_1.md applies the Blencowe empirical average-triode model to the existing MM E88CC input operating point (Ia=1.6313 mA, gm=4.3784 mS). It estimates 4.683 nV/√Hz at 1 kHz and 0.55084 µV RMS EIN over 200 Hz–20 kHz.

This is substantially above the source-noise-based active-stage ceilings previously calculated for the DL-103 and Quintet Red. The present MM E88CC input section is therefore not a credible direct-active MC input under a 1–3 dB added-noise screen. This is not a rejection of all active tube MC topologies: a dedicated tube type, parallel sections or different operating point require a separate calculation and representative noise evidence. The result remains a literature-based average-tube estimate with material Koren gm/Q-point uncertainty; it is not JJ-specific measurement or an approved noise requirement.


## Proposed 50 kΩ phono output-load sensitivity — 2026-12-01

The existing 41.412 dB MM/RIAA gain assumes a 100 kΩ output load. The proposed 50 kΩ T-pad input termination reduces the calculated 1 kHz MM/RIAA gain to approximately 41.370 dB. The required total phono gains remain 66.48 dB (DL-103) and 62.04 dB (Quintet Red), but the additional gain ahead of the MM/RIAA chain becomes approximately 25.11 dB and 20.67 dB respectively. The change is only +0.042 dB and does not alter the active-stage input-noise ceilings in Section 4.

The 50 kΩ output termination is not approved, and the actual T-pad network noise is not included. The active MC stage remains unselected; no validated tube-noise model or measurement is available for a dedicated low-noise input device.
