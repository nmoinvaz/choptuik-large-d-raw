#!/usr/bin/env python3
"""Is a far point's Delta shift s_k the patch's error being removed? (#1146, t5's test of 2026-12-03 after h19 at D 50000.)

The held value of harmonic k is the patch: the degree-3 fit in 1/n through D 4628, 5555, 6666, 8000 (patch_held2.py), n = D - 2.
Quantities, (a, b) vectors in sqrt(n) units, relative:
  d_k(D)  distance of the held value from the released one, |c_released - c_held| / |c_released|. At D 50000 from the tail
          states (h13_M48_ph.npz held; release_ls_h<k>_D50000.0000.npz released); at D 10000, 20000 and 32000 from the
          far rows of harmonics_vs_D_k23.csv against the patch cubic (moved_flags.py checked that the cubic is the held value:
          its step test and patch test agree on every row). A stage that took no step leaves the held value as the released
          one, so d_k is 0 (below 1e-25) there and says nothing about the patch's error.
  p_k(D)  the patch's error without any step: |cubic - Q4| / |Q4|, Q4 the degree-4 interpolation in 1/n through the five
          largest ladder D below the far points (4000, 4628, 5555, 6666, 8000); Q5 adds D 3214 and |Q4 - Q5| / |Q5| is its
          spread over a fit choice (not an enclosure).
  s_k(D)  the own shift of the release (release_shifts.py: taken + pending - carried), far_shifts.csv.
Criteria, written before the first run:
  V  p_k predicts d_k where a step moved k >= 15: p_k / d_k within [0.67, 1.5] on every such cell, else the absolute scale of
     p_k is not used. (Run result: k = 15 passes at both D; k = 17 at D 50000 gives 6.5, BAD, and at k = 19 the spread
     |Q4 - Q5| is larger than p_k itself. The absolute p_k is therefore not used at k >= 17.)
Added after V failed (the first design, g_k = |s_k| / p_k per D, rested on the absolute scale; its numbers are printed below
for the record and carry no verdict):
  R  scale-free: R_k(D) = [|s_k(D)| / |s_k(50000)|] / [p_k(D) / p_k(50000)] for D 10000 and 20000. p_k's ratios across D
     are the extrapolation geometry (the same quartic term at every k); where a step moved the harmonic d_k's ratios equal them
     (k = 13 and 15, printed). A shift that is the patch's error with a gain independent of D gives R = 1. Verdict at k: OK when
     both R lie in [1/3, 3], BAD when either lies below 1/10 or above 10, WATCH otherwise. A cell whose |s_k| is at its D's
     floor (the largest |s| of h19, h21, h23 there, which carry random signs) is an upper bound on the shift, so R is then an
     upper bound; one below 1/10 stands as BAD.
  The control --mutate sets s_19 at D 10000 and 20000 to what R = 1 gives; R must then read OK at k = 19 (exit 1 when not).
  The planted run feeds R synthetic shifts with R = 1 (every verdict OK) and the same with s_19 at the low D cut by 1e-3
  (k = 19 BAD, k = 15 and 17 unchanged OK); exit 1 when either fails.

    python3 patch_vs_shift.py HP far_shifts.csv far_shifts_D50000_0303.csv TAILDIR OUT.csv [--mutate]
"""
import csv
import math
import os
import sys

import mpmath as mp

HP, CSV, CSV50, TAIL, OUT = sys.argv[1:6]
MUT = "--mutate" in sys.argv
sys.path.insert(0, HP)
import harmonics_vs_D as H  # noqa: E402
from moved_flags import cubic, rel  # noqa: E402

mp.mp.dps = 60
K23 = os.environ["K23_CSV"]  # harmonics_vs_D_k23.csv of raw I1161-mac
SRC = (4628, 5555, 6666, 8000)
Q4 = (4000,) + SRC
Q5 = (3214,) + Q4
FAR = (10000, 20000, 50000)
KS = (13, 15, 17, 19)
BAR = mp.mpf("1e-25")


def u_of(D):
    return 1 / (mp.mpf(D) - 2)


def interp(rows, k, nodes, Dt):
    xs = [u_of(D) for D in nodes]
    xt = u_of(Dt)
    out = []
    for j in (0, 1):
        v = mp.mpf(0)
        for i, D in enumerate(nodes):
            t = rows[(D, k)][j]
            for m in range(len(nodes)):
                if m != i:
                    t *= (xt - xs[m]) / (xs[i] - xs[m])
            v += t
        out.append(v)
    return out


rows = {}
for r in csv.DictReader(open(K23)):
    rows.setdefault((int(float(r["D"])), int(r["k"])), (mp.mpf(r["a_k_sqrt_n"]), mp.mpf(r["b_k_sqrt_n"])))

