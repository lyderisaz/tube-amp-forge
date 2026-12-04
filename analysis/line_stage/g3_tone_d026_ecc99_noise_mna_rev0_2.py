#!/usr/bin/env python3
"""Integrated RCA noise budget using JJ ECC99 datasheet capacitances.

Imports the integrated AC MNA from this directory. Includes T-pad and E88CC
buffer noise, tone/D-026 resistor and tube noise, and ECC99 output-stage
resistor noise. ECC99 intrinsic noise is shown under two generic Blencowe
coefficient sensitivities, not as an ECC99-specific validated model.
Requires Python 3, NumPy and SciPy.
"""
import numpy as np
from scipy.integrate import simpson

import g3_tone_d026_ecc99_integrated_mna_rev0_2 as ac

K_B = 1.380649e-23
TEMPERATURE_K = 290.0
F_LOW, F_HIGH, N_FREQ = 200.0, 20e3, 10001

# Maximum-volume T-pad equivalent at the E88CC grid.
T_PAD_RTH = 25e3
E88_GM, E88_IA, E88_SIGMA, E88_K = 11.143e-3, 12.007e-3, 0.6, 6.2e-14
E88_AV = 0.959813452183423

# ECC99 noise coefficients are not specified by JJ. These are sensitivity
# examples borrowed from the project's ECC83 and E88CC Blencowe screens.
ECC99_NOISE_CASES = {
    "ECC83 coefficient proxy": (1.0, 3.8e-14),
    "E88CC coefficient proxy": (0.6, 6.2e-14),
}


def a_weight_power(f):
    f = np.asarray(f, dtype=float)
    f2 = f*f
    ra = (12194.0**2 * f2**2) / (
        (f2+20.6**2) * np.sqrt((f2+107.7**2)*(f2+737.9**2))
        * (f2+12194.0**2)
    )
    f1 = 1000.0
    f12 = f1*f1
    ra1k = (12194.0**2 * f12**2) / (
        (f12+20.6**2) * np.sqrt((f12+107.7**2)*(f12+737.9**2))
        * (f12+12194.0**2)
    )
    return (ra/ra1k)**2


def integrate_psd(frequencies, psd):
    return (
        np.sqrt(simpson(psd, x=frequencies)),
        np.sqrt(simpson(psd * a_weight_power(frequencies), x=frequencies)),
    )


def upstream_noise(scenario):
    frequencies = np.geomspace(F_LOW, F_HIGH, N_FREQ)
    transfer = np.array([
        ac.closed_gain(f, 0.5, 0.5, scenario) for f in frequencies
    ])
    pad_input_psd = 4.0 * K_B * TEMPERATURE_K * T_PAD_RTH
    pad_buffer_output_psd = E88_AV**2 * pad_input_psd
    e88_grid_psd = (
        3.5e-20 * E88_GM / E88_SIGMA + E88_K * E88_IA**2 / frequencies
    ) / E88_GM**2
    e88_buffer_output_psd = E88_AV**2 * e88_grid_psd
    pad_output_psd = np.abs(transfer)**2 * pad_buffer_output_psd
    e88_output_psd = np.abs(transfer)**2 * e88_buffer_output_psd
    return integrate_psd(frequencies, pad_output_psd), integrate_psd(
        frequencies, e88_output_psd
    )


def tube_noise(scenario, ecc99_sigma, ecc99_k):
    frequencies = np.geomspace(F_LOW, F_HIGH, N_FREQ)
    transfers = np.zeros((5, N_FREQ), dtype=complex)
    for i, f in enumerate(frequencies):
        y, _, _, _ = ac.build_matrix(
            f, 0.5, 0.5, scenario, True, True, 0.0
        )
        rhs = np.zeros((ac.N_TOTAL, 5), dtype=complex)
        for j in range(5):
            rhs[27 + j, j] = 1.0
        solution = np.linalg.solve(y, rhs)
        transfers[:, i] = solution[ac.RCA_OUT, :]

    gm1, ia1 = 1.40449e-3, 0.77408e-3
    gm3, ia3 = 1.99931e-3, 2.00907e-3
    d026_psd = np.array([
        2.0 * (3.5e-20*gm1 + 3.8e-14*ia1**2/frequencies) / gm1**2,
        2.0 * (3.5e-20*gm1 + 3.8e-14*ia1**2/frequencies) / gm1**2,
        2.0 * (3.5e-20*gm3 + 3.8e-14*ia3**2/frequencies) / gm3**2,
    ])
    ecc99_psd_single = (
        3.5e-20 * ac.GM_ECC99 / ecc99_sigma
        + ecc99_k * ac.IA_ECC99**2 / frequencies
    ) / ac.GM_ECC99**2
    source_psd = np.vstack((d026_psd, ecc99_psd_single, ecc99_psd_single))
    output_psd = np.abs(transfers)**2 * source_psd
    unweighted = np.sqrt(np.array([
        simpson(output_psd[j], x=frequencies) for j in range(5)
    ]))
    weighted = np.sqrt(np.array([
        simpson(output_psd[j] * a_weight_power(frequencies), x=frequencies)
        for j in range(5)
    ]))
    return unweighted, weighted


