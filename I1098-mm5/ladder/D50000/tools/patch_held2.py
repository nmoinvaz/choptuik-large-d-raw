"""p1's held harmonics (5-13, or a tail band at M 48) of a form-S state set to a fit in 1/n to released ladder states
(#1098 far points).

The held system holds p1's harmonics 5-13 at its guess's values; release_ls then frees them one at a time. A guess
chained through held states carries their error into every later point (3e-9 to 4.4e-7 at D 8000's jump), and each
release spends outer steps removing it. Here each harmonic's two coefficients, times sqrt(n) as form_s.scale_s scales
p1, are fitted by least squares in 1/n of degree DEG to the sources' released values (pinning.band_coeffs, all eight
parts, 60 digits) and put into STATE's p1 samples in place of its own (the other harmonics unchanged to 1e-60). A
fit to D 3214-6666 (degree 3) gave D 8000's released harmonics to 2.5e-16 or better; the degree DEG - 1 fit's
difference is printed as the spread. The new state is no longer a held solution: release_ls's first inner solve
re-converges its free unknowns. Exits non-zero when the written state's harmonics differ from the fit by more than
1e-40 or another harmonic moved by more than 1e-60.

    python3 patch_held2.py HP STATE OUT DEG SRC1,SRC2,... [--harms=5,7,9,11,13] [--truth=RELEASED] [--mutate=k5]

--harms: the harmonics set (5-13 by default, the M 32 held band). At M 48 the tail starts from the resampled kfree-13
state, whose harmonics 15 and up are held at zero; --harms=13,15,...,23 sets them to the fit to released M 48 states, so
each tail release starts near its value. M is the state's own; every source must share it.

--truth: also print the fit's and STATE's distance from a released state at STATE's D (a check, not used).
--mutate=k5: the control; the first harmonic's written coefficient moved by 1e-12 after the fit, which the check must
catch.
"""
import os
import sys

hp, path, out, deg, srcs = sys.argv[1:6]
flags = dict(a[2:].split("=", 1) for a in sys.argv[6:] if a.startswith("--"))
sys.path.insert(0, hp)
import numpy as np  # noqa: E402
import mpmath as mp  # noqa: E402
from octo_corrector import load_o, save_o  # noqa: E402
from pinning import band_coeffs  # noqa: E402

HK = [int(k) for k in flags.get("harms", "5,7,9,11,13").split(",")]
mp.mp.dps = 60


def coeffs(z8, ks):
    return band_coeffs(np.asarray(z8[0])[:M], np.asarray(z8[1])[:M], M, ks, exact=True,
                       rest=[np.asarray(p)[:M] for p in z8[2:]])


def n_of(meta):
    return mp.mpf(meta["D_str"]) - 2


def lsq(xs, ys, d):
    """least-squares polynomial of degree d through (xs, ys), at 60 digits; returns its coefficients, constant first"""
    A = mp.matrix([[x ** j for j in range(d + 1)] for x in xs])
    b = mp.matrix(ys)
    return mp.lu_solve(A.T * A, A.T * b)


def fit_at(rows, xt, d):
    """each held harmonic's (a, b) at 1/n = xt from the sources' sqrt(n)-scaled coefficients"""
    s = max(r[0] for r in rows)  # 1/n scaled to at most 1, for the normal equations' conditioning
    xs = [r[0] / s for r in rows]
    out_ = []
    for i in range(len(HK)):
        ab = []
        for j in range(2):
            c = lsq(xs, [r[1][i][j] for r in rows], d)
            ab.append(sum(c[p] * (xt / s) ** p for p in range(d + 1)))
        out_.append(ab)
    return out_