# D 50000 from the tail states
n50 = mp.mpf(50000) - 2
state = {}
for name, tag in (("held", "h13_M48_ph.npz"), (13, "release_ls_h13_D50000.0000.npz"), (15, "release_ls_h15_D50000.0000.npz"),
                  (17, "release_ls_h17_D50000.0000.npz"), (19, "release_ls_h19_D50000.0000.npz")):
    parts, meta = H.load(os.path.join(TAIL, tag))
    n = mp.mpf(meta["D_str"]) - 2
    assert n == n50
    c = H.coeffs(parts, int(meta["M"]), [13, 15, 17, 19, 21])
    state[name] = {k: (c[k][0] * mp.sqrt(n), c[k][1] * mp.sqrt(n)) for k in c}
rel50 = {k: state[k][k] for k in KS}  # harmonic k of the state that released k
held50 = {k: state["held"][k] for k in KS}
for k in KS:
    rows[(50000, k)] = rel50[k]

shift = {}
for path, Ds in ((CSV, ("10000", "20000")), (CSV50, ("50000",))):
    for r in csv.DictReader(open(path)):
        if r["M"] == "48" and r["D"] in Ds:
            shift[(int(r["D"]), int(r["harm"]))] = (float(r["shift"]), int(r["steps"]), r["outcome"])
floor = {}
for D in FAR:
    v = [abs(shift[(D, k)][0]) for k in (19, 21, 23) if (D, k) in shift]
    floor[D] = max(v) if D != 50000 else None

# the held value against the cubic at D 50000: the states and the fit must agree
for k in KS:
    e = rel(cubic(rows, k, 50000), held50[k])
    print(f"held value of h{k} in h13_M48_ph.npz against the patch cubic: {mp.nstr(e, 3)}")
print()

cells = {}
for D in FAR:
    for k in KS:
        cub = cubic(rows, k, D)
        q4 = interp(rows, k, Q4, D)
        q5 = interp(rows, k, Q5, D)
        p = rel(cub, q4)
        spread = rel(q4, q5)
        d = rel(rel50[k], held50[k]) if D == 50000 else (rel(cub, rows[(D, k)]) if (D, k) in rows else None)
        s, steps, outc = shift[(D, k)] if (D, k) in shift else (None, None, None)
        cells[(D, k)] = dict(p=p, spread=spread, d=d, s=s, steps=steps)

print(f"{'D':>6} {'k':>3} {'steps':>5} {'d_k (held vs released)':>23} {'p_k (cubic vs Q4)':>18} {'Q4 vs Q5':>9} {'|s_k|':>10}")
bad = []
for D in FAR:
    for k in KS:
        c = cells[(D, k)]
        moved = c["d"] is not None and c["d"] > BAR
        print(f"{D:>6} {k:>3} {str(c['steps']):>5} {mp.nstr(c['d'], 4):>23} {mp.nstr(c['p'], 4):>18} {mp.nstr(c['spread'], 3):>9} "
              f"{abs(c['s']):10.3e}{'  moved' if moved else '  no step'}")

print("\nV: p_k against d_k where a step moved k >= 15 (pass: ratio within [0.67, 1.5])")
vbad = 0
for D in FAR:
    for k in KS:
        c = cells[(D, k)]
        if k >= 15 and c["d"] is not None and c["d"] > BAR:
            ratio = c["p"] / c["d"]
            ok = 0.67 <= ratio <= 1.5
            vbad += not ok
            print(f"  D {D} k {k}: p/d = {mp.nstr(ratio, 4)}  {'OK' if ok else 'BAD'}")
print(f"  V verdict: {'OK' if not vbad else 'BAD: p_k is not used as the patch error'}")
if vbad:
    bad.append("V")


def e_of(D, k):
    c = cells[(D, k)]
    return c["d"] if (c["d"] is not None and c["d"] > BAR) else c["p"]


def at_floor(D, k):
    return floor[D] is not None and k >= 19 and abs(cells[(D, k)]["s"]) <= floor[D] * 1.0000001


