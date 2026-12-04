#!/usr/bin/env python3
"""Corrected E96 MC phono -> D-026 -> independent ECC99 RCA cascade.

Reuses the existing nonlinear D-026/ECC99 cascade and corrected four-triode
phono solver. The source is each corrected 5x cartridge-output phono result.
Quintet 1:32 cases may fail in the D-026 solver domain; failures are reported,
not converted into guessed output values. This is NOT SPICE.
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
H_SOURCE_TO_D026_GRID = cascade.source_to_line_grid_gain()
QP = cascade.ecc.q_point()


def run_case(cartridge, ratio, target, added, mm):
    rext = phono.external_load(added, mm)
    grid_v, zcart = phono.sut_grid_signal(cartridge, ratio, rext)
    phono_result = evaluate(phono.STRESS * grid_v, PHASE_COUNTS[1])
    source_rms = phono_result["phono_output_V_RMS"]
    d026_grid_rms = source_rms * H_SOURCE_TO_D026_GRID
    line_out, line_rows, rca_out, grid, cathode, current, _ = cascade.cascade(
        d026_grid_rms * sqrt(2.0), SAMPLES, QP
    )
    d026_thd, _ = cascade.thd_percent(line_out)
    rca_thd, _ = cascade.thd_percent(rca_out)
    output_rms = float(np.sqrt(np.mean(rca_out**2)))
    d026_rms = float(np.sqrt(np.mean(line_out**2)))
    vgk = grid - cathode
    plate_power = (cascade.ecc.BPLUS - cathode) * current
    return {
        "source_rms": source_rms,
        "d026_grid_rms": d026_grid_rms,
        "d026_output_rms": d026_rms,
        "d026_thd": d026_thd,
        "rca_output_rms": output_rms,
        "rca_thd": rca_thd,
        "vgk_min": float(vgk.min()),
        "vgk_max": float(vgk.max()),
        "current_max_mA": float(current.max() * 1e3),
        "plate_power_max_W": float(plate_power.max()),
        "zcart": zcart,
    }


def main():
    print("Phono -> D-026 -> independent ECC99 RCA; 1 kHz, 5x cartridge stress")
    print(f"Source-to-D026-grid gain={H_SOURCE_TO_D026_GRID:.9f} V/V")
    print("Cartridge,ratio,load,phono_Vrms,D026_grid_Vrms,D026_out_Vrms,"
          "D026_THD_percent,RCA_out_Vrms,RCA_THD_percent,ECC99_Vgk_min,"
          "ECC99_Vgk_max,ECC99_Imax_mA,ECC99_Pdmax_W")
    highest = None
    for cartridge in phono.CARTRIDGES:
        for ratio, rows in phono.LOADS.items():
            for target, added, mm in rows:
                if cartridge == "DL-103" and target == 40:
                    continue
                try:
                    r = run_case(cartridge, ratio, target, added, mm)
                    z = r["zcart"]
                    print(
                        f"{cartridge},1:{ratio},{target},{r['source_rms']:.6f},"
                        f"{r['d026_grid_rms']:.6f},{r['d026_output_rms']:.6f},"
                        f"{r['d026_thd']:.6f},{r['rca_output_rms']:.6f},"
                        f"{r['rca_thd']:.6f},{r['vgk_min']:.6f},"
                        f"{r['vgk_max']:.6f},{r['current_max_mA']:.6f},"
                        f"{r['plate_power_max_W']:.6f}"
                    )
                    if cartridge == "Quintet Red" and ratio == 16 and target == 500:
                        highest = (cartridge, ratio, target, added, mm)
                except Exception as exc:
                    print(f"{cartridge},1:{ratio},{target},NO_D026_SOLUTION,"
                          f"{str(exc)}")

    if highest is not None:
        cartridge, ratio, target, added, mm = highest
        rext = phono.external_load(added, mm)
        grid_v, _ = phono.sut_grid_signal(cartridge, ratio, rext)
        source_rms = evaluate(
            phono.STRESS * grid_v, PHASE_COUNTS[1]
        )["phono_output_V_RMS"]
        for samples in (512, 1024):
            line_out, _, rca_out, _, _, _, _ = cascade.cascade(
                source_rms * H_SOURCE_TO_D026_GRID * sqrt(2.0),
                samples, QP
            )
            thd, _ = cascade.thd_percent(rca_out)
            print(f"CONVERGENCE {samples} phases: RCA="
                  f"{np.sqrt(np.mean(rca_out**2)):.9f} Vrms, "
                  f"H2-H10 THD={thd:.9f}%")


if __name__ == "__main__":
    main()
