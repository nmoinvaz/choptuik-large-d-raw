#!/usr/bin/env python3
"""The condition of ladder_reduce.py's reduced problem at its first point, for a start (#1326).

    python3 ladder_8up_cond.py START.npz R.json OUT.json [--D=46] [--kf=5] [--ks=400] [--threads=4]

It runs the held approach, takes the weak directions until their gains stop growing, solves the bordered system at t = 0
and prints s, the gains, the singular values of ds/dt, the Newton step for s = 0 and, for each weak right direction, the
share of p1's harmonics in it. R.json is ladder_start.py index's table; its quotients tie the tail above --kf.
Nothing here is a check: it only measures.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mpmath as mp  # noqa: E402
import numpy as np  # noqa: E402

from ladder_reduce import C, Reduced, approach, with_tail  # noqa: E402
from ladder_solve import setup  # noqa: E402
from octo_corrector import load_o  # noqa: E402


def main(argv):
    pos = [a for a in argv if not a.startswith("--")]
    o = dict(D="46", kf="5", ks="400", threads="4")
    o.update(a[2:].split("=", 1) for a in argv if a.startswith("--"))
    mp.mp.dps = 60
    z8, meta = load_o(pos[0])
    z = [C(np.array(q)) for q in z8[:4]]
    M, kf, k = int(meta["M"]), int(o["kf"]), int(o["kf"]) + 1
    z, q = with_tail(z, M, 5, 23, None, json.load(open(pos[1]))["quotients"])

    def system(zh):
        c = setup(meta, o["D"], kf, int(o["ks"]), int(o["threads"]), zh)
        c.tie_tail({n: v for n, v in q.items() if n > kf})
        return c

    z, _, ok = approach(system(z[0]), z, None, k, 1e-10, False)
    if not ok:
        raise SystemExit("STOP: no near-solution")
    c = system(z[0])
    r = Reduced(c, z, None, k)
    for _ in range(4):
        c.plan(z[0], 1e-38)
        old, r = r.gv[0], Reduced(c, z, None, k)
        if r.gv[0] <= 10.0 * old:
            break
    t, s = np.zeros(k), (np.zeros(k), np.zeros(k))
    got = r.at(z, s, t, min(1e-31, 1e-13 / float(r.gv.max())))
    if got is None:
        raise SystemExit("STOP: no point")
    zp, s, S, _, nF = got
    U, sv, Wt = np.linalg.svd(S)
    step = -np.linalg.solve(S / np.abs(S).max(axis=1)[:, None], s[0] / np.abs(S).max(axis=1))
    th = np.pi * np.arange(M) / M
    share = []
    for j in range(k):
        dz = r.V[:, j] / r.w
        amp = {n: abs(2.0 / M * complex(dz[:M] @ np.cos(n * th), dz[:M] @ np.sin(n * th))) for n in range(1, 16, 2)}
        share.append({n: v / sum(amp.values()) for n, v in amp.items()})
    rec = dict(start=os.path.basename(pos[0]), D=o["D"], kf=kf, gains=list(map(float, r.gv)), s=list(map(float, s[0])),
               singular=list(map(float, sv)), step=list(map(float, step)), F=nF, Delta=float(zp[0][-1]),
               share=[{str(n): round(v, 3) for n, v in d.items()} for d in share])
    json.dump(rec, open(pos[2], "w"))
    print("gains " + " ".join(f"{g:.1e}" for g in r.gv))
    print("|s|   " + " ".join(f"{abs(v):.1e}" for v in s[0]))
    print("singular values of ds/dt " + " ".join(f"{v:.1e}" for v in sv) + f", condition {sv[0] / sv[-1]:.1e}")
    print("step  " + " ".join(f"{v:+.2e}" for v in step))
    print("|s| along ds/dt's left singular vectors " + " ".join(f"{abs(v):.1e}" for v in U.T @ s[0]))
    print("step along its right singular vectors   " + " ".join(f"{abs(v):.1e}" for v in Wt @ step))
    for j, d in enumerate(share):
        print(f"direction {j}: step {step[j]:+.1e}, p1 harmonics " + " ".join(f"{n}: {v:.2f}" for n, v in d.items() if v > 0.05))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
