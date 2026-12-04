"""Size of the change in the quad-double jets between two multidouble builds, and each build's distance from the
octo-double jet of the same state.

    python3 -I jet_size.py NEW.npz OLD.npz [--out=table.txt]

Inputs are jet_dump.py's arrays (keys dd_M_n, qd_M_n, od_M_n, shape (nout, parts, N)). Every value is the exact sum of
its parts (integers scaled by 2^1200), so no rounding enters a difference.

Units (each stated where quoted):
  qd ulp of x   2^(floor(log2|x|) - 211), the unit in the last place of a 212-bit significand, per entry
  u s_k         2^-212 times s_k = max_i |x_ki| over the entries of the same jet order k of the same output
Pass bar, fixed before the data were read: an output is OK when the largest |x - od| / s_k over its orders is at most
2^-200 (4096 u), BAD above it. The bar is generous for sums of a few thousand terms in a 212-bit format, and the
dd jet (about 2^-104) must read BAD against it: that and the planted perturbations below are the controls.
Exit 1 when a control does not fire or a self comparison is not zero.
"""
import math
import sys

import numpy as np

S = 1200
BAR = 2.0**-200
U = 2.0**-212


def exact(a):
    """a: array (nout, parts, N) of floats -> list over orders of lists over entries of ints (value * 2^S)"""
    out = []
    for k in range(a.shape[0]):
        row = []
        for i in range(a.shape[2]):
            t = 0
            for p in range(a.shape[1]):
                x = float(a[k, p, i])
                if x:
                    n, d = x.as_integer_ratio()
                    t += n * ((1 << S) // d)
            row.append(t)
        out.append(row)
    return out


def in_ulps(delta, x):
    """|delta| in qd ulps of x (both scaled ints); 0 for x = 0 with delta 0, inf for x = 0 with delta != 0"""
    if delta == 0:
        return 0.0
    if x == 0:
        return math.inf
    sh = abs(x).bit_length() - 212
    return abs(delta) / (1 << sh) if sh >= 0 else float(abs(delta) << -sh)


def scale(v):
    return [max(abs(x) for x in row) for row in v]


def stats(err, ref):
    """err, ref: exact values per order and entry. -> (max in u s_k, max over entries in qd ulps, median in qd ulps)"""
    s = scale(ref)
    mu = max(max(abs(e) for e in row) / sk if sk else 0.0 for row, sk in zip(err, s)) / U
    ul = [in_ulps(e, x) for er, xr in zip(err, ref) for e, x in zip(er, xr)]
    fin = [u for u in ul if math.isfinite(u)]
    return mu, max(ul), (float(np.median(fin)) if fin else 0.0), len([u for u in ul if u > 0])


def diff(a, b):
    return [[x - y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def verdict(err, ref, k0=False):
    """largest |err| / s_k over the orders and whether it is within the bar. k0: the order-0 scale is max(s_0, s_1) (M 48:
    F_0 is the converged residual, 2^-99.6, a cancellation that measures no term's size, so no qd arithmetic can meet
    2^-200 of it; rule fixed before the M 48 octo jets were formed)"""
    s = scale(ref)
    if k0:
        s[0] = max(s[0], s[1])
    worst = max(max(abs(e) for e in row) / sk if sk else 0.0 for row, sk in zip(err, s))
    return worst, worst <= BAR


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    new, old = np.load(args[0]), np.load(args[1])
    lines = []
    bad = False
    mx = {}

    def say(s=""):
        print(s, flush=True)
        lines.append(s)

    say(f"new: {args[0]} (hpkernel {new['hpkernel']})")
    say(f"old: {args[1]} (hpkernel {old['hpkernel']})")
    say("units: qd ulp = 2^(floor(log2|x|) - 211) per entry; u s_k = 2^-212 x max |x| of the same jet order; "
        f"bar {BAR:.3e} = 2^-200 s_k")
    say()
    say("1. the change, new - old (exact), per differing output (qd part q of the qd jet at nout)")
    say(f"{'M':>3} {'nout':>4} {'q':>2} {'entries differing':>18} {'max |d| qd ulps (of the entry)':>32} {'max |d| / (u s_k)':>20}")
    for M in (32, 48):
        for n in (8, 20):
            key = f"qd_{M}_{n}"
            a, b = new[key], old[key]
            ex_a, ex_b = exact(a), exact(b)
            d = diff(ex_a, ex_b)
            s = scale(ex_b)
            for q in range(4):
                dq = a[:, q, :] != b[:, q, :]
                cnt = int(dq.sum())
                if not cnt:
                    say(f"{M:>3} {n:>4} {q:>2} {0:>18} {'-':>32} {'-':>20}")
                    continue
                msk = [[bool(dq[k, i]) for i in range(dq.shape[1])] for k in range(dq.shape[0])]
                ul = max(in_ulps(d[k][i], ex_b[k][i]) for k in range(len(d)) for i in range(len(d[k])) if msk[k][i])
                mu = max(abs(d[k][i]) / s[k] for k in range(len(d)) for i in range(len(d[k])) if msk[k][i] and s[k]) / U
                say(f"{M:>3} {n:>4} {q:>2} {cnt:>18} {ul:>32.3g} {mu:>20.3g}")
                mx[(M, n)] = (max(ul, mx.get((M, n), (0, 0))[0]), max(mu, mx.get((M, n), (0, 0))[1]))
    say()
    say("   largest change over the parts, and the ratio of M 48's to M 32's (t5's condition for reading M 48 by M 32)")
    for n in (8, 20):
        (u32, m32), (u48, m48) = mx[(32, n)], mx[(48, n)]
        say(f"   nout {n}: M 32 {u32:.3g} qd ulps, {m32:.3g} u s_k; M 48 {u48:.3g} qd ulps, {m48:.3g} u s_k; "
            f"ratio M48/M32 {u48 / u32:.3g} (ulps), {m48 / m32:.3g} (u s_k)")
    say()
    say("   M 48 nout 20 per order k: log2 s_k (the largest entry, new), log2 of the largest |new - old| / s_k, entries differing")
    a48, b48 = exact(new["qd_48_20"]), exact(old["qd_48_20"])
    d48 = diff(a48, b48)
    s48 = scale(a48)
    for k in range(20):
        say(f"   k {k:>2}  log2 s_k {math.log2(s48[k]) - S:7.1f}  change {math.log2(max(abs(x) for x in d48[k]) / s48[k]):7.1f}  "
            f"{sum(1 for x in d48[k] if x):>5} of {len(d48[k])}")
    say("   (at k 0 the state is a converged solution, so F_0 is its small residual and s_0 is no scale for the terms)")
    say()
    say("   the same ratio over the orders k >= 1 only (k 0 excluded), per order, in u s_k: max and median over k")
    for n in (8, 20):
        row = {}
        for M in (32, 48):
            a_, b_ = exact(new[f"qd_{M}_{n}"]), exact(old[f"qd_{M}_{n}"])
            d_, s_ = diff(a_, b_), scale(a_)
            row[M] = sorted(max(abs(x) for x in d_[k]) / s_[k] / U for k in range(1, n))
        m32, m48 = row[32][-1], row[48][-1]
        md32, md48 = row[32][len(row[32]) // 2], row[48][len(row[48]) // 2]
        say(f"   nout {n}: M 32 max {m32:.3g} median {md32:.3g}; M 48 max {m48:.3g} median {md48:.3g}; "
            f"ratio M48/M32 max {m48 / m32:.3g}, median {md48 / md32:.3g}")
    say()
    od = {(32, n): new[f"od_32_{n}"] for n in (8, 20)}
    for opt_ in [a for a in sys.argv[1:] if a.startswith("--od48=")]:
        e = np.load(opt_[7:])
        say(f"M 48 octo jets: {opt_[7:]} (hpkernel {e['hpkernel']})")
        for n in (8, 20):
            if f"od_48_{n}" in e.files:
                od[(48, n)] = e[f"od_48_{n}"]
            if f"qd_48_{n}" in e.files:
                same = bool((e[f"qd_48_{n}"] == new[f"qd_48_{n}"]).all())
                say(f"   cross-check: that build's qd jet at M 48, nout {n}, equals the 6.8.0 bump build's bit for bit: {same}")
                bad |= not same
        say()
    say("2. distance from the octo-double jet of the same state (M 32; M 48 where the M 48 octo jet was formed)")
    say(f"{'M':>3} {'nout':>4} {'jet':<10} {'max |x-od| / (u s_k)':>22} {'max qd ulps':>12} {'median ulps':>12} {'off':>7} "
        f"{'bar':>5}   {'k0 scale s_1: max / (u s_k)':>28} {'bar':>5}")
    res = {}
    for (M, n) in sorted(od):
        odv = exact(od[(M, n)])
        # the od jet's own parts sum to the truth to 2^-420; the qd jets are read against it
        for name, arr in (("qd 6.8.0", new[f"qd_{M}_{n}"]), ("qd 6.4.0", old[f"qd_{M}_{n}"]),
                          ("dd 6.8.0", new[f"dd_{M}_{n}"]), ("dd 6.4.0", old[f"dd_{M}_{n}"])):
            err = diff(exact(arr), odv)
            mu, ulm, med, cnt = stats(err, odv)
            w, ok = verdict(err, odv)
            w2, ok2 = verdict(err, odv, k0=True)
            res[(M, n, name)] = (w, ok, err, ok2)
            say(f"{M:>3} {n:>4} {name:<10} {w / U:>22.4g} {ulm:>12.4g} {med:>12.4g} {cnt:>7} {'OK' if ok else 'BAD':>5}   "
                f"{w2 / U:>28.4g} {'OK' if ok2 else 'BAD':>5}")
        # which is closer, entry by entry
        en, eo = res[(M, n, "qd 6.8.0")][2], res[(M, n, "qd 6.4.0")][2]
        nn = sum(abs(x) < abs(y) for rn, ro in zip(en, eo) for x, y in zip(rn, ro))
        oo = sum(abs(x) > abs(y) for rn, ro in zip(en, eo) for x, y in zip(rn, ro))
        say(f"{M:>3} {n:>4} entries where 6.8.0 is closer to od: {nn}, 6.4.0 is closer: {oo}, equal: "
            f"{sum(len(r) for r in en) - nn - oo}")
    for M in (32, 48):
        if (M, 20) not in od:
            continue
        say(f"   per order k at M {M}, nout 20: log2 of the largest |x - od| / s_k, and s_k itself, log2")
        odv = exact(od[(M, 20)])
        en, eo = res[(M, 20, "qd 6.8.0")][2], res[(M, 20, "qd 6.4.0")][2]
        sk = scale(odv)
        for k in range(20):
            lg = lambda e: math.log2(max(abs(x) for x in e[k]) / sk[k]) if any(e[k]) else -math.inf
            say(f"   k {k:>2}  log2 s_k {math.log2(sk[k]) - S:7.1f}  6.8.0 {lg(en):7.1f}  6.4.0 {lg(eo):7.1f}  (u s_k is 2^-212)")
        if M == 48:
            l0 = lambda e: math.log2(max(abs(x) for x in e[0]) / max(sk[0], sk[1])) if any(e[0]) else -math.inf
            say(f"   k  0 on the scale s_1 (log2 {math.log2(max(sk[0], sk[1])) - S:.1f}): 6.8.0 {l0(en):.1f}  6.4.0 {l0(eo):.1f}")
    say()
    say("   the truth itself: the octo-double jets of the two builds (6.4.0 and 6.8.0 route the same products differently), M 32")
    for n in (8, 20):
        w, _ = verdict(diff(exact(new[f"od_32_{n}"]), exact(old[f"od_32_{n}"])), exact(new[f"od_32_{n}"]))
        say(f"   nout {n}: max |od 6.8.0 - od 6.4.0| / s_k = {w:.3e} = 2^{math.log2(w) if w else -math.inf:.1f} "
            f"(the qd bar is 2^-200, one qd u is 2^-212)")
    say()
    say("3. controls")
    for (M, n) in sorted(od):
        k0 = M == 48
        c1 = not res[(M, n, "dd 6.8.0")][1] and not res[(M, n, "dd 6.4.0")][1]
        z = diff(exact(new[f"qd_{M}_{n}"]), exact(new[f"qd_{M}_{n}"]))
        c2 = all(x == 0 for r in z for x in r)
        say(f"   M {M} nout {n}: dd jets read BAD {c1}; qd against itself exactly 0 {c2}")
        bad |= not (c1 and c2)
        # planted: the octo jet cut to its first four parts is a qd jet with no arithmetic error beyond the cut; it must
        # read OK, and with one entry of order 1 moved by 2^-190 s_1 BAD, by 1 u OK (a build's own jet is not the base: 6.4.0's is BAD)
        odv = exact(od[(M, n)])
        s = scale(odv)
        cut = diff(exact(od[(M, n)][:, :4, :]), odv)
        w0, ok0 = verdict(cut, odv, k0=k0)
        say(f"   M {M} nout {n}: the octo jet cut to four parts: worst {w0 / U:.4g} u, {'OK' if ok0 else 'BAD'} (must be OK)")
        bad |= not ok0
        for kk in ((1, 0) if k0 else (0, 1)):
            i = max(range(len(odv[kk])), key=lambda j: abs(odv[kk][j]))
            sc = max(s[kk], s[1]) if (kk == 0 and k0) else s[kk]
            for name, sh, want in (("2^-190", 190, False), ("2^-212 (1 u)", 212, True)):
                plant = [list(r) for r in cut]
                plant[kk][i] += sc >> sh
                w, ok = verdict(plant, odv, k0=k0)
                say(f"   M {M} nout {n}: that with entry (order {kk}, {i}) moved by {name} of its order's scale: worst {w / U:.4g} u, "
                    f"{'OK' if ok else 'BAD'} (must be {'OK' if want else 'BAD'})")
                bad |= ok != want
    say()
    say("CONTROL FAILED" if bad else "controls fire as planned")
    if any(a.startswith("--out=") for a in sys.argv[1:]):
        path = [a for a in sys.argv[1:] if a.startswith("--out=")][0][6:]
        open(path, "x").write("\n".join(lines) + "\n")
    return 1 if bad else 0


sys.exit(main())
