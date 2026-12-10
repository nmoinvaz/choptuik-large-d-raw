"""Resample a converged tilted state of pilot.py (chart A, kappa, valley index iv in its meta: no h or hp) exactly onto another M,
on its own nodes: resample_z, method exact (lo parts dropped, each value rounded once from integer arithmetic), Delta keeps its
double-double value, meta M and state set, the rest of the meta (segs, iv, A, kappa) unchanged. pilot.py builds h at the new M
(tilt_chart) and, with --replan, replans the tilted segment. Same resample as I1153-macm3/desk/build_seed_rn.py, without its h and
hp resampling (a designed chart's).
    python build_seed_tilt.py IN.npz OUT.npz M_NEW
    python build_seed_tilt.py --selftest IN.npz [--mutate=1]
selftest: the seed resampled back to the input's M must equal the input's unknowns (the exact method's round trip) to a bound
written below, Delta bit for bit, and the layout length 4 (K + 1) M + 1; --mutate=1 adds 1e-9 to one entry of the seed first, and
the round trip check must then fail (exit 1)."""
import json
import os
import sys

import numpy as np
from hpkernel.driver import resample_z

BOUND = 1e-12   # max |round trip - input| of the unknowns (their size is O(1)); measured value is printed


def build(src, m_new, mutate=False):
    a = np.load(src, allow_pickle=True)
    zh, zl, meta = np.asarray(a["zh"]), np.asarray(a["zl"]), json.loads(str(a["meta"]))
    M, K = int(meta["M"]), len(meta["nodes"])
    assert len(zh) == 4 * (K + 1) * M + 1, (len(zh), K, M)
    r, _ = resample_z(zh, M, m_new, K, method="exact")
    r = np.array(r, dtype=float)
    rl = np.zeros_like(r)
    r[-1], rl[-1] = zh[-1], zl[-1]
    assert r.shape == (4 * (K + 1) * m_new + 1,) and np.isfinite(r).all()
    if mutate:
        r[5 * m_new + 3] += 1e-9
    return zh, zl, r, rl, meta, M, K


if sys.argv[1] == "--selftest":
    mut = any(a == "--mutate=1" for a in sys.argv)
    zh, zl, r, rl, meta, M, K = build(sys.argv[2], 512, mut)
    back, _ = resample_z(r, 512, M, K, method="exact")
    d = float(np.abs(np.asarray(back)[:-1] - zh[:-1]).max())
    ok = d < BOUND and r[-1] == zh[-1] and rl[-1] == zl[-1]
    print(f"round trip {M} -> 512 -> {M}: max |diff| {d:.3e} (bound {BOUND:g}), Delta kept {r[-1] == zh[-1] and rl[-1] == zl[-1]}: "
          f"{'ok' if ok else 'FAIL'}")
    sys.exit(0 if ok else 1)
src, out, m_new = sys.argv[1], sys.argv[2], int(sys.argv[3])
zh, zl, r, rl, meta, M, K = build(src, m_new)
meta["M"], meta["state"] = m_new, os.path.basename(out)
np.savez(out, zh=r, zl=rl, meta=json.dumps(meta))
print(f"seed written {out}: M {M} -> {m_new}, K {K}, D {meta['D']}, Delta {r[-1]!r} + {rl[-1]:.3e}, "
      f"stored plan steps {sum(len(g) - 1 for g in meta['segs'])}")
