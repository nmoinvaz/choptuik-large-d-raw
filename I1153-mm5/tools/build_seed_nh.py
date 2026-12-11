"""Resample a converged state of a designed chart (renode.py: meta h, hp, design, valley) exactly onto another M, on its own
nodes, valley, h, hp and plan: the unknowns by resample_z (method exact: lo parts dropped, each value rounded once from integer
arithmetic), Delta kept in double-double, h and hp (period pi on the half grid theta_j = pi j / M, band limit |q| <= 80) by
zero-padded FFT, exact for a band-limited function. meta['M'] and meta['state'] are set; nothing else changes. The z and h
code is I1153-macm3/desk/build_seed_rn.py's.
    python build_seed_nh.py IN.npz OUT.npz M_NEW
    python build_seed_nh.py --selftest IN.npz M_NEW [--mutate=1|2]
selftest: the seed resampled back to the input's M must equal the input's unknowns, h and hp to the bounds below, Delta bit for
bit, and the layout length 4 (K + 1) M + 1 and the h length M_NEW. --mutate=1 adds 1e-9 to one unknown of the seed and
--mutate=2 adds 1e-9 to one entry of its h; the round trip must then fail (exit 1)."""
import json
import os
import sys

import numpy as np
from hpkernel.driver import resample_z

BOUND_Z, BOUND_H, TAIL = 1e-12, 1e-12, 1e-12   # max |round trip - input| of z (O(1)), relative for h, hp; band-limit tail


def trig(f, mn, kmax=80):
    """f on M points of one period, band-limited (|q| < M/2): the same function on mn points, and its tail above kmax"""
    f = np.asarray(f, float)
    m = len(f)
    g = np.fft.fft(f)
    q = np.fft.fftfreq(m, d=1.0 / m)
    tail = np.abs(g[np.abs(q) > kmax]).max() / np.abs(g).max()
    h = np.zeros(mn, complex)
    lim = min(m, mn) // 2   # down-sampling: harmonics |k| >= mn/2 would overwrite the kept negative ones
    for k in range(-lim + 1, lim):
        h[k % mn] = g[k % m]
    return np.real(np.fft.ifft(h)) * (mn / m), tail


def build(src, m_new, mutate=0):
    a = np.load(src, allow_pickle=True)
    zh, zl, meta = np.asarray(a["zh"]), np.asarray(a["zl"]), json.loads(str(a["meta"]))
    M, K = int(meta["M"]), len(meta["nodes"])
    assert "h" in meta and "hp" in meta, "not a designed chart: use build_seed_tilt.py"
    assert len(zh) == 4 * (K + 1) * M + 1 and len(meta["h"]) == M == len(meta["hp"]), (len(zh), K, M)
    r, _ = resample_z(zh, M, m_new, K, method="exact")
    r = np.array(r, dtype=float)
    rl = np.zeros_like(r)
    r[-1], rl[-1] = zh[-1], zl[-1]
    assert r.shape == (4 * (K + 1) * m_new + 1,) and np.isfinite(r).all()
    new = dict(meta)
    for key in ("h", "hp"):
        v, tail = trig(meta[key], m_new)
        assert tail < TAIL, (key, tail)
        new[key] = [float(x) for x in v]
    if mutate == 1:
        r[5 * m_new + 3] += 1e-9
    if mutate == 2:
        new["h"][7] += 1e-9 * max(abs(x) for x in new["h"])
    return zh, zl, r, rl, meta, new, M, K


def selftest(src, m_new, mutate):
    zh, zl, r, rl, meta, new, M, K = build(src, m_new, mutate)
    back, _ = resample_z(r, m_new, M, K, method="exact")
    dz = float(np.abs(np.asarray(back)[:-1] - zh[:-1]).max())
    ok = dz < BOUND_Z and r[-1] == zh[-1] and rl[-1] == zl[-1] and len(new["h"]) == m_new == len(new["hp"])
    out = [f"z round trip {M} -> {m_new} -> {M}: max |diff| {dz:.3e} (bound {BOUND_Z:g}), Delta kept {r[-1] == zh[-1] and rl[-1] == zl[-1]}"]
    for key in ("h", "hp"):
        b, _ = trig(new[key], M)
        old = np.array(meta[key], float)
        d = float(np.abs(b - old).max() / np.abs(old).max())
        out.append(f"{key} round trip: max relative diff {d:.3e} (bound {BOUND_H:g}), length {len(new[key])}")
        ok = ok and d < BOUND_H
    print("\n".join(out), "\n" + ("ok" if ok else "FAIL"))
    return 0 if ok else 1


if sys.argv[1] == "--selftest":
    mut = next((int(a[-1]) for a in sys.argv if a.startswith("--mutate=")), 0)
    sys.exit(selftest(sys.argv[2], int(sys.argv[3]), mut))
src, out, m_new = sys.argv[1], sys.argv[2], int(sys.argv[3])
zh, zl, r, rl, meta, new, M, K = build(src, m_new)
new["M"], new["state"] = m_new, os.path.basename(out)
np.savez(out, zh=r, zl=rl, meta=json.dumps(new))
print(f"seed written {out}: M {M} -> {m_new}, K {K}, D {meta['D']}, Delta {r[-1]!r} + {rl[-1]:.3e}, "
      f"stored plan steps {sum(len(g) - 1 for g in meta['segs'])}")
