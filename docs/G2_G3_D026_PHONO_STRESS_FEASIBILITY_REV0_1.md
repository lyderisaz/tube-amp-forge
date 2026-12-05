# G2/G3 — D-026 Feasibility Screen with Corrected MC Phono Stress Levels

**Revision:** 0.1  
**Recorded:** 2026-12-02  
**Status:** Preliminary nonlinear-model feasibility finding; not a validated overload limit  
**Affected requirements:** PH-003, PERF-003, PERF-011; G2/G3 interface  
**Calculation:** `analysis/phono/phono_to_line_d026_feasibility_screen.py`

## 1. Objective

Check whether the existing D-026 quasi-static nonlinear phase solver can find an operating solution when driven at maximum volume by the corrected 5× MC phono stress outputs. This follows the source-level comparison in `docs/G2_G3_PHONO_TO_LINE_SOURCE_LEVEL_INTERFACE_REV0_1.md`.

## 2. Model and reference

- D-026 source-to-grid gain at 1 kHz, maximum volume / flat tone: 0.226539772 V/V, derived from the existing combined tone/D-026 MNA and the 1.746541 V source / 0.395661 V D-026-grid reference in `docs/G1_G4_D026_ECC99_NONLINEAR_CASCADE_REV0_1.md`.
- D-026 output-stage input load set to 975 kΩ, matching the two 1.95 MΩ ECC99 grid returns in the existing nonlinear cascade.
- D-026 phase solver: existing third-party ECC83S Koren model, global-feedback two-stage gain section plus follower.
- 512 phase samples at 1 kHz.
- Phono source levels: corrected four-triode phono outputs at the 5× cartridge-output stress point.

The solver uses bounded cathode-node variables and does not model physical grid current, tube spread, parasitic capacitances or clipping recovery.

## 3. Result

The D-026 solver remains able to find a phase solution for the DL-103 1:16 / 100 Ω case (1.980 V RMS phono source; 0.4486 V RMS at the D-026 grid). At the highest evaluated Quintet Red / 1:32 / 500 Ω case, the phono source is 9.2737 V RMS and the D-026 grid drive is approximately 2.1009 V RMS. The phase solver fails to find a solution at one or more phases; the first gain-stage cathode variable reaches its 0.1 V lower bound and the residual remains above the solver acceptance threshold.

A separate amplitude sweep of the same D-026 model found:
- 5.286 V RMS external source input: solver still converges at 512 phases, with approximately 16.234 V RMS D-026 output and 0.04274% H2–H10 THD.
- 5.287 V RMS external source input: solver fails at one or more phases, with the first gain-stage cathode variable pinned at its 0.1 V lower bound.

This narrow numerical transition is a solver/model-domain boundary for the stated implementation. It is **not** a validated maximum input level, clipping threshold, safe operating limit or hardware failure point. It is also well above the source level (1.746541 V RMS) used for the existing 5 V RCA characterization, which itself is the more conservative reproducible system reference.

## 4. Engineering interpretation

1. The 1:32 Quintet Red 40/100/500 Ω 5× cases (7.89–9.27 V RMS phono source) lie beyond the demonstrated D-026 solver-feasibility range at maximum volume. They cannot be treated as acceptable maximum-volume overload cases on the present evidence.
2. The 1:16 Quintet Red 5× cases (3.76–4.62 V RMS) are below the observed solver-feasibility boundary but exceed the source level used for the 5 V RCA characterization. The D-026 and ECC99 cascade must be evaluated at the actual level or the volume must be attenuated.
3. The DL-103 1:32 / 500 Ω case (5.25 V RMS) lies close to the observed solver transition; component/tube/model margin is unknown.
4. The volume control can attenuate the source, but this does not remove the need to establish the maximum-volume overload envelope for the phono and line stages separately.

## 5. Limitations and required work

- The solver transition depends on its current 0.1 V lower bound and 1e−8 residual criterion. A different solver, initial guess or model parameter set may move the numerical boundary.
- The result is a quasi-static 1 kHz Koren calculation, not SPICE or a transient simulation.
- The ECC99 RCA output stage is not included in this feasibility run. D-026 output levels above the existing 5.365 V RMS reference are not evidence that the ECC99 output stage can reproduce them.
- No grid-current law, tube spread, ageing, coupling-capacitor dynamics, parasitic capacitance, power-supply impedance or recovery behavior is modeled.
- No physical measurement, transformer test, safety review or performance verification was performed.

