#!/usr/bin/env python3
"""Quasi-static JJ ECC99 cathode-follower output-stage screen.

This is an analytical Koren-model phase-domain calculation, NOT SPICE.
It evaluates the JJ-ECC99 parameters copied into
simulation/models/JJ_Triodes_Koren.lib. The candidate uses one triode per
channel, B+=250 V, Rk=5.6 kOhm, grid reference=96 V and a 10 kOhm
AC load through a 220 uF output capacitor.

Omitted: tube capacitances, grid current, tube/section spread, aging,
noise, coupling-capacitor ESR/ESL/leakage, wiring/relay parasitics,
feedback, thermal effects, startup and faults. The capacitor is treated
as an AC short for the 1 kHz nonlinear calculation.
"""
from math import exp, log1p, pi, sqrt
import numpy as np
from scipy.optimize import brentq

MU, EX, KG1, KP, KVB, VCT = 23.21, 1.482, 460.3, 178.32, 300.0, 0.0
BPLUS = 250.0
RK = 5_600.0
VG_REF = 96.0
RLOAD = 10_000.0
COUT = 220e-6
FTEST = 1_000.0
SAMPLES = 8192
STEP = 1e-4


def triode_current(vpk, vgk):
    if vpk <= 0.0:
        return 0.0
    x = KP * (1.0 / MU + (vgk + VCT) / sqrt(KVB + vpk * vpk))
    softplus = max(x, 0.0) + log1p(exp(-abs(x)))
    e1 = vpk / KP * softplus
    return 2.0 * max(e1, 0.0) ** EX / KG1


def solve_q():
    vk = brentq(
        lambda value: triode_current(BPLUS - value, VG_REF - value)
        - value / RK,
        1.0, 200.0
    )
    ia = vk / RK
    vpk = BPLUS - vk
    vgk = VG_REF - vk
    gm = (
        triode_current(vpk, vgk + STEP)
        - triode_current(vpk, vgk - STEP)
    ) / (2.0 * STEP)
    gp = (
        triode_current(vpk + STEP, vgk)
        - triode_current(vpk - STEP, vgk)
    ) / (2.0 * STEP)
    return vk, ia, vpk, vgk, gm, 1.0 / gp


VKQ, IQ, VPKQ, VGKQ, GM, RP = solve_q()
Z_STAGE = 1.0 / (GM + 1.0 / RP + 1.0 / RK)
XC20 = 1.0 / (2.0 * pi * 20.0 * COUT)
Z20 = sqrt(Z_STAGE * Z_STAGE + XC20 * XC20)
FC = 1.0 / (2.0 * pi * (RLOAD + Z_STAGE) * COUT)


def waveform(grid_peak):
    theta = 2.0 * pi * np.arange(SAMPLES) / SAMPLES
    grid = VG_REF + grid_peak * np.sin(theta)
    out = np.empty(SAMPLES)
    current = np.empty(SAMPLES)
    for index, vg in enumerate(grid):
        vk = brentq(
            lambda cathode: (
                triode_current(BPLUS - cathode, vg - cathode)
                - cathode / RK
                - (cathode - VKQ) / RLOAD
            ),
            60.0, 140.0
        )
        out[index] = vk - VKQ
        current[index] = triode_current(BPLUS - vk, vg - vk)
    return out, grid, out + VKQ, current


def harmonic_rms(signal):
    spectrum = np.fft.rfft(signal) / len(signal)
    return sqrt(2.0) * np.abs(spectrum[1:11])


def evaluate(target_rms):
    grid_peak = brentq(
        lambda value: np.sqrt(np.mean(waveform(value)[0] ** 2))
        - target_rms,
        0.001, 25.0
    )
    output, grid, cathode, current = waveform(grid_peak)
    h = harmonic_rms(output)
    thd = sqrt(float(np.sum(h[1:] ** 2))) / h[0]
    plate_dissipation = (BPLUS - cathode) * current
    return {
        "target_output_Vrms": target_rms,
        "grid_drive_Vrms": grid_peak / sqrt(2.0),
        "output_Vrms": float(np.sqrt(np.mean(output ** 2))),
        "THD_H2_H10_percent": 100.0 * thd,
        "H2_mVrms": float(h[1] * 1e3),
        "Vgk_min_V": float((grid - cathode).min()),
        "Vgk_max_V": float((grid - cathode).max()),
        "cathode_min_V": float(cathode.min()),
        "cathode_max_V": float(cathode.max()),
        "Ia_min_mA": float(current.min() * 1e3),
        "Ia_max_mA": float(current.max() * 1e3),
        "Pa_min_W": float(plate_dissipation.min()),
        "Pa_max_W": float(plate_dissipation.max()),
    }


def main():
    print("ANALYTICAL QUASI-STATIC KOREN SCREEN — NOT SPICE")
    print(f"Q point: Vk={VKQ:.4f} V, Ia={IQ*1e3:.4f} mA, "
          f"Vpk={VPKQ:.4f} V, Vgk={VGKQ:.4f} V")
    print(f"Q dissipation: Pa={VPKQ*IQ:.4f} W; "
          f"Rk dissipation={VKQ*VKQ/RK:.4f} W")
    print(f"Model local gm={GM*1e3:.4f} mA/V, rp={RP/1e3:.4f} kOhm")
    print(f"Stage Zout={Z_STAGE:.3f} ohm; 220uF Xc@20Hz={XC20:.3f} ohm; "
          f"|Zout|@20Hz={Z20:.3f} ohm")
    print(f"Coupling high-pass fc={FC:.5f} Hz")
    for level in (1.0, 5.0):
        print(evaluate(level))


if __name__ == "__main__":
    main()
