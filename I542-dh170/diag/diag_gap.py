#!/usr/bin/env python3
"""#542 diagnosis of the phys control's gap (pilot7: sigma_true 5.5e-29, two-start 1 - cos 1.1e-3, m1 0.96).

At the cached double-double matrix of lam_phys (f64 centre of the found zero):
  1. inverse iteration from two random starts, 14 steps: sigma = |S y| / |y| and the cosine to the previous iterate,
     and the cosine between the two starts, per step.
  2. deflated inverse iteration (y0 and i*y0 removed in double-double each step): sigma_1 and sigma_2, as upper bounds.
  3. m1, m2, k* of each vector, and of the exactly known translation mode dz/dtheta in the same scalings.
"""
import json
import math
import os
import sys
import time

import numpy as np

sys.path.insert(0, "/home/nathan/Source/i542_code")
import inst542dd as D  # noqa: E402
import inst542 as I  # noqa: E402
import multidouble as md  # noqa: E402

log = lambda *a: print(time.strftime("%H:%M:%S", time.gmtime()), *a, flush=True)
spec = json.load(open("/home/nathan/Source/i542_code/spec_D55_pilot.json"))
M = 48
base = D.RealDD(spec["states"]["48"], 23, M, os.path.expanduser(spec.get("cache", "~/Source/i542_cache")), 8, log=log, fmax=1e-15)
lc = complex(2.0476841277121482, -6.245004513516506e-17)
mdl = base.model(lc)
n = mdl.n
Ah, Al = D.block(mdl.at(0j))
rng = np.random.default_rng(7)


def norm(vh):
    return float(np.linalg.norm(vh))


def sigma(yh, yl):
    rh, rl = md.dd_matvec(Ah, Al, yh, yl)
    return float(np.linalg.norm(rh + rl) / norm(yh))


def cosc(a, b):
    a, b = D.tocomplex(a, n), D.tocomplex(b, n)
    return 1.0 - abs(np.vdot(a, b)) / (np.linalg.norm(a) * np.linalg.norm(b))


def step(vh, vl):
    xh, xl = md.dd_solve(Ah, Al, vh, vl)
    sc = 2.0 ** (-round(math.log2(norm(xh))))
    return xh * sc, xl * sc


def J(vh, vl):
    return np.r_[-vh[n:], vh[:n]], np.r_[-vl[n:], vl[:n]]


def deflate(xh, xl, basis):
    for _ in range(2):
        for bh, bl in basis:
            d0 = md.dd_dot(bh, bl, xh, xl)[0]
            nb = md.dd_dot(bh, bl, bh, bl)[0]
            xh, xl = md.dd_axpy(xh, xl, -d0 / nb, bh, bl)
    return xh, xl


log("1. inverse iteration, two starts")
va = (rng.standard_normal(2 * n), np.zeros(2 * n))
vb = (rng.standard_normal(2 * n), np.zeros(2 * n))
prev_a = prev_b = None
for k in range(1, 15):
    va = step(*va)
    vb = step(*vb)
    ca = cosc(va[0], prev_a) if prev_a is not None else float("nan")
    cb = cosc(vb[0], prev_b) if prev_b is not None else float("nan")
    log(f"  step {k}: sigma A {sigma(*va):.2e} B {sigma(*vb):.2e}; 1-cos to previous A {ca:.1e} B {cb:.1e}; "
        f"1-cos A vs B {cosc(va[0], vb[0]):.1e}")
    prev_a, prev_b = va[0].copy(), vb[0].copy()
y0 = va

log("2. deflated inverse iteration")
basis = [y0, J(*y0)]
vecs = [y0]
for j in (1, 2):
    v = (rng.standard_normal(2 * n), np.zeros(2 * n))
    prev = None
    for k in range(1, 9):
        x = step(*v)
        x = deflate(*x, basis)
        sc = 2.0 ** (-round(math.log2(norm(x[0]))))
        v = (x[0] * sc, x[1] * sc)
        c = cosc(v[0], prev) if prev is not None else float("nan")
        log(f"  vector {j} step {k}: sigma {sigma(*v):.2e}; 1-cos to previous {c:.1e}")
        prev = v[0].copy()
    vecs.append(v)
    basis += [v, J(*v)]

log("3. measures (y scaled; blk = x / Dcb; phys = x)")
Dc, Dcb = base.Dc, base.Dcb


def show(name, y):
    y = y / np.linalg.norm(y)
    x = Dc * y
    a, b, c = I.measures(y, M, 23), I.measures(x / Dcb, M, 23), I.measures(x, M, 23)
    log(f"  {name}: m1 {a['m1']:.3e} m2 {a['m2']:.3e} k* {a['kstar']} | blk m1 {b['m1']:.3e} m2 {b['m2']:.3e} "
        f"| phys m1 {c['m1']:.3e} m2 {c['m2']:.3e}")


for j, v in enumerate(vecs):
    show(f"inverse-iteration vector {j} (sigma {sigma(*v):.1e})", D.tocomplex(v[0], n))
dz = I.dtheta(base.zbase(), M)
show("translation mode dz/dtheta (known)", (dz / Dc).astype(complex))
saved = np.load("/home/nathan/Source/i542_out/I542-dh170/pilot_D55/vec_55.0351_M48_control_phys.npz")
log(f"  saved vector keys {list(saved.keys())}")
xs = saved[list(saved.keys())[0]]
log(f"  saved x shape {xs.shape} dtype {xs.dtype}")
show("saved phys control x", xs / Dc)
log("done")