**Disposition:** retain as a model-domain warning. Run a full nonlinear D-026 + ECC99 cascade at the actual phono-source levels, with the exact source impedance, volume code and tube/output-load candidate. Do not infer a maximum-volume overload rating from this screen.

## 6. Upstream input-network correction — 2026-12-02

The LL1941 1:16 / 100 Ω DL-103 phono source used in Section 3 (1.9801 V RMS) is superseded by the corrected 49.3 kΩ connector-resistor model: the recalculated 5× phono source is 1.9951 V RMS, corresponding to 0.4520 V RMS at the D-026 grid using the same 0.226539772 V/V small-signal interface gain. The former 1:16/100 Ω source-level solver result must not be quoted as a rerun at the corrected level. The corrected level remains below the previously observed 5.286 V RMS external-source solver-feasibility boundary, but the fresh phase-solver run at 1.9951 V RMS was performed on 2026-12-05 and solves (Section 7).

The 1:16 Quintet Red / 40 Ω and 100 Ω and 1:32 Quintet Red / 40 Ω phono source levels also changed slightly. Their previous D-026 solver findings are superseded for those exact cases until rerun. The 1:32 Quintet Red / 100 Ω and 500 Ω and the 1:16 / 500 Ω cases retain their prior upstream source levels.

This is an upstream model correction, not evidence of physical overload or safety. No D-026 re-simulation, SPICE run or hardware test is claimed.

## 7. Reproduction check — 2026-12-05

Script: `analysis/phono/phono_to_line_d026_feasibility_screen.py` (gain anchored to the reference pair above: 0.395661 / 1.746541 = 0.226539772 V/V).

- Reproduced: 5.286 V RMS source solves (D-026 output 16.234287 V RMS, H2–H10 THD 0.042739 %); 5.287 V RMS fails (`gtol`, first cathode variable at its 0.1 V bound).
- Reproduced: Quintet Red 1:32 / 500 Ω grid drive 2.1009 V RMS at 9.2737 V RMS source; phase solve fails for that case.
- Corrected-level run, DL-103 1:16 / 100 Ω (1.995149 V RMS source): 0.451981 V RMS grid, 6.128895 V RMS output, 0.014485 % THD, solved.
- Open model gap, traced 2026-12-05: the current code (`g3_d026_ecc99_nonlinear_cascade.py`) reproduces the 5 V RCA point with D-026 grid 0.395661 V RMS, but requires a source of **1.676977 V RMS**, not the documented 1.746541 V. The code chain is pad 0.5 × E88 buffer 0.959813 × line-grid gain 0.491631 = 0.235937 V/V. The documented ratio implies a line-grid gain of 0.47205, which no scenario of the current MNA reproduces (stray/stopper variants give 0.4916–0.4922). The 1.746541 V reference (also used for the 14.50 dB attenuation in `G2_G3_PHONO_TO_LINE_SOURCE_LEVEL_INTERFACE_REV0_1.md`) therefore comes from an earlier, unrecoverable gain model and is ~4% above the current-code value. Decision (2026-12-05): 1.676977 V is adopted as the reference (more attenuation required); the interface doc section 7 carries the re-derived attenuation table. The feasibility sweep keeps the 0.226539772 V/V ratio so the documented 5.286 V boundary stays reproducible. The solver boundary in terms of source volts shifts by the same ~4% if the code gain is used.
- Solver boundary remains a numerical-domain boundary, not a validated limit.

## 8. Boundary in the adopted reference — 2026-12-05

Bisection of the same D-026 solver gives a boundary at **1.197620 V RMS at the D-026 grid** (the quantity that actually sets it). In source volts this is 5.2866 V with the legacy 0.226539772 V/V ratio, and **5.0760 V RMS** with the code-derived chain gain 0.235937 V/V (adopted reference, section 7 of the interface doc). Relative to the adopted reference, only Quintet Red 1:32 cases (7.89–9.27 V) exceed it; all other evaluated 5× stress points lie below. Still a numerical-domain boundary, not a validated limit.
