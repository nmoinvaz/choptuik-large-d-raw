"""Step 8's monitor on a nest record: the equilibrated condition number of Dg at every evaluation and the stall rule.

    python3 step8.py REC [--from=5] [--selftest]

Condition number: rows and columns of Dg scaled to unit max norm, 30 alternating sweeps, singular values at 50 digits
(mpmath), as m7/nest/cond_by_iter.txt. Stall rule, on step 8's evaluations only (it >= --from): the evaluations after
an H5 step, P_0, P_1, ...; at P_j (j >= 3) the smallest max|g| of P_{j-2}, P_{j-1}, P_j must be at most a tenth of the
smallest max|g| of P_0 .. P_{j-3}, else STALL (exit 1). --selftest runs planted sequences: a converging one must pass
and a flat one must stall.
"""
import json
import sys

import mpmath as mp

mp.mp.dps = 50


def val(s):
    return mp.mpf(s.lstrip('[').split()[0].split('+/-')[0])


def eq_cond(Dg):
    D = mp.matrix([[val(x) for x in r] for r in Dg])
    n = D.rows
    for _ in range(30):
        for i in range(n):
            m = max(abs(D[i, j]) for j in range(n))
            for j in range(n):
                D[i, j] /= m
        for j in range(n):
            m = max(abs(D[i, j]) for i in range(n))
            for i in range(n):
                D[i, j] /= m
    s = sorted(mp.svd_r(D, compute_uv=False), reverse=True)
    return s[0] / s[-1]


def stall(post):
    """post: [(it, max|g|)] of the evaluations after H5 steps; returns the it of the first stall or None"""
    for j in range(3, len(post)):
        if min(g for _, g in post[j - 2:j + 1]) > min(g for _, g in post[:j - 2]) / 10:
            return post[j][0]
    return None


if "--selftest" in sys.argv:
    good = [(i, 10.0 ** -(4 + 3 * i)) for i in range(6)]
    flat = [(0, 1e-5), (1, 1e-6), (2, 5e-6), (3, 2e-6), (4, 3e-6)]
    res = (stall(good), stall(flat))
    ok = res[0] is None and res[1] == 4
    print(f"SELFTEST {'PASS' if ok else 'FAIL'}: converging -> {res[0]}, flat -> stall at {res[1]}")
    sys.exit(0 if ok else 1)
rec = sys.argv[1]
start = int(next((a.split("=")[1] for a in sys.argv if a.startswith("--from=")), 5))
h = json.load(open(rec))["history"]
post = []
for e in h:
    if e["it"] < start:
        continue
    prev = h[e["it"] - 1]["mode"] if e["it"] > 0 else "-"
    if prev == "H5":
        post.append((e["it"], e["g_max"]))
    print(f"it {e['it']:2d} after {prev:4s} -> {e['mode']:4s} max|g| {e['g_max']:.3e} (outer {e['g_max_outer']:.1e}) "
          f"full step {max(e['full_step_outer'], e['full_step_inner']):.2e} H5 step {e.get('H5_step', float('nan')):.2e} "
          f"cond {mp.nstr(eq_cond(e['Dg']), 3)} ({e['sec']:.0f} s)")
s = stall(post)
print(f"evaluations after an H5 step: {[i for i, _ in post]}; " + (f"STALL at it {s}" if s is not None else "no stall"))
sys.exit(1 if s is not None else 0)
