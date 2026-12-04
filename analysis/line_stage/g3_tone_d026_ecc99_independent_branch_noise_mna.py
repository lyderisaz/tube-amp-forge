#!/usr/bin/env python3
"""Integrated noise screen for G3 + D-026 + independent-branch ECC99 RCA.

Noise is propagated to the RCA connector using the independent-branch MNA.
ECC99 intrinsic noise uses generic Blencowe coefficient sensitivities only.
Requires Python 3, NumPy and SciPy. This is not SPICE or measurement.
"""
import numpy as np
from scipy.integrate import simpson

import g3_tone_d026_ecc99_independent_branch_mna as ac

K_B = 1.380649e-23
TEMP_K = 290.0
F_LOW, F_HIGH, N_FREQ = 200.0, 20e3, 10001
F_REF_LOW = 20.0

T_PAD_RTH = 25e3
E88_GM, E88_IA, E88_SIGMA, E88_K = 11.143e-3, 12.007e-3, 0.6, 6.2e-14
E88_AV = 0.959813452183423
ECC99_GM, ECC99_IA = 9.667e-3, 17.914735029068315e-3
ECC99_NOISE_CASES = {
    "ECC83 coefficient proxy": (1.0, 3.8e-14),
    "E88CC coefficient proxy": (0.6, 6.2e-14),
}


def a_weight_power(frequency):
    f = np.asarray(frequency, dtype=float)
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
        np.sqrt(simpson(psd*a_weight_power(frequencies), x=frequencies)),
    )


def resistor_specs(frequency, scenario):
    s = 1j*2.0*np.pi*frequency
    rstop = scenario["grid_stopper"]
    zc = 1.0/(s*ac.C_COUPLING)
    zfb = ac.R_FEEDBACK + 1.0/(s*ac.C_FEEDBACK)
    zout = ac.R_ECC99_ISO + 1.0/(s*ac.C_ECC99_OUT_EACH)
    rg = ac.R_ECC99_GRID_EACH
    return (
        # Passive tone network.
        ("tone R1", ac.T_SOURCE, ac.BASS_TOP, ac.R1, complex(ac.R1)),
        ("bass pot upper", ac.BASS_TOP, ac.BASS_WIPER,
         ac.R2*0.5, complex(ac.R2*0.5)),
        ("bass pot lower", ac.BASS_WIPER, ac.BASS_BOTTOM,
         ac.R2*0.5, complex(ac.R2*0.5)),
        ("tone R3", ac.BASS_BOTTOM, None, ac.R3, complex(ac.R3)),
        ("tone R4", ac.BASS_WIPER, ac.TONE_OUT, ac.R4, complex(ac.R4)),
        ("tone R5", ac.TONE_OUT, None, ac.R5, complex(ac.R5)),
        ("treble pot upper", ac.TREBLE_TOP, ac.TONE_OUT,
         ac.R6*0.5, complex(ac.R6*0.5)),
        ("treble pot lower", ac.TONE_OUT, ac.TREBLE_BOTTOM,
         ac.R6*0.5, complex(ac.R6*0.5)),
        # D-026 resistors and coupling/grid-stopper branches.
        ("D026 P1 plate", ac.P1, None, ac.RA, complex(ac.RA)),
        ("D026 K1 cathode", ac.K1, None, ac.RK_GAIN, complex(ac.RK_GAIN)),
        ("D026 P2 plate", ac.P2, None, ac.RA, complex(ac.RA)),
        ("D026 K2 cathode", ac.K2, None, ac.RK_GAIN, complex(ac.RK_GAIN)),
        ("D026 K3 cathode", ac.K3, None, ac.RK_FOLLOWER, complex(ac.RK_FOLLOWER)),
        ("D026 G1 return", ac.G1, None, ac.R_GRID_D026, complex(ac.R_GRID_D026)),
        ("D026 G2 return", ac.G2, None, ac.R_GRID_D026, complex(ac.R_GRID_D026)),
        ("D026 G3 return", ac.G3, None, ac.R_GRID_D026, complex(ac.R_GRID_D026)),
        ("D026 feedback", ac.D_OUT, ac.K1, ac.R_FEEDBACK, zfb),
        ("D026 input stopper", ac.TONE_OUT, ac.G1, rstop, rstop+zc),
        ("D026 G2 stopper", ac.P1, ac.G2, rstop, rstop+zc),
        ("D026 G3 stopper", ac.P2, ac.G3, rstop, rstop+zc),
        # ECC99 independent grid returns, stoppers, cathode resistors and outputs.
        ("ECC99 grid return 1", ac.EG1, None, rg, complex(rg)),
        ("ECC99 grid return 2", ac.EG2, None, rg, complex(rg)),
        ("ECC99 grid stopper 1", ac.D_OUT, ac.EG1, ac.R_ECC99_STOP, complex(ac.R_ECC99_STOP)),
        ("ECC99 grid stopper 2", ac.D_OUT, ac.EG2, ac.R_ECC99_STOP, complex(ac.R_ECC99_STOP)),
        ("ECC99 cathode resistor 1", ac.EK1, None, ac.R_ECC99_K, complex(ac.R_ECC99_K)),
        ("ECC99 cathode resistor 2", ac.EK2, None, ac.R_ECC99_K, complex(ac.R_ECC99_K)),
        ("ECC99 output isolation 1", ac.EK1, ac.RCA_OUT, ac.R_ECC99_ISO, zout),
        ("ECC99 output isolation 2", ac.EK2, ac.RCA_OUT, ac.R_ECC99_ISO, zout),
    )


