#!/usr/bin/env python3
"""Partial MC phono + G3/D-026 noise budget at the internal D-026 output.

Combines the existing SUT/MM partial noise calculation with the G3 pre-output
partial noise model. The phono-output noise is propagated by the 1 kHz scalar
T-pad/buffer/tone/D-026 transfer; the combined MNA response envelope is used
for a conservative gain-bound. This is NOT a complete noise or PERF-006 result.
"""
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parents[1] / "line_stage"))

import sut_integrated_partial_noise as mc
import g3_preoutput_partial_noise_budget_mna as pre

OUTPUT_LOAD = 100e3
T_PAD_GAIN = 0.5
LINE_RESPONSE_MIN_DB = -0.2376
LINE_RESPONSE_MAX_DB = 0.1107
SCENARIOS = {
    "nominal": dict(grid_stopper=1e3, node_stray=5e-12,
                    output_capacitance=10e-12),
    "stress": dict(grid_stopper=4.7e3, node_stray=15e-12,
                   output_capacitance=50e-12),
}


def g3_preoutput_noise_uV(scenario):
    base = pre.base
    tube_u, _ = base.tube_noise(scenario)
    _, resistor_u, _ = base.resistor_noise(scenario)
    pad, e88 = pre.upstream_noise(scenario)
    return float(np.sqrt(
        np.linalg.norm(tube_u)**2 + np.linalg.norm(resistor_u)**2
        + pad[0]**2 + e88[0]**2
    ) * 1e6)


def buffer_to_d026_gain_1k(scenario):
    base = pre.base
    y = base.build_matrix(1000.0, scenario, bass=0.5, treble=0.5)
    rhs = np.zeros(base.N_AUX, dtype=complex)
    rhs[base.T_SOURCE] = 1.0 / base.R_BUFFER_OUT
    return abs(np.linalg.solve(y, rhs)[base.OUT])


def main():
    frequencies = np.geomspace(mc.F_MIN, mc.F_MAX, mc.POINTS)
    common = mc.common_noise_groups(frequencies, OUTPUT_LOAD)
    g3_nom = g3_preoutput_noise_uV(SCENARIOS["nominal"])
    g3_stress = g3_preoutput_noise_uV(SCENARIOS["stress"])
    h_buffer = buffer_to_d026_gain_1k(SCENARIOS["nominal"])
    transfer = T_PAD_GAIN * pre.E88_AV * h_buffer
    low_transfer = transfer * 10.0**(LINE_RESPONSE_MIN_DB / 20.0)
    high_transfer = transfer * 10.0**(LINE_RESPONSE_MAX_DB / 20.0)

    print(f"1 kHz buffer-output to D-026 output gain: {h_buffer:.8f} V/V")
    print(f"Phono-output to D-026 output scalar: {transfer:.8f} V/V")
    print(f"G3 pre-output partial noise: nominal={g3_nom:.4f}, "
          f"stress={g3_stress:.4f} uV RMS")
    print("Cartridge,ratio,target,phono_noise_uV,D026_phono_noise_uV,"
          "D026_total_nominal_uV,D026_total_stress_uV,"
          "D026_total_bound_low_uV,D026_total_bound_high_uV,"
          "signal_D026_Vrms,partial_SNR_nominal_dB")

    for cartridge, ratio in mc.CASES:
        for target, secondary in mc.LOAD_CASES[ratio]:
            rth, voc, _ = mc.sut_equivalent(cartridge, ratio, secondary)
            input_spectra, _ = mc.calculate_input_noise(
                rth, frequencies, OUTPUT_LOAD, secondary
            )
            input_uV = [float(x * 1e6) for x in input_spectra]
            input_total = float(np.sqrt(sum(x*x for x in input_uV)))
            phono_noise = float(np.sqrt(
                common[0]**2 + common[1]**2 + common[2]**2
                + common[3]**2 + input_total**2
            ))
            hgrid = mc.signal_transfer_to_grid(
                1000.0, rth, secondary
            )
            signal_phono = abs(
                voc * hgrid * mc.stage_transfer(1000.0, OUTPUT_LOAD)
            )
            phono_noise_d = phono_noise * transfer
            total_nom = float(np.hypot(phono_noise_d, g3_nom))
            total_stress = float(np.hypot(phono_noise_d, g3_stress))
            total_low = float(np.hypot(phono_noise * low_transfer, g3_nom))
            total_high = float(np.hypot(phono_noise * high_transfer, g3_stress))
            signal_d = signal_phono * transfer
            snr = 20.0 * np.log10(signal_d / (total_nom * 1e-6))
            invalid = cartridge == "Denon DL-103" and target == 40
            label = f"{target:.0f}" + ("*" if invalid else "")
            print(
                f"{cartridge},1:{ratio},{label},{phono_noise:.4f},"
                f"{phono_noise_d:.4f},{total_nom:.4f},{total_stress:.4f},"
                f"{total_low:.4f},{total_high:.4f},{signal_d:.6f},{snr:.3f}"
            )


if __name__ == "__main__":
    main()
