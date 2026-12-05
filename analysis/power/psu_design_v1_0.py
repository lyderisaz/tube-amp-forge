"""Power-supply design calculations v1.0 (analytical, NOT a simulation).

Design basis (decisions D-029): GZ34S B+ rectifier at the JJ datasheet point
2x300 V AC / 2x75 ohm / 60 uF max / 250 mA / 330 V DC; series-pass MOSFET
regulators (semiconductors are allowed in power functions, SYS-002);
+30 V elevated 6.3 V AC heaters; regulated DC heaters for the phono domain.
Every number below is computed from the stated inputs and printed.
"""
from math import pi, sqrt

# ---- inputs from docs/G1_CANDIDATE_TUBE_COMPLEMENT_AND_POWER_BUDGET.md ----
I250 = (0.096590, 0.096690)          # A, 250 V domain
I180 = (0.106814, 0.126214)          # A, 180 V domain
ITOT = (I250[0] + I180[0], I250[1] + I180[1])
V250, V180 = 250.0, 180.0
VRAW_NOM, ISPEC = 330.0, 0.250       # datasheet point
MAINS = (0.90, 1.10)                 # +-10 % mains tolerance
F_RIP = 100.0                        # full-wave, 50 Hz mains
C1, C2 = 47e-6, 470e-6               # reservoir, post-dropper
R1 = 150.0                           # dropper between C1 and C2

print("== Load ==")
print(f"I total {ITOT[0]*1e3:.1f}-{ITOT[1]*1e3:.1f} mA; "
      f"{ITOT[1]/ISPEC*100:.0f} % of GZ34S datasheet {ISPEC*1e3:.0f} mA point")
assert ITOT[1] < ISPEC and C1 <= 60e-6

print("\n== Raw rail and cascade ==")
imax = ITOT[1]
for m in (MAINS[0], 1.0, MAINS[1]):
    vraw = VRAW_NOM * m                      # first-order proportional scaling
    vx = vraw - imax * R1
    rip1 = imax / (F_RIP * C1)
    rip2 = rip1 / (2*pi*F_RIP*R1*C2)
    print(f"mains x{m:.2f}: Vraw {vraw:.0f} V, Vx {vx:.1f} V, "
          f"ripple C1 {rip1:.1f} Vpp, C2 {rip2:.2f} Vpp")
vx_min = VRAW_NOM*MAINS[0] - imax*R1 - 0.5*(imax/(F_RIP*C1)/(2*pi*F_RIP*R1*C2))
vx_max = VRAW_NOM*MAINS[1] - ITOT[0]*R1
print(f"Vx range {vx_min:.1f}..{vx_max:.1f} V; headroom over 250 V at min mains "
      f"{vx_min-V250:.1f} V")
assert vx_min - V250 >= 10.0

print("\n== Dissipation (worst case: high mains, low load for pass1) ==")
p_r1 = imax**2 * R1
p_pass1 = (vx_max - V250) * ITOT[1]
p_pass2 = (V250 - V180) * I180[1]
print(f"R1 {p_r1:.1f} W (use 25 W wirewound); pass 250 V {p_pass1:.1f} W; "
      f"pass 180 V {p_pass2:.1f} W")
print(f"total B+ chain loss at worst case {p_r1+p_pass1+p_pass2:.1f} W; "
      f"delivered {V250*I250[1]+V180*I180[1]:.1f} W")

print("\n== Regulator ripple (series pass, input ripple through Vx node) ==")
rip_x = (imax/(F_RIP*C1))/(2*pi*F_RIP*R1*C2)
R_ISL, C_ISL = 1000.0, 470e-6        # per-island RC after the regulator
isl = 1.0/(2*pi*F_RIP*R_ISL*C_ISL)
for rej_db in (40, 60):
    out_uv = rip_x * 10**(-rej_db/20) * 1e6
    print(f"{rej_db} dB regulator rejection: rail ripple {out_uv:.0f} uV pp; "
          f"after 1k/470uF island {out_uv*isl:.1f} uV pp @100 Hz")
    if rej_db == 60: assert out_uv*isl < 10.0   # phono-island target < 10 uV pp

