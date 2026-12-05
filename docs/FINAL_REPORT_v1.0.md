# Tube Amp Forge — Fork Restructure and Verification: Final Report v1.0

Date: 2026-12-05 · Repository: lyderisaz/tube-amp-forge (fork of andzi/tube-amp-forge) · Merged PRs: #1–#4

## 1. Outcome

The fork is restructured, its analysis scripts run, its KiCad CI is green, and the D-026 feasibility numbers reproduce from code. The G5/G6 safety review is deliberately out of scope (section 5).

## 2. Delivered

| Area | Result |
|---|---|
| Repository | Docs re-indexed (`docs/INDEX_v0.1.md`), superseded REV0_1 files moved to `docs/archive/`, README start section and status rewritten, MIT LICENSE with safety notice, broken datasheet link fixed, `.gitignore` updated. |
| Analysis scripts | Six real runtime bugs fixed (wrong variable in the ECC99 follower screen, restored Monte Carlo capacitor line, tuple-unpack errors in two D-026 noise scripts, a missing import and a wrong spectra expression in the noise/phono scripts, a renamed module import) plus the THD helper call in the feasibility screen. |
| KiCad CI | Legacy KiCad 5 `.sch` could not be netlisted (silently 0 nets). Generator rewritten to emit native `.kicad_sch`, a `TAF.kicad_sym` library, `sym-lib-table` and `.kicad_pro`. Workflow pins KiCad 10.0.8, exports the netlist (26 nets), checks pin-level connectivity, runs ERC and gates on ERC errors (0). Library warnings cleared. |
| D-026 feasibility | Documented solver bracket reproduced: 5.286 V RMS solves (16.234 V output, 0.04274 % THD), 5.287 V fails. |

## 3. Findings and decisions

1. **Source-level reference.** The documented 1.746541 V source reference for the 5 V RCA point is not reproducible. Current code needs **1.676977 V** at the same 0.395661 V D-026 grid (chain 0.5 × 0.959813 × 0.491631 = 0.235937 V/V). The code-derived value is adopted, because it needs more attenuation.
2. **Attenuation.** Worst case (Quintet Red 1:32 / 500 Ω, 9.2737 V) needs at least **14.85 dB** (was 14.50 dB). The full table is in section 7 of `G2_G3_PHONO_TO_LINE_SOURCE_LEVEL_INTERFACE_REV0_1.md`.
3. **Solver boundary.** Bisection gives 1.197620 V RMS at the D-026 grid, i.e. **5.076 V** source at the adopted gain (5.2866 V at the legacy ratio). Only the Quintet Red 1:32 stress cases exceed it. It is a numerical-domain boundary, not a validated limit.

## 4. Verification status

- Reproduced exactly: line-stage THD figures; D-026 5.286/5.287 V bracket; Quintet Red 1:32 / 500 Ω grid drive 2.1009 V.
- CI: native schematic generated, netlist 26 nets, ERC errors 0 (run 47450721804 on main).
- Not reproduced: the original documented gain model behind 1.746541 V (unrecoverable).
- Analyses are 1 kHz quasi-static screens, not SPICE and not measurements.

## 5. Out of scope and open

- **G5/G6 safety review** (power supply, mains/HV safety, EMC): requires a qualified reviewer, bench measurement and a market/conformity decision. Not claimed closed.
- Cascade solver start-point/bounds robustness (continuation or better initial guesses) is unaddressed.
- One accepted ERC warning: isolated pin label `PHONO_SIG_GND_TRUNK` (design intent).
- No physical validation, SPICE or hardware test is claimed anywhere.
