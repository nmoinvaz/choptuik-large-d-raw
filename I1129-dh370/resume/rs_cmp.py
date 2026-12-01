"""#1129: compare a resumed series with a straight one (ser_clock.py output, OUT_<field>.npz).
    rs_cmp.py A B --planted=DIR [--bar=1e-150] [--expect=pass|fire|identical] [--k0=K0] [--json=OUT]
A is the straight run, B the stop-and-resume run, both to the same K. Prints the first order whose strings differ and,
when K > N = (D - 2)/2, band 1's split W*_f (band1_family.split, the same as band1_prof.py) at t_J = 1/(2 + a):
r = max over f in OUTF of max_theta |W*_f,B(t_J) - W*_f,A(t_J)| / max_theta |W*_f,A(t_J)|, in exact rationals.
When K <= N, r is the same ratio for the fields' order K instead. --expect=pass: exit 0 iff r <= bar; --expect=fire
(the control): exit 0 iff r > bar. --expect=identical: exit 0 iff every string is equal. --k0 (with pass): the
strings of orders 0..K0 must also be equal."""
import json
import math
import sys
from fractions import Fraction

import numpy as np
from flint import fmpz_poly, fmpq


def opt(name, default=None):
    v = [x.split("=", 1)[1] for x in sys.argv if x.startswith("--" + name + "=")]
    return v[0] if v else default


def load(prefix, fields):
    out, meta = {}, None
    for f in fields:
        z = np.load(f"{prefix}_{f}.npz")
        out[f] = z[f]
        m = {k: str(z[k]) for k in ("prec", "dps", "K", "a", "D")}
        assert meta is None or m == meta, (prefix, f, m, meta)
        meta = m
    return out, meta


def main():
    sys.path.insert(0, opt("planted"))
    from band1_family import FIELDS, OUTF, lg_int, fix_all, pfix_for, split
    pos = [x for x in sys.argv[1:] if not x.startswith("--")]
    A, ma = load(pos[0], FIELDS)
    B, mb = load(pos[1], FIELDS)
    assert ma == mb, (ma, mb)
    bar, expect = float(opt("bar", "1e-150")), opt("expect", "pass")
    D, a, K = float(ma["D"]), int(float(ma["a"])), int(ma["K"])
    N = int(round((D - 2) / 2))
    first = min((k for k in range(K + 1) if any((A[f][k] != B[f][k]).any() for f in FIELDS)), default=None)
    print(f"{pos[0]} vs {pos[1]}: D {D:g}, a {a}, K {K}, N {N}; first order whose strings differ: {first}", flush=True)
    if expect == "identical":
        print(f"identical strings, orders 0..{K}: {'PASS' if first is None else 'FAIL'}", flush=True)
        return 0 if first is None else 1
    k0 = int(opt("k0", "-1"))
    head = first is None or first > k0
    if k0 >= 0:
        print(f"strings of orders 0..{k0} equal: {'yes' if head else 'NO'}", flush=True)

    def lgq(q):
        return lg_int(abs(q.numerator)) - lg_int(q.denominator) if q else -math.inf

    if K > N:
        J = K - N
        rows = list(range(N, N + J + 1))
        Pf = pfix_for(A, rows, int(ma["dps"]))
        tq = fmpq(1, 2 + a)
        lr = {}
        FA, FB = fix_all(A, rows, Pf), fix_all(B, rows, Pf)
        BA, _ = split({f: {N + i: r for i, r in enumerate(FA[f])} for f in OUTF}, N, J)
        BB, _ = split({f: {N + i: r for i, r in enumerate(FB[f])} for f in OUTF}, N, J)
        for f in OUTF:
            wa = [fmpz_poly(BA[f][i][: J + 1])(tq) for i in range(len(BA[f]))]
            wb = [fmpz_poly(BB[f][i][: J + 1])(tq) for i in range(len(BB[f]))]
            den = max(lgq(Fraction(int(w.p), int(w.q))) for w in wa)
            num = max(lgq(Fraction(int((y - x).p), int((y - x).q))) for x, y in zip(wa, wb))
            lr[f] = num - den
        what = f"W* at t_J (J {J})"
    else:
        import mpmath as mp
        mp.mp.dps = int(ma["dps"]) + 20
        lr = {}
        for f in FIELDS:
            ya = [mp.mpf(str(s)) for s in A[f][K]]
            yb = [mp.mpf(str(s)) for s in B[f][K]]
            den = max(abs(x) for x in ya)
            num = max(abs(x - y) for x, y in zip(ya, yb))
            lr[f] = float(mp.log10(num / den)) if num else -math.inf
        what = f"fields at order K {K}"
    r = max(lr.values())
    ok = (r <= math.log10(bar) and head) if expect == "pass" else r > math.log10(bar)
    print(f"{what}: log10 r per field " + ", ".join(f"{f} {lr[f]:.1f}" for f in lr) + f"; largest 1e{r:.1f} against "
          f"the bar {bar:.0e} (expect {expect}): {'PASS' if ok else 'FAIL'}", flush=True)
    if opt("json"):
        json.dump({"A": pos[0], "B": pos[1], "K": K, "N": N, "first_differ": first, "what": what, "log10_r": lr,
                   "largest": r, "bar": bar, "expect": expect, "ok": ok}, open(opt("json"), "w"), indent=1)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
