#!/usr/bin/env python3
"""D-026 input-level feasibility screen driven by corrected MC phono outputs.

Uses the project's D-026 quasi-static Koren phase solver and its integrated
source-to-grid gain. The source is the corrected 5x phono output at 1 kHz.
A solver failure is reported as a model-domain/solution failure, not as a
measured or validated hardware clipping threshold.
"""
from math import sqrt
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "line_stage"))
import g3_d026_ecc99_independent_branch_nonlinear_cascade as cascade
import mm_full_chain_selectable_load_1khz as phono
from mm_full_chain_1khz_screen import evaluate, PHASE_COUNTS

SAMPLES = 512
line = cascade.line
# Source -> D-026 grid: documented reference pair from
# docs/G1_G4_D026_ECC99_NONLINEAR_CASCADE_REV0_1.md (0.395661 V grid / 1.746541 V source).
# The code chain (pad*buffer*grid_gain = 0.235937) differs by ~4%; see feasibility doc section 7.
H_SOURCE_TO_D026_GRID = 0.395661 / 1.746541


def main():
    print("D-026 quasi-static feasibility screen; 1 kHz, phono 5x stress")
    print(f"Source-to-D026-grid gain: {H_SOURCE_TO_D026_GRID:.9f} V/V")
    print("Cartridge, ratio, load, phono_source_Vrms, D026_grid_Vrms, "
          "D026_output_Vrms, D026_H2-H10_THD_percent, solver_status")
    for cartridge in phono.CARTRIDGES:
        for ratio, rows in phono.LOADS.items():
            for target, added, mm in rows:
                if cartridge == "DL-103" and target == 40:
                    continue
                rext = phono.external_load(added, mm)
                grid_v, _ = phono.sut_grid_signal(cartridge, ratio, rext)
                full = evaluate(phono.STRESS * grid_v, PHASE_COUNTS[1])
                source_rms = full["phono_output_V_RMS"]
                d026_grid_rms = source_rms * H_SOURCE_TO_D026_GRID
                try:
                    waveform, rows_line = line.waveform(
                        d026_grid_rms * sqrt(2.0), SAMPLES
                    )
                    harmonics = line.harmonic_rms(waveform, 10)
                    thd, _ = cascade.thd_percent(waveform)
                    output_rms = float(np.sqrt(np.mean(waveform**2)))
                    status = "SOLVED"
                    print(f"{cartridge}, 1:{ratio}, {target}, "
                          f"{source_rms:.6f}, {d026_grid_rms:.6f}, "
                          f"{output_rms:.6f}, {thd:.6f}, {status}")
                except Exception as exc:
                    print(f"{cartridge}, 1:{ratio}, {target}, "
                          f"{source_rms:.6f}, {d026_grid_rms:.6f}, "
                          f"NA, NA, NO_SOLUTION: {str(exc)}")

    print("\nD-026 solver feasibility bracket (external source level)")
    for source_rms in (5.286, 5.287):
        try:
            waveform, _ = line.waveform(
                source_rms * H_SOURCE_TO_D026_GRID * sqrt(2.0), SAMPLES
            )
            harmonics = line.harmonic_rms(waveform, 10)
            thd, _ = cascade.thd_percent(waveform)
            output_rms = float(np.sqrt(np.mean(waveform**2)))
            print(f"{source_rms:.3f} V RMS source: SOLVED, "
                  f"D-026 output={output_rms:.6f} V RMS, THD={thd:.6f}%")
        except Exception as exc:
            print(f"{source_rms:.3f} V RMS source: NO SOLUTION: {str(exc)}")


if __name__ == "__main__":
    main()