def resistor_specs(frequency, scenario, bass=0.5, treble=0.5):
    s = 1j * 2.0 * np.pi * frequency
    rstop = scenario["grid_stopper"]
    z_c = 1.0 / (s * ac.C_COUPLING)
    z_fb = ac.R_FEEDBACK + 1.0 / (s * ac.C_FEEDBACK)
    return (
        # Passive tone network.
        ("tone R1", 0, 1, ac.R1, complex(ac.R1)),
        ("bass pot upper", 1, 3, ac.R2*bass, complex(ac.R2*bass)),
        ("bass pot lower", 3, 2, ac.R2*(1-bass), complex(ac.R2*(1-bass))),
        ("tone R3", 2, None, ac.R3, complex(ac.R3)),
        ("tone R4", 3, 6, ac.R4, complex(ac.R4)),
        ("tone R5", 6, None, ac.R5, complex(ac.R5)),
        ("treble pot upper", 4, 6, ac.R6*treble, complex(ac.R6*treble)),
        ("treble pot lower", 6, 5, ac.R6*(1-treble), complex(ac.R6*(1-treble))),
        # D-026 resistors.
        ("D026 P1 plate", ac.P1, None, ac.RA, complex(ac.RA)),
        ("D026 K1 cathode", ac.K1, None, ac.RK_GAIN, complex(ac.RK_GAIN)),
        ("D026 P2 plate", ac.P2, None, ac.RA, complex(ac.RA)),
        ("D026 K2 cathode", ac.K2, None, ac.RK_GAIN, complex(ac.RK_GAIN)),
        ("D026 K3 cathode", ac.K3, None, ac.RK_FOLLOWER, complex(ac.RK_FOLLOWER)),
        ("D026 G1 return", ac.G1, None, ac.R_GRID_D026, complex(ac.R_GRID_D026)),
        ("D026 G2 return", ac.G2, None, ac.R_GRID_D026, complex(ac.R_GRID_D026)),
        ("D026 G3 return", ac.G3, None, ac.R_GRID_D026, complex(ac.R_GRID_D026)),
        ("D026 feedback", ac.D_OUT, ac.K1, ac.R_FEEDBACK, z_fb),
        ("D026 input stopper", 6, ac.G1, rstop, rstop + z_c),
        ("D026 G2 stopper", ac.P1, ac.G2, rstop, rstop + z_c),
        ("D026 G3 stopper", ac.P2, ac.G3, rstop, rstop + z_c),
        # ECC99 RCA output-stage input and cathode network.
        ("ECC99 grid return", ac.D_OUT, None, ac.R_ECC99_GRID, complex(ac.R_ECC99_GRID)),
        ("ECC99 grid stopper 1", ac.D_OUT, ac.EG1, ac.R_ECC99_STOP, complex(ac.R_ECC99_STOP)),
        ("ECC99 grid stopper 2", ac.D_OUT, ac.EG2, ac.R_ECC99_STOP, complex(ac.R_ECC99_STOP)),
        ("ECC99 cathode ballast 1", ac.EK1, ac.EK_COMMON, ac.R_ECC99_BALLAST, complex(ac.R_ECC99_BALLAST)),
        ("ECC99 cathode ballast 2", ac.EK2, ac.EK_COMMON, ac.R_ECC99_BALLAST, complex(ac.R_ECC99_BALLAST)),
        ("ECC99 common cathode resistor", ac.EK_COMMON, None, ac.R_ECC99_K_COMMON, complex(ac.R_ECC99_K_COMMON)),
    )


def resistor_noise(scenario):
    frequencies = np.geomspace(F_LOW, F_HIGH, N_FREQ)
    labels = [x[0] for x in resistor_specs(frequencies[0], scenario)]
    psd_out = np.zeros((len(labels), N_FREQ))
    for i, f in enumerate(frequencies):
        y, _, _, _ = ac.build_matrix(f, 0.5, 0.5, scenario, True, True, 0.0)
        specs = resistor_specs(f, scenario)
        rhs = np.zeros((ac.N_TOTAL, len(specs)), dtype=complex)
        source_psd = np.zeros(len(specs))
        for j, (_, a, b, resistance, z_total) in enumerate(specs):
            if a is not None:
                rhs[a, j] += 1.0
            if b is not None:
                rhs[b, j] -= 1.0
            source_psd[j] = 4.0 * K_B * TEMPERATURE_K * resistance / abs(z_total)**2
        solution = np.linalg.solve(y, rhs)
        psd_out[:, i] = np.abs(solution[ac.RCA_OUT, :])**2 * source_psd
    unweighted = np.sqrt(np.array([
        simpson(psd_out[j], x=frequencies) for j in range(len(labels))
    ]))
    weighted = np.sqrt(np.array([
        simpson(psd_out[j] * a_weight_power(frequencies), x=frequencies)
        for j in range(len(labels))
    ]))
    return labels, unweighted, weighted


