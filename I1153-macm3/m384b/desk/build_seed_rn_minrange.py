"""Resample dh610's converged re-noded state (raw I1153-dh610/march/mq_D3.0280_M320.npz) exactly onto another M, on its own
nodes, valley, h, hp and plan (resample_z, method exact: lo parts dropped, each value rounded once from integer arithmetic).
Delta keeps dh610's double-double value. The chart's h and hp (period pi on the half grid theta_j = pi j / M, designed with
|q| <= kmax 80 in renode.py, h from hp by the spectral integral) are resampled by zero-padded FFT, which is exact for a band-limited
function; the band limit and the round trip M -> M_new -> M are checked. meta['M'] is set to M_NEW and meta['state'] to the
output's name; nothing else changes.
Usage: build_seed_rn.py IN.npz OUT.npz M_NEW"""
import json, os, sys, time
import numpy as np
from hpkernel.driver import resample_z

src, out, m_new = sys.argv[1], sys.argv[2], int(sys.argv[3])
a = np.load(src, allow_pickle=True)
zh, zl, meta = np.asarray(a["zh"]), np.asarray(a["zl"]), json.loads(str(a["meta"]))
M, K = int(meta["M"]), len(meta["nodes"])
assert len(zh) == 4 * (K + 1) * M + 1, (len(zh), K, M)
t0 = time.time()
r, _ = resample_z(zh, M, m_new, K, method="exact")
r = np.array(r, dtype=float)
rl = np.zeros_like(r)
r[-1], rl[-1] = zh[-1], zl[-1]
assert r.shape == (4 * (K + 1) * m_new + 1,) and np.isfinite(r).all()


def trig(f, mn):
    """f on M points of one period, band-limited (|q| < M/2): the same function on mn points"""
    f = np.asarray(f, float); m = len(f)
    g = np.fft.fft(f)
    q = np.fft.fftfreq(m, d=1.0 / m)
    tail = np.abs(g[np.abs(q) > 80]).max() / np.abs(g).max()
    h = np.zeros(mn, complex)
    for k in range(-(min(m, mn) // 2) + 1, min(m, mn) // 2):
        h[k % mn] = g[k % m]
    return np.real(np.fft.ifft(h)) * (mn / m), tail


for key in ("h", "hp"):
    old = np.array(meta[key], float)
    new, tail = trig(old, m_new)
    back, _ = trig(new, M)
    assert tail < 1e-12, (key, tail)
    print(f"{key}: max |{key}| {abs(old).max():.3e}, band-limit tail {tail:.2e}, round trip M->{m_new}->M max diff {abs(back - old).max():.2e}")
    assert abs(back - old).max() < 1e-12 * abs(old).max()
    meta[key] = [float(v) for v in new]
meta["M"], meta["state"] = m_new, os.path.basename(out)
np.savez(out, zh=r, zl=rl, meta=json.dumps(meta))
print(f"seed written {out}: M {M} -> {m_new}, K {K}, D {meta['D']}, Delta {r[-1]!r} + {rl[-1]:.3e}, "
      f"plan steps {sum(len(g) - 1 for g in meta['segs'])}, {time.time() - t0:.0f} s")
