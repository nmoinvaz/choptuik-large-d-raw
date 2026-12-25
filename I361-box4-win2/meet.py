"""meet.py [--mutate=shift]: do the enclosures of Delta of the second program (nk_box_second.py, proof/A_all_box_second.md sections 14 and 15) and of range 4
(data/nk_box4.json) meet at every D that both cover?

Delta = 2 pi / omega is monotone, so they meet at e = 1/(D - 2) exactly when |omega_2(e) - omega_4(e)| <= r_min + r. omega_2 is the power polynomial of one of the
second program's intervals, omega_4 the Chebyshev polynomial of range 4. Both are put in one variable u on the shared part of an interval, in exact rationals, and
the sum of the moduli of the difference's coefficients bounds it for every u in [-1, 1], so for every D there. The second program's records are read from the raw
clone with git show, its centers with its own loader. Exit 1 if a bound is above r_min + r or the intervals leave a gap. --mutate=shift moves omega_4 by 1e-11,
more than both radii, and must exit 1."""
import json
import os
import subprocess
import sys
from fractions import Fraction

OUT = os.path.dirname(os.path.abspath(__file__)).replace(os.sep, "/")
RAW = "D:/choptuik-raw-361box4"
sys.path.insert(0, f"{OUT}/second/code")
sys.dont_write_bytecode = True
import nk_box_second as nk  # noqa: E402
from flint import arb, ctx, fmpq  # noqa: E402

ctx.prec = 200
LOW, LOW2 = "I361-box-lower-macm3", "I361-box-lower2-macm3"
PARTS = [(LOW, "centre_r2b", "box_r2b", 17), (LOW, "centre_r3b", "box_r3b", 4), (LOW2, "centre_r3", "box_r4", 16), (LOW2, "centre_r4", "box_r5", 2), (LOW2, "centre_r5", "box_r6", 5)]


def fetch(path):
    local = f"{OUT}/second/{path}"
    if not os.path.exists(local):
        got = subprocess.run(["git", "-C", RAW, "show", f"HEAD:{path}"], capture_output=True)
        if got.returncode: return None
        os.makedirs(os.path.dirname(local), exist_ok=True)
        with open(local, "wb") as f: f.write(got.stdout)
    return local


mine = json.load(open(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "D:/choptuik-361box4/solver/inner_conv/data/nk_box4.json"))
A, B = map(Fraction, mine["box"])
w4, r4 = [Fraction(v) for v in mine["w"]], Fraction(mine["radius"])
if "--mutate=shift" in sys.argv: w4[0] += Fraction(1, 10 ** 11)


def times_linear(p, a, b):
    """p(u) (a + b u) as coefficients"""
    q = [Fraction(0)] * (len(p) + 1)
    for k, v in enumerate(p):
        q[k] += a * v; q[k + 1] += b * v
    return q


def total(p, q):
    n = max(len(p), len(q))
    return [(p[k] if k < len(p) else 0) + (q[k] if k < len(q) else 0) for k in range(n)]


def chebyshev(w, a, b):
    """sum w_m T_m(a + b u) in powers of u"""
    T0, T1 = [Fraction(1)], [a, b]
    out = total([w[0]], [w[1] * v for v in T1])
    for v in w[2:]:
        T0, T1 = T1, total([2 * x for x in times_linear(T1, a, b)], [-x for x in T0])
        out = total(out, [v * x for x in T1])
    return out


def power(w, a, b):
    """sum w_k (a + b u)^k in powers of u"""
    out = [Fraction(0)]
    for v in reversed(w):
        out = total(times_linear(out, a, b), [v])
    return out


def delta(omega, radius):
    return 2 * arb.pi() / (arb(fmpq(omega.numerator, omega.denominator)) + arb(0, float(radius)))


rows = []
for folder, centre, box, cut in PARTS:
    cen, h = nk.load_centre(fetch(f"{folder}/{centre}.json.gz"))
    for k in range(cut):
        path = fetch(f"{folder}/{box}/interval_{k}_of_{cut}.json")
        if path is None: continue
        rec = json.load(open(path))
        a, b = Fraction(rec["a"]), Fraction(rec["b"])
        assert rec["closes"] and rec["mutate"] is None and rec["centre_sha256"] == h, f"{box} {k} is not certified here"
        lo, hi = max(a, A), min(b, B)
        if lo > hi: continue
        rows.append((lo, hi, a, b, nk.shift_to(cen, a, b, nk.KDEG)["w"], Fraction(str(rec["rmin"])), f"{box} {k}/{cut}"))
rows.sort()
assert rows, "no interval is shared"
gap = rows[0][0] != A
for p, q in zip(rows, rows[1:]): gap = gap or q[0] > p[1]
top = max(r[1] for r in rows)
bad = 0
worst = (0.0, "")
print(f"shared: e from {A} to {top}, D from {float(2 + 1 / top):.4f} to {float(2 + 1 / A):.4f}; r = {float(r4):.3e}")
for lo, hi, a, b, w2, r2, name in rows:
    c, d = (lo + hi) / 2, (hi - lo) / 2
    p4 = chebyshev(w4, (2 * c - A - B) / (B - A), 2 * d / (B - A))
    p2 = power([Fraction(int(v), 2 ** nk.S) for v in w2], (2 * c - a - b) / (b - a), 2 * d / (b - a))
    bound = sum(abs(v) for v in total(p4, [-v for v in p2]))
    ok = bound <= r2 + r4
    bad += not ok
    worst = max(worst, (float(bound / (r2 + r4)), name))
    mid = (lo + hi) / 2
    o4 = sum(v * x for v, x in zip(chebyshev(w4, (2 * mid - A - B) / (B - A), Fraction(0)), [1] + [0] * 40))
    o2 = sum(v * x for v, x in zip(power([Fraction(int(v), 2 ** nk.S) for v in w2], (2 * mid - a - b) / (b - a), Fraction(0)), [1] + [0] * 40))
    print(f"{name:11s} D {float(2 + 1 / hi):8.3f} to {float(2 + 1 / lo):8.3f}: |omega_2 - omega_4| <= {float(bound):.2e}, r_min + r = {float(r2 + r4):.2e} "
          f"{'meet' if ok else 'DO NOT MEET'}; at D {float(2 + 1 / mid):8.3f} Delta {delta(o2, r2).str(15)} and {delta(o4, r4).str(15)}")
print(f"{len(rows)} shared parts of intervals, {bad} where the enclosures do not meet, {'A GAP' if gap else 'no gap'}; largest bound over r_min + r: {worst[0]:.2e} ({worst[1]})")
sys.exit(int(bool(bad) or gap))
