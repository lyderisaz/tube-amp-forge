#!/usr/bin/env python3
"""Low-impedance buffered N1 RIAA candidate: AC response and tolerance study.

This is a linear passive-network calculation, not LTspice, a nonlinear tube
simulation, or a hardware measurement. The E88CC cathode follower is modeled
as a Thevenin source. Its nominal 86.1377 ohm output resistance is
calculated as 1/(gm + 1/rp + 1/Rk) at the candidate Koren Q2 point, with
its plate treated as AC ground.

Nominal interface:
  source: 86.14 ohm || 10 pF
  input coupling: 22 uF
  N1: R1=10.2k, R2=806 ohm, C1=293 nF, C2=100 nF
  output coupling: 2.2 uF
  following grid: 1 Megohm || 170 pF nominal total; tolerance envelope 117.386–204 pF

Monte Carlo distributions are explicit in monte_carlo(). The study does not
vary a nonlinear tube model, aging, microphonics, noise, hum, or layout
coupling. Component and interface distributions are independent uniform
bounds; they are not manufacturer statistical distributions.
"""

import numpy as np

R1_NOM = 10.2e3
R2_NOM = 806.0
C1_NOM = 293e-9
C2_NOM = 100e-9
R_SOURCE_NOM = 86.13771872444818
C_SOURCE_NOM = 10e-12
C_INPUT_NOM = 22e-6
C_OUTPUT_NOM = 2.2e-6
R_GRID_NOM = 1e6
C_GRID_NOM = 170e-12
FREQ = np.sort(np.unique(np.r_[np.logspace(1, np.log10(50e3), 501), 1000.0]))
W = 2.0 * np.pi * FREQ
S = 1j * W
H_IDEAL = (1 + S * 318e-6) / ((1 + S * 3180e-6) * (1 + S * 75e-6))
I_1K = int(np.where(FREQ == 1000.0)[0][0])


def parallel(a, b):
    return 1.0 / (1.0 / a + 1.0 / b)


def transfer(r1, r2, c1, c2, rs, cs, cin, cout, rg, cg):
    zc1 = 1.0 / (S * c1)
    zc2 = 1.0 / (S * c2)
    z_branch = parallel(r2, zc2) + zc1
    z_grid = parallel(rg, 1.0 / (1j * W * cg))
    z_output = 1.0 / (S * cout)
    z_load = z_output + z_grid
    z_parallel = parallel(z_branch, z_load)
    z_source = parallel(rs, 1.0 / (1j * W * cs))
    z_input = 1.0 / (S * cin)
    v_node = z_parallel / (z_source + z_input + r1 + z_parallel)
    return v_node * z_grid / (z_output + z_grid)


def normalized_error(h):
    ratio_db = 20.0 * np.log10(np.abs(h / H_IDEAL))
    return ratio_db - ratio_db[I_1K]


def monte_carlo(r_tol, c_tol, trials=5000, seed=20261129):
    rng = np.random.default_rng(seed)

    def vary(value, tolerance):
        return value * (1.0 + rng.uniform(-tolerance, tolerance, trials))[:, None]

    r1 = vary(R1_NOM, r_tol)
    r2 = vary(R2_NOM, r_tol)
    c1 = vary(C1_NOM, c_tol)
    c2 = vary(C2_NOM, c_tol)
    rs = vary(R_SOURCE_NOM, 0.25)
    cs = (C_SOURCE_NOM + rng.uniform(-5e-12, 5e-12, trials))[:, None]
    cin = vary(C_INPUT_NOM, 0.05)
    cout = vary(C_OUTPUT_NOM, 0.05)
    rg = vary(R_GRID_NOM, 0.01)
    # Total grid capacitance envelope: JJ-typical Miller estimate 117.386 pF
    # through 204 pF (170 pF nominal plus the former +20% upper bound).
    # The lower endpoint assumes zero added socket/layout capacitance.
    cg = (117.386e-12 + rng.uniform(0.0, (204.0 - 117.386) * 1e-12, trials))[:, None]

    # Broadcasting across trials and the frequency vector.
    zc1 = 1.0 / (S[None, :] * c1)
    zc2 = 1.0 / (S[None, :] * c2)
    z_branch = parallel(r2, zc2) + zc1
    z_grid = parallel(rg, 1.0 / (1j * W[None, :] * cg))
    z_output = 1.0 / (S[None, :] * cout)
    z_load = z_output + z_grid
    z_parallel = parallel(z_branch, z_load)
    z_source = parallel(rs, 1.0 / (1j * W[None, :] * cs))
    z_input = 1.0 / (S[None, :] * cin)
    v_node = z_parallel / (z_source + z_input + r1 + z_parallel)
    h = v_node * z_grid / (z_output + z_grid)

    ratio_db = 20.0 * np.log10(np.abs(h / H_IDEAL[None, :]))
    error_db = ratio_db - ratio_db[:, [I_1K]]
    worst = np.max(np.abs(error_db), axis=1)
    return np.percentile(worst, [50, 90, 95, 99, 99.9, 100])


def main():
    h = transfer(R1_NOM, R2_NOM, C1_NOM, C2_NOM, R_SOURCE_NOM,
                 C_SOURCE_NOM, C_INPUT_NOM, C_OUTPUT_NOM,
                 R_GRID_NOM, C_GRID_NOM)
    error = normalized_error(h)
    insertion_loss = 20.0 * np.log10(abs(
        transfer(R1_NOM, R2_NOM, C1_NOM, C2_NOM, R_SOURCE_NOM,
                 C_SOURCE_NOM, C_INPUT_NOM, C_OUTPUT_NOM,
                 R_GRID_NOM, C_GRID_NOM)[I_1K]
    ))
    worst_index = int(np.argmax(np.abs(error)))
    print("Buffered N1 passive RIAA candidate")
    print(f"1 kHz insertion loss: {insertion_loss:.4f} dB")
    print(f"Nominal max |RIAA error|, 10 Hz–50 kHz: {abs(error[worst_index]):.4f} dB at {FREQ[worst_index]:.1f} Hz")
    print("\nMonte Carlo: 5000 trials; 86.14 ohm source ±25%, source C 5–15 pF,")
    print("22 uF/2.2 uF coupling caps ±5%, 1 Megohm grid ±1%, grid C 117.386–204 pF (uniform assumed envelope).")
    print("R/C tolerances are varied as stated; all variations independent/uniform.")
    print("Percentiles of worst absolute normalized RIAA error (dB):")
    for label, rtol, ctol in (
        ("0.1% R / 0.1% C", 0.001, 0.001),
        ("0.1% R / 1% C", 0.001, 0.01),
        ("1% R / 1% C", 0.01, 0.01),
    ):
        q = monte_carlo(rtol, ctol)
        print(f"{label:18s}: P50={q[0]:.4f}, P90={q[1]:.4f}, P95={q[2]:.4f}, P99={q[3]:.4f}, P99.9={q[4]:.4f}, max={q[5]:.4f}")


if __name__ == "__main__":
    main()
