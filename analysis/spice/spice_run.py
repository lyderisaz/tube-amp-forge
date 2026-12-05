"""Small ngspice harness: THD (H2-H10) from transient, AC points from .ac. Run from repo root."""
import subprocess, re, numpy as np, tempfile, os
def run(netlist_text, tag="x", timeout=600):
    d = tempfile.mkdtemp(); p = os.path.join(d, tag + ".cir")
    open(p, "w").write(netlist_text)
    r = subprocess.run(["ngspice", "-b", p], capture_output=True, text=True,
                       timeout=timeout, cwd="simulation")
    return r.stdout + r.stderr
def thd_from_wrdata(path, f0, ncyc, t0, node_col=1):
    a = np.loadtxt(path); t, v = a[:, 0], a[:, node_col]
    T = ncyc / f0; m = (t >= t0) & (t <= t0 + T)
    tt = np.linspace(t0, t0 + T, 8192, endpoint=False)
    vv = np.interp(tt, t[m], v[m]); vv = vv - vv.mean()
    X = np.abs(np.fft.rfft(vv * np.hanning(len(vv)))) # window for leakage; coherent sampling below
    X = np.abs(np.fft.rfft(vv)) / len(vv) * 2
    h = [X[k * ncyc] for k in range(1, 11)]
    return 100 * np.sqrt(sum(x * x for x in h[1:])) / h[0], h[0] / np.sqrt(2)
