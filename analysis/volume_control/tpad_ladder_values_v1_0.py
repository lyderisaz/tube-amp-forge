"""Seven-section matched 50 kOhm T-pad ladder (0.5..32 dB), E192 0.1 % rounding, all 128 codes."""
import numpy as np, itertools
Z0 = 50e3
STEPS = [0.5, 1, 2, 4, 8, 16, 32]
def e192():
    base = [round(10**(i/192), 2) for i in range(192)]
    return np.array([b * 10**d for d in range(1, 7) for b in base])   # 10 ohm .. 10 Mohm
E = e192()
def snap(x): return float(E[np.argmin(abs(E / x - 1))])
def tpad(A):
    k = 10**(-A/20)
    return Z0*(1-k)/(1+k), 2*Z0*k/(1-k*k)
def abcd(rs, rsh):
    return np.array([[1+rs/rsh, rs*(2+rs/rsh)], [1/rsh, 1+rs/rsh]])
rows, secs = [], []
for A in STEPS:
    rs, rsh = tpad(A); rs2, rsh2 = snap(rs), snap(rsh); secs.append((rs2, rsh2))
    rows.append((A, rs, rsh, rs2, rsh2))
print("A_dB, Rseries_ideal, Rshunt_ideal, Rseries_E192, Rshunt_E192")
for r in rows: print("%4.1f %10.1f %10.1f %10.0f %10.0f" % r)
worst = 0; zin_dev = 0
for code in range(128):
    M = np.eye(2); A_tot = 0
    for b in range(7):
        if code >> b & 1:
            M = M @ abcd(*secs[b]); A_tot += STEPS[b]
    # source Z0 behind the fixed 50k, load Z0 (buffer termination): voltage ratio
    Vin_Vout = M[0, 0] + M[0, 1]/Z0
    att = 20*np.log10(abs(Vin_Vout)); worst = max(worst, abs(att - A_tot))
    zin = (M[0, 0]*Z0 + M[0, 1])/(M[1, 0]*Z0 + M[1, 1]); zin_dev = max(zin_dev, abs(zin/Z0 - 1))
print("worst step error over 128 codes: %.4f dB; worst input-impedance deviation: %.3f %%" % (worst, 100*zin_dev))
# stereo tracking, 0.1 % random tolerance on all resistors (uniform +-0.1 %), 20000 trials
rng = np.random.default_rng(1); worst_trk = 0
for _ in range(2000):
    def sample():
        return [(a*(1+rng.uniform(-1e-3, 1e-3)), b*(1+rng.uniform(-1e-3, 1e-3))) for a, b in secs]
    L, R = sample(), sample()
    for code in rng.integers(0, 128, 8):
        def att(s):
            M = np.eye(2)
            for b in range(7):
                if code >> b & 1: M = M @ abcd(*s[b])
            return 20*np.log10(abs(M[0, 0] + M[0, 1]/Z0))
        worst_trk = max(worst_trk, abs(att(L) - att(R)))
print("worst L/R tracking error (2000 trials x 8 codes, 0.1 %% resistors): %.4f dB (PERF-009 limit 0.5)" % worst_trk)
assert worst < 0.1 and worst_trk < 0.5