print("\n== Stored energy and bleeders ==")
c_raw, c_rail = C1 + C2, 2 * 220e-6
vpk = VRAW_NOM*MAINS[1]*1.0 + 60          # worst no-load excursion estimate
vnl = 300*sqrt(2)*MAINS[1]                 # no-load peak at +10 % mains
e = 0.5*(C1+C2)*vnl**2 + 0.5*c_rail*(V250**2)
print(f"no-load peak {vnl:.0f} V; stored energy ~{e:.0f} J (C1+C2 at no-load peak, "
      f"rail caps at 250 V)")
Rb = 33e3
tau = Rb * (C1 + C2 + c_rail)
t60 = tau * __import__('math').log(vnl/60.0)
print(f"bleeder 33 k total (2x 68 k / 3 W): P at 330 V = {330**2/Rb:.2f} W, "
      f"discharge to 60 V in {t60:.0f} s (worst case, bleeders only)")

print("\n== Heater schedule (VA from datasheet currents) ==")
w = {
 "GZ34S (5 V, isolated)": (5.0, 1.9),
 "AC-A output: 2xECC99 (1.6 A) + 4xE88CC XLR (1.2 A)": (6.3, 2.8),
 "AC-B line/tone/volume/6E5: 4xECC83S + 2xE88CC + 2x6E5": (6.3, 2.4),
 "DC phono: 2xECC83S + 2xE88CC": (6.3, 1.2),
}
tot = 0
for k, (v, i) in w.items():
    print(f"{k}: {v} V x {i} A = {v*i:.2f} VA"); tot += v*i
print(f"total heater VA {tot:.2f}")
print("Winding spec: 5 V/2.0 A; 6.3 V/3.5 A; 6.3 V/3.0 A; 8.0 V/2.0 A (DC regulator)")
rated = 5*2 + 6.3*3.5 + 6.3*3.0 + 8*2
print(f"rated heater VA {rated:.1f}")
# DC phono heater regulator dissipation
for m in (0.9, 1.1):
    vdc = 8.0*m*sqrt(2) - 1.0 - 1.2/(F_RIP*10e-3)/2
    print(f"phono DC reg: mains x{m}: Vin ~{vdc:.1f} V, drop {vdc-6.3:.1f} V, "
          f"P {(vdc-6.3)*1.2:.1f} W (min headroom needed 2.5 V for LM338)")

print("\n== Heater-cathode check at +30 V elevation ==")
VH = 30.0
rows = [  # name, Vk, limit: Vh may exceed Vk by up to a, Vk may exceed Vh by up to b
 ("E88CC MM input", 2.45, 60, 120), ("E88CC MM follower", 81.65, 60, 120),
 ("E88CC XLR input", 1.97, 60, 120), ("E88CC XLR follower", 100.16, 60, 120),
 ("ECC83S gain", 1.05, 100, 100), ("ECC83S follower", 80.77, 100, 100),
 ("ECC99 follower (Vk~100 V)", 100.0, 200, 200), ("6E5 (Vk~0)", 0.0, 90, 90),
]
ok = True
for n, vk, a, b in rows:
    cold = (VH - 0.0, a)            # warm-up: cathode at 0 V, heater already at VH
    run_hk, run_kh = VH - vk, vk - VH
    good = run_hk <= a and run_kh <= b and VH <= a
    ok &= good
    print(f"{n}: run Vh-Vk={run_hk:+.1f} V (<= {a}), Vk-Vh={run_kh:+.1f} V "
          f"(<= {b}), warm-up Vh-Vk={cold[0]:.0f} V -> {'OK' if good else 'FAIL'}")
assert ok
print("\nAll checks passed")