def external_load_noise(scenario):
    frequencies = np.geomspace(F_LOW, F_HIGH, N_FREQ)
    z_out = np.array([ac.output_impedance(f, scenario) for f in frequencies])
    z_loaded = 1.0 / (1.0 / z_out + 1.0 / ac.R_RCA_LOAD)
    current_psd = 4.0 * K_B * TEMPERATURE_K / ac.R_RCA_LOAD
    voltage_psd = current_psd * np.abs(z_loaded)**2
    return integrate_psd(frequencies, voltage_psd)

def e88_cathode_resistor_noise(scenario):
    """6.8 kOhm E88CC cathode resistor Norton noise at the buffer output."""
    frequencies = np.geomspace(F_LOW, F_HIGH, N_FREQ)
    transfer = np.zeros(N_FREQ, dtype=complex)
    for i, f in enumerate(frequencies):
        y, _, _, _ = ac.build_matrix(f, 0.5, 0.5, scenario, True, True, 0.0)
        rhs = np.zeros(ac.N_TOTAL, dtype=complex)
        rhs[ac.T_SOURCE] = 1.0  # 1 A Norton current at the buffer output node
        transfer[i] = np.linalg.solve(y, rhs)[ac.RCA_OUT]
    current_psd = 4.0 * K_B * TEMPERATURE_K / 6.8e3
    return integrate_psd(frequencies, np.abs(transfer)**2 * current_psd)


def main():
    scenarios = {
        "nominal": dict(grid_stopper=1e3, node_stray=5e-12,
                        output_stage_stray=5e-12),
        "stress": dict(grid_stopper=4.7e3, node_stray=15e-12,
                       output_stage_stray=15e-12),
    }
    for name, scenario in scenarios.items():
        load_u, load_a = external_load_noise(scenario)
        pad, e88 = upstream_noise(scenario)
        labels, res_u, res_a = resistor_noise(scenario)
        e88_cathode_u, e88_cathode_a = e88_cathode_resistor_noise(scenario)
        tone_res = np.linalg.norm(res_a[:8])
        d026_res = np.linalg.norm(res_a[8:20])
        ecc99_res = np.linalg.norm(res_a[20:])
        res_total = np.linalg.norm(res_a)
        print(f"\n{name.upper()} — 290 K, 200 Hz–20 kHz, RCA output")
        print(f"  T-pad resistor noise: {pad[1]*1e6:.5f} uV A")
        print(f"  E88CC buffer intrinsic noise: {e88[1]*1e6:.5f} uV A")
        print(f"  E88CC 6.8 kOhm cathode resistor noise: {e88_cathode_a*1e6:.5f} uV A")
        print(f"  Tone-network resistor RSS: {tone_res*1e6:.5f} uV A")
        print(f"  D-026 resistor RSS: {d026_res*1e6:.5f} uV A")
        print(f"  ECC99 output-stage resistor RSS: {ecc99_res*1e6:.5f} uV A")
        print(f"  D-026 tube RSS: {np.linalg.norm(tube_noise(scenario, 1.0, 3.8e-14)[1][:3])*1e6:.5f} uV A")
        for label, (sigma, k) in ECC99_NOISE_CASES.items():
            tu_u, tu_a = tube_noise(scenario, sigma, k)
            d026_tube = np.linalg.norm(tu_a[:3])
            ecc99_tube = np.linalg.norm(tu_a[3:])
            total_a = np.sqrt(
                pad[1]**2 + e88[1]**2 + res_total**2
                + d026_tube**2 + ecc99_tube**2 + e88_cathode_a**2
            )
            total_u = np.sqrt(
                pad[0]**2 + e88[0]**2 + np.linalg.norm(res_u)**2
                + np.linalg.norm(tu_u)**2 + e88_cathode_u**2
            )
            measured_a = np.hypot(total_a, load_a)
            print(f"  ECC99 tube sensitivity {label}: {ecc99_tube*1e6:.5f} uV A")
            print(f"    modeled device partial: {total_a*1e6:.5f} uV A; "
                  f"{total_u*1e6:.5f} uV unweighted")
            print(f"    with external 10 kOhm load thermal noise: {measured_a*1e6:.5f} uV A")
        for label, value in zip(labels, res_a):
            print(f"    {label:30s}: {value*1e6:.5f} uV A")
    print(f"\nExternal 10 kOhm load noise alone: {load_a*1e6:.5f} uV A "
          f"(reported separately, not counted as device noise).")
    print("Excluded: E88CC grid-stopper/contact and bias-reference network noise, wiper/contact noise, "
          "PSU/heater/layout noise, noise below 200 Hz and XLR path.")
    print("No SPICE noise simulation, physical measurement or safety review.")


if __name__ == "__main__":
    main()
