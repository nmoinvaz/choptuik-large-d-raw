"""#1129: band 1's term profile. For a series REF.npz (D, a, M, K), W* = sum_(j <= J) b_j t^j / ((1 + a)^N 2^Pfix)
with J = K - N; prints max over fields and nodes of |b_j| t^j against max|W*_f(t)|, per field, at t = t_0, t_J/2, t_J
for j = 0, 25, 50, ..., J, and the decay of the last 100 terms per order. Exact integer data; log10 only.
    band1_prof.py REF.npz [--json=OUT] [--mutate=drop]
--mutate=drop zeroes the band's top 10 orders (orders > N + J - 10) before the split: the last terms then come from the
shorter column, and the reported last term at t_J must move by a finite amount of more than 1 decade (exit 0 iff so)."""
import json
import math
import sys
from fractions import Fraction

import numpy as np
from flint import fmpz_poly, fmpq, arb, ctx

sys.path.insert(0, ".")
from band1_family import FIELDS, OUTF, lg_int, fix_all, pfix_for, split  # noqa: E402

L10_2 = math.log10(2)


def opt(name, default=None):
    v = [x.split("=", 1)[1] for x in sys.argv if x.startswith("--" + name + "=")]
    return v[0] if v else default


def lgq(q):
    """log10 |q| for a Fraction q != 0"""
    return lg_int(abs(q.numerator)) - lg_int(q.denominator) if q else -math.inf


def profile(path, mut):
    r = np.load(path)
    D, a = float(r["D"]), int(float(r["a"]))
    N = int(round((D - 2) / 2))
    K = min(int(r["K"]), r["U"].shape[0] - 1)
    J, M = K - N, r["U"].shape[1]
    Y = {f: r[f] for f in FIELDS}
    rows = list(range(N, N + J + 1))
    Pf = pfix_for(Y, rows, int(r["dps"]))
    Yr = fix_all(Y, rows, Pf)
    if mut == "drop":
        for f in Yr:
            for m in range(J - 9, J + 1):
                Yr[f][m] = [0] * M
    B, _ = split({f: {N + i: Yr[f][i] for i in range(J + 1)} for f in OUTF}, N, J)
    tJ = Fraction(1, 2 + a)
    pts = {"t0": tJ / 20, "half": tJ / 2, "tJ": tJ}
    ctx.prec = 4 * Pf + 64
    out = {"path": path, "D": D, "N": N, "a": a, "J": J, "M": M, "pts": {}}
    for name, t in pts.items():
        tq = fmpq(t.numerator, t.denominator)
        lW = {f: max(float(arb(fmpz_poly(B[f][i][: J + 1])(tq)).abs_upper().log() / math.log(10))
                     for i in range(M)) for f in OUTF}
        lt = math.log10(t.numerator) - math.log10(t.denominator)
        term = [max(max((lg_int(abs(B[f][i][j])) if B[f][i][j] else -math.inf) for i in range(M)) + j * lt - lW[f]
                    for f in OUTF) for j in range(J + 1)]
        tail = (term[J] - term[J - 100]) / 100 if J >= 100 else None
        out["pts"][name] = {"lW": lW, "term": term, "last": term[J], "max": max(term), "argmax": term.index(max(term)),
                            "decay_last100": tail}
        print(f"{path}: D {D:g}, N {N}, J {J}, at t = {float(t / tJ):.2f} t_J: |b_j t^j| / max|W*| (log10, worst "
              f"field) " + ", ".join(f"j {j} {term[j]:.1f}" for j in range(0, J + 1, 50))
              + f", j {J} {term[J]:.1f}; largest {max(term):.1f} at j {term.index(max(term))}; last 100 orders "
              + (f"{tail:+.3f} decades per order" if tail is not None else "n/a"), flush=True)
    return out


def main():
    mut = opt("mutate", "")
    o = profile(sys.argv[1], mut)
    if opt("json"):
        json.dump(o, open(opt("json"), "w"), indent=1)
    if mut == "drop":
        c = profile(sys.argv[1], "")
        mv = abs(o["pts"]["tJ"]["last"] - c["pts"]["tJ"]["last"])
        ok = math.isfinite(mv) and mv > 1
        print(f"control --mutate=drop: last term at t_J moved {mv:.1f} decades: {'fired' if ok else 'DID NOT FIRE'}")
        return 0 if ok else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
