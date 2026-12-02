"""#1129: join_start's step doubling on the guesses (raw README, written before the runs).
a = V^T (z - z0) for each guess at h 1 and h 0.5 (configuration 4b's V), and the step-doubling differences from the
join logs.

    realstart_h.py --pairs=G1:realstart/G1_zJ0.5.npz:realstart/G1h05_zJ0.5.npz:realstart/join_G1.log:realstart/join_G1h05.log,...
        [--z0=start/D1000_zJ0.5.npz] [--kp=s2/K_D1000.npz] [--rk=28] [--sbar=1.144e-25]

Pass per pair: (1) p's step-doubling difference falls >= 1e6x from h 1 to h 0.5; (2) max_k |a_k(h 0.5) - a_k(h 1)|
<= 1e-6 max_k |a_k(h 1)| and |w.a(h 0.5) - w.a(h 1)| <= 1e-6 |w.a(h 1)|.
Controls: (C3) the first pair's h 0.5 against the last pair's h 1 must fail (2); (C4) the first pair's h 1 log against
itself must fail (1). Exit 0 iff every pair passes and both controls fire.
"""
import re
import sys
import time

import mpmath as mp
import numpy as np

import realstart as rs

b, fz, q, opt = rs.b, rs.fz, rs.q, rs.opt
DROP, REL = 1e6, 1e-6


def sd(log):
    m = re.search(r"step doubling: (\d+) against (\d+) steps, relative difference p ([0-9.e+-]+)", open(log).read())
    return int(m.group(1)), float(m.group(3))


def avec(Va, w, path, z0, L):
    z, _ = b.load_o(path)
    z = [np.ascontiguousarray(x) for x in z]
    dz = fz.zdiff(z, z0, L)
    a = [mp.fsum(fz.mpm(Va[i, k]) * dz[i] for i in range(L)) for k in range(len(w))]
    return a, mp.fsum(w[k] * a[k] for k in range(len(w)))


def cmp2(name, a1, p1, a2, p2):
    da = max(abs(x - y) for x, y in zip(a1, a2))
    m1 = max(abs(x) for x in a1)
    ra, rp = float(da / m1), float(abs(p2 - p1) / abs(p1))
    ok = ra <= REL and rp <= REL
    print(f"{name}: max|a| {float(m1):.6e} -> {float(max(abs(x) for x in a2)):.6e}; max_k |a_k diff| {float(da):.3e} "
          f"(rel {ra:.2e}); w.a {float(p1):+.10e} -> {float(p2):+.10e} (rel {rp:.2e}); bar {REL:g}: "
          f"{'PASS' if ok else 'FAIL'}", flush=True)
    return ok


def main():
    t0 = time.time()
    pairs = [p.split(":") for p in opt("pairs", "").split(",") if p]
    z0p = opt("z0", "start/D1000_zJ0.5.npz")
    z0, mt, M, L, D, N, ksf = b.start(z0p)
    b.head("realstart_h", z0p, mt, ksf, N)
    fz.NMAX = 10 ** 6
    K, Ki, gain = fz.kmats(np.load(opt("kp", "s2/K_D1000.npz")), L)
    sv = fz.ritz(Ki, L, k=int(opt("rk", "28")))
    Va, Ua, w, info = fz.frozen(K, Ki, L, sv, float(opt("sbar", "1.144e-25")))
    print(f"V: n {info['n']}, |w|^2 {info['vDelta2']:.13e}; {time.time() - t0:.0f} s", flush=True)
    ok, res = True, []
    for nm, f1, f2, l1, l2 in pairs:
        (n1, s1), (n2, s2) = sd(l1), sd(l2)
        drop = s1 / s2 if s2 else float("inf")
        ok1 = drop >= DROP
        print(f"{nm}: step doubling in p, {n1} against {2 * n1} steps {s1:.3e}; {n2} against {2 * n2} steps "
              f"{s2:.3e}; falls {drop:.3e}x (>= {DROP:g}): {'PASS' if ok1 else 'FAIL'}", flush=True)
        a1, p1 = avec(Va, w, f1, z0, L)
        a2, p2 = avec(Va, w, f2, z0, L)
        ok2 = cmp2(f"{nm}: h 1 against h 0.5", a1, p1, a2, p2)
        ok = ok and ok1 and ok2
        res.append((a1, p1, a2, p2))
    c3 = not cmp2(f"C3, {pairs[0][0]} at h 0.5 against {pairs[-1][0]} at h 1", res[-1][0], res[-1][1], res[0][2],
                  res[0][3])
    print(f"C3: must fail (2): {'fired' if c3 else 'DID NOT FIRE'}", flush=True)
    s1 = sd(pairs[0][3])[1]
    c4 = not (s1 / s1 >= DROP)
    print(f"C4, {pairs[0][3]} against itself: falls {s1 / s1:.1f}x: {'fired' if c4 else 'DID NOT FIRE'}", flush=True)
    ok = ok and c3 and c4
    print(f"realstart_h: {'every pair passes, controls fired' if ok else 'a pair or a control is wrong'}; "
          f"{time.time() - t0:.0f} s; rc {0 if ok else 1}; {q.utc()}", flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