def run_R(shifts, label, quiet=False):
    out = {}
    if not quiet:
        print(f"\nR ({label}): the shift's fall with D against the patch error's fall, R = [s(D)/s(50000)] / [p(D)/p(50000)]")
    for k in (13, 15, 17, 19):
        rs = {}
        for D in (10000, 20000):
            rs[D] = (abs(shifts[(D, k)]) / abs(shifts[(50000, k)])) / float(cells[(D, k)]["p"] / cells[(50000, k)]["p"])
        v = ("OK" if all(1 / 3 <= r <= 3 for r in rs.values()) else
             "BAD" if any(r < 0.1 or r > 10 for r in rs.values()) else "WATCH")
        out[k] = v
        if not quiet:
            ub = [D for D in (10000, 20000) if at_floor(D, k)]
            dr = ""
            if cells[(10000, k)]["d"] is not None and cells[(10000, k)]["d"] > BAR and cells[(50000, k)]["d"] > BAR:
                dr = "  d ratios " + ", ".join(f"{float(cells[(D, k)]['d'] / cells[(50000, k)]['d']):.4g}" for D in (10000, 20000))
            elif cells[(20000, k)]["d"] > BAR and cells[(50000, k)]["d"] > BAR:
                dr = f"  d ratio (D 20000) {float(cells[(20000, k)]['d'] / cells[(50000, k)]['d']):.4g}"
            pr = ", ".join(f"{float(cells[(D, k)]['p'] / cells[(50000, k)]['p']):.4g}" for D in (10000, 20000))
            print(f"  k {k}: p ratios (D 10000, 20000) {pr}{dr}; shift ratios " +
                  ", ".join(f"{float(abs(shifts[(D, k)]) / abs(shifts[(50000, k)])):.3e}" for D in (10000, 20000)) +
                  "; R " + ", ".join(f"{rs[D]:.3e}{'(<=)' if D in ub else ''}" for D in (10000, 20000)) + f": {v}" +
                  ("  [(<=): shift at its D's floor, R an upper bound]" if ub else ""))
    return out


S0 = {key: v[0] for key, v in shift.items()}
if MUT:
    for D in (10000, 20000):
        S0[(D, 19)] = abs(S0[(50000, 19)]) * float(cells[(D, 19)]["p"] / cells[(50000, 19)]["p"])
        floor[D] = None
    print(f"--mutate: s_19 at D 10000 and 20000 set to the R = 1 values {S0[(10000, 19)]:.3e}, {S0[(20000, 19)]:.3e}")
verd = run_R(S0, "mutated" if MUT else "measured")

if not MUT:
    print("\nwhat a patch-error shift at h19 (R = 1) would be at the low D, against the measured:")
    for D in (10000, 20000):
        pred = abs(S0[(50000, 19)]) * float(cells[(D, 19)]["p"] / cells[(50000, 19)]["p"])
        print(f"  D {D}: R = 1 gives {pred:.3e}; measured {abs(S0[(D, 19)]):.3e} (floor {floor[D]:.3e}): {pred / abs(S0[(D, 19)]):.3g}x below")
    print("so, if the shift were the patch's error with a gain independent of D (as at k = 15 and 17), its share of s_19(50000) is at most:")
    for D in (10000, 20000):
        part = abs(S0[(D, 19)]) / float(cells[(D, 19)]["p"] / cells[(50000, 19)]["p"])
        print(f"  from D {D}: {part:.3e} = {part / abs(S0[(50000, 19)]):.2e} of {abs(S0[(50000, 19)]):.3e}")

    print("\nthe first design (g_k = |s_k| / e_k with the absolute p_k), printed for the record, no verdict (V failed):")
    for k in (15, 17, 19):
        print(f"  k {k}: " + ", ".join(f"D {D} g {abs(cells[(D, k)]['s']) / float(e_of(D, k)):.3e}" for D in FAR))

print("\nplanted (synthetic shifts with R = 1):")
syn = {(D, k): abs(shift[(50000, k)][0]) * float(cells[(D, k)]["p"] / cells[(50000, k)]["p"]) for D in FAR for k in (13, 15, 17, 19)}
fl = dict(floor)
floor.update({D: None for D in FAR})
pv = run_R(syn, "planted, R = 1")
syn2 = dict(syn)
for D in (10000, 20000):
    syn2[(D, 19)] *= 1e-3
pv2 = run_R(syn2, "planted, s_19 at the low D cut by 1e-3")
floor.update(fl)
planted_ok = all(v == "OK" for v in pv.values()) and pv2[19] == "BAD" and all(pv2[k] == "OK" for k in (13, 15, 17))
print(f"planted: {'passed' if planted_ok else 'FAILED'}")

with open(OUT, "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["D", "k", "steps", "d_held_vs_released", "p_cubic_vs_Q4", "spread_Q4_Q5", "abs_shift", "at_floor"])
    for D in FAR:
        for k in KS:
            c = cells[(D, k)]
            w.writerow([D, k, c["steps"], mp.nstr(c["d"], 6), mp.nstr(c["p"], 6), mp.nstr(c["spread"], 4), f"{abs(c['s']):.6e}",
                        int(at_floor(D, k))])
if MUT:
    print(f"\ncontrol --mutate: k = 19 verdict {verd[19]}; expected OK: {'fired' if verd[19] == 'OK' else 'DID NOT FIRE'}")
    sys.exit(0 if verd[19] == "OK" else 1)
sys.exit(0 if (not bad and planted_ok) else 1)