z8, meta = load_o(path)
M = int(meta["M"])
ALL = list(range(1, M, 2))  # the half grid's M samples carry harmonics 1, 3, ..., M - 1
d = int(deg)
nt = n_of(meta)
xt = 1 / nt
rows = []
for p in srcs.split(","):
    zs, ms = load_o(p)
    if int(ms["M"]) != M:
        raise SystemExit(f"source {p} has M {ms['M']}, the state M {M}")
    ns = n_of(ms)
    rows.append((1 / ns, [(a * mp.sqrt(ns), b * mp.sqrt(ns)) for a, b in coeffs(zs, HK)], float(ms["D"])))
rows.sort(key=lambda r: -r[0])
if len(rows) < d + 1:
    raise SystemExit(f"degree {d} needs at least {d + 1} sources")
fit = [[v / mp.sqrt(nt) for v in ab] for ab in fit_at(rows, xt, d)]
lo = [[v / mp.sqrt(nt) for v in ab] for ab in fit_at(rows, xt, d - 1)] if d >= 1 else None
old = coeffs(z8, HK)
other_old = coeffs(z8, [k for k in ALL if k not in HK])
put = [list(ab) for ab in fit]
if flags.get("mutate") == "k5":
    put[0][0] += mp.mpf("1e-12")
with mp.workdps(160):
    N = 2 * M
    p1 = [sum(mp.mpf(float(z8[q][j])) for q in range(8)) for j in range(M)]
    for j in range(M):
        th = 2 * mp.pi * j / N
        p1[j] += sum((put[i][0] - old[i][0]) * mp.cos(k * th) + (put[i][1] - old[i][1]) * mp.sin(k * th)
                     for i, k in enumerate(HK))
    new = [np.array(z8[q], dtype=float) for q in range(8)]
    for j in range(M):
        v = p1[j]
        for q in range(8):
            f = float(v)
            new[q][j] = f
            v -= mp.mpf(f)
got = coeffs(new, HK)
other_new = coeffs(new, [k for k in ALL if k not in HK])
e_fit = max(max(abs(g[0] - f[0]), abs(g[1] - f[1])) for g, f in zip(got, fit))
e_oth = max(max(abs(g[0] - f[0]), abs(g[1] - f[1])) for g, f in zip(other_new, other_old))
tru = coeffs(load_o(flags["truth"])[0], HK) if "truth" in flags else None
print(f"D {mp.nstr(nt + 2, 12)} ({os.path.basename(path)}), degree {d} in 1/n, sources D {[r[2] for r in rows]}")
hdr = f"{'k':>3} {'|c_k|':>10} {'|fit - state|':>14} {'spread (deg-1)':>15}"
print(hdr + (f" {'|fit - truth|':>14} {'|state - truth|':>16}" if tru else ""))


def dist(u, v):
    return mp.sqrt((u[0] - v[0]) ** 2 + (u[1] - v[1]) ** 2)


for i, k in enumerate(HK):
    s = (f"{k:>3} {mp.nstr(mp.sqrt(fit[i][0] ** 2 + fit[i][1] ** 2), 3):>10} {mp.nstr(dist(fit[i], old[i]), 3):>14} "
         f"{mp.nstr(dist(fit[i], lo[i]), 3) if lo else '-':>15}")
    if tru:
        s += f" {mp.nstr(dist(fit[i], tru[i]), 3):>14} {mp.nstr(dist(old[i], tru[i]), 3):>16}"
    print(s)
print(f"check: written harmonics {HK[0]}-{HK[-1]} vs the fit {mp.nstr(e_fit, 3)} (bar 1e-40), other harmonics moved "
      f"{mp.nstr(e_oth, 3)} (bar 1e-60)")
if not (e_fit <= mp.mpf("1e-40") and e_oth <= mp.mpf("1e-60")):
    print("FAIL: the written state does not carry the fit")
    sys.exit(1)
m = dict(meta)
m["held"] = (f"{HK[0]}-{HK[-1]} from patch_held2.py, degree {d} in 1/n to released states at D "
             f"{[r[2] for r in rows]}")
m["patched_from"] = os.path.basename(path)
save_o(out, new, m)
print(f"saved {out}")