def resistor_noise(scenario):
    frequencies = np.geomspace(F_LOW, F_HIGH, N_FREQ)
    labels = [x[0] for x in resistor_specs(frequencies[0], scenario)]
    psd = np.zeros((len(labels), N_FREQ))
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
            source_psd[j] = 4.0*K_B*TEMP_K*resistance/(abs(z_total)**2)
        solution = np.linalg.solve(y, rhs)
        psd[:, i] = np.abs(solution[ac.RCA_OUT, :])**2 * source_psd
    unweighted = np.sqrt(np.array([simpson(p, x=frequencies) for p in psd]))
    weighted = np.sqrt(np.array([
        simpson(p*a_weight_power(frequencies), x=frequencies) for p in psd
    ]))
    return labels, unweighted, weighted


def tube_noise(scenario, ecc99_sigma, ecc99_k):
    frequencies = np.geomspace(F_LOW, F_HIGH, N_FREQ)
    transfers = np.zeros((5, N_FREQ), dtype=complex)
    for i, f in enumerate(frequencies):
        y, _, _, _ = ac.build_matrix(f, 0.5, 0.5, scenario, True, True, 0.0)
        rhs = np.zeros((ac.N_TOTAL, 5), dtype=complex)
        for j in range(5):
            rhs[26+j, j] = 1.0
        solution = np.linalg.solve(y, rhs)
        transfers[:, i] = solution[ac.RCA_OUT, :]
    gm1, ia1 = 1.40449e-3, 0.77408e-3
    gm3, ia3 = 1.99931e-3, 2.00907e-3
    d026_psd = np.array([
        2.0*(3.5e-20*gm1+3.8e-14*ia1**2/frequencies)/gm1**2,
        2.0*(3.5e-20*gm1+3.8e-14*ia1**2/frequencies)/gm1**2,
        2.0*(3.5e-20*gm3+3.8e-14*ia3**2/frequencies)/gm3**2,
    ])
    ecc99_psd = (
        3.5e-20*ECC99_GM/ecc99_sigma + ecc99_k*ECC99_IA**2/frequencies
    ) / ECC99_GM**2
    source_psd = np.vstack((d026_psd, ecc99_psd, ecc99_psd))
    output_psd = np.abs(transfers)**2 * source_psd
    unweighted = np.sqrt(np.array([
        simpson(p, x=frequencies) for p in output_psd
    ]))
    weighted = np.sqrt(np.array([
        simpson(p*a_weight_power(frequencies), x=frequencies)
        for p in output_psd
    ]))
    return unweighted, weighted


def upstream_noise(scenario):
    frequencies = np.geomspace(F_LOW, F_HIGH, N_FREQ)
    transfer = np.array([
        ac.closed_gain(f, 0.5, 0.5, scenario) for f in frequencies
    ])
    pad_psd = 4.0*K_B*TEMP_K*T_PAD_RTH*E88_AV**2*np.abs(transfer)**2
    e88_grid = (
        3.5e-20*E88_GM/E88_SIGMA + E88_K*E88_IA**2/frequencies
    ) / E88_GM**2
    e88_psd = E88_AV**2*e88_grid*np.abs(transfer)**2
    return integrate_psd(frequencies, pad_psd), integrate_psd(frequencies, e88_psd)


def e88_cathode_resistor_noise(scenario):
    frequencies = np.geomspace(F_LOW, F_HIGH, N_FREQ)
    transfer = np.zeros(N_FREQ, dtype=complex)
    for i, f in enumerate(frequencies):
        y, _, _, _ = ac.build_matrix(f, 0.5, 0.5, scenario, True, True, 0.0)
        rhs = np.zeros(ac.N_TOTAL, dtype=complex)
        rhs[ac.T_SOURCE] = 1.0
        transfer[i] = np.linalg.solve(y, rhs)[ac.RCA_OUT]
    psd = np.abs(transfer)**2 * 4.0*K_B*TEMP_K/6.8e3
    return integrate_psd(frequencies, psd)


def bias_reference_transfer():
    frequencies = np.geomspace(F_REF_LOW, F_HIGH, N_FREQ)
    transfer = np.zeros(N_FREQ, dtype=complex)
    scenario = dict(grid_stopper=1e3, node_stray=5e-12,
                    output_stage_stray=5e-12)
    for i, f in enumerate(frequencies):
        y0, _, _, _ = ac.build_matrix(f, 0.5, 0.5, scenario, True, True, 0.0)
        y = np.zeros((33, 33), dtype=complex)
        y[:31, :31] = y0
        ref_node, aux = 31, 32
        rg = ac.R_ECC99_GRID_EACH
        y[ac.EG1, ac.EG1] -= 1.0/rg
        y[ac.EG2, ac.EG2] -= 1.0/rg
        ac.stamp(y, ac.EG1, ref_node, 1.0/rg)
        ac.stamp(y, ac.EG2, ref_node, 1.0/rg)
        y[ref_node, aux] += 1.0
        y[aux, ref_node] += 1.0
        rhs = np.zeros(33, dtype=complex)
        rhs[aux] = 1.0
        transfer[i] = np.linalg.solve(y, rhs)[ac.RCA_OUT]
    enbw = simpson(np.abs(transfer)**2*a_weight_power(frequencies), x=frequencies)
    return frequencies, transfer, enbw


def main():
    scenarios = {
        "nominal": dict(grid_stopper=1e3, node_stray=5e-12,
                        output_stage_stray=5e-12),
        "stress": dict(grid_stopper=4.7e3, node_stray=15e-12,
                       output_stage_stray=15e-12),
    }
    for name, scenario in scenarios.items():
        labels, res_u, res_a = resistor_noise(scenario)
        d026_res = np.linalg.norm(res_a[8:20])
        tone_res = np.linalg.norm(res_a[:8])
        ecc99_res = np.linalg.norm(res_a[20:])
        pad, e88 = upstream_noise(scenario)
        cath = e88_cathode_resistor_noise(scenario)
        print(f"\n{name.upper()} — 290 K, 200 Hz–20 kHz, RCA connector")
        print(f"  T-pad: {pad[1]*1e6:.5f} uV A")
        print(f"  E88CC intrinsic: {e88[1]*1e6:.5f} uV A")
        print(f"  E88CC cathode resistor: {cath[1]*1e6:.5f} uV A")
        print(f"  tone resistor RSS: {tone_res*1e6:.5f} uV A")
        print(f"  D-026 resistor RSS: {d026_res*1e6:.5f} uV A")
        print(f"  ECC99 output resistor RSS: {ecc99_res*1e6:.5f} uV A")
        for label, (sigma, k) in ECC99_NOISE_CASES.items():
            tu_u, tu_a = tube_noise(scenario, sigma, k)
            d026_tube = np.linalg.norm(tu_a[:3])
            ecc99_tube = np.linalg.norm(tu_a[3:])
            total_a = np.sqrt(
                pad[1]**2+e88[1]**2+cath[1]**2+np.linalg.norm(res_a)**2
                +d026_tube**2+ecc99_tube**2
            )
            total_u = np.sqrt(
                pad[0]**2+e88[0]**2+cath[0]**2+np.linalg.norm(res_u)**2
                +np.linalg.norm(tu_u)**2
            )
            print(f"  D-026 tube RSS: {d026_tube*1e6:.5f} uV A")
            print(f"  ECC99 tube {label}: {ecc99_tube*1e6:.5f} uV A")
            print(f"  Total device partial: {total_a*1e6:.5f} uV A; "
                  f"{total_u*1e6:.5f} uV unweighted")
        fr, href, enbw = bias_reference_transfer()
        print(f"  Bias-reference transfer at 100 Hz: "
              f"{abs(href[np.argmin(abs(fr-100.0))]):.7f} V/V")
        print(f"  Bias-reference A-weighted ENBW, 20 Hz–20 kHz: {enbw:.7f} Hz")
        print(f"  Reference white-noise density for 5 uV A output allocation: "
              f"{5e-6/np.sqrt(enbw)*1e9:.2f} nV/sqrt(Hz)")
        for label, value in zip(labels, res_a):
            print(f"    {label:28s}: {value*1e6:.5f} uV A")
    print("ECC99 intrinsic-noise coefficients are sensitivity proxies, not validated JJ data.")
    print("Excluded: bias-source impedance/ripple below band, E88CC grid-stopper/contact, wiper noise,")
    print("PSU/heater/layout noise, noise below 200 Hz for tube models, and XLR path.")
    print("No SPICE noise simulation, physical measurement or safety review.")


if __name__ == "__main__":
    main()
