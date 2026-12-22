"""kf19_cause.py: where the rereads' misses against forecast_kf19.md come from. Polynomial interpolation in 1/(D - 2), limit 2 imposed, as in the forecast."""
import csv, itertools, mpmath as mp
mp.mp.dps = 90
R = {int(r["D"]): mp.mpf(r["lam"]) for r in csv.DictReader(open("hp/data/gamma_form_s.csv"))}
NEW = {3214: "2.00094078420729836824298633398", 4628: "2.00065392228046650830409103293", 8000: "2.00037861485805431419505723785", 10000: "2.00030296245270100073840759881"}
NEW = {D: mp.mpf(v) for D, v in NEW.items()}
X = lambda D: 1 / mp.mpf(D - 2)
old = {D: l for D, l in R.items() if D not in NEW}
f = lambda v: mp.nstr(v, 3)
def pred(P, D):
    P = dict(P); P.pop(D, None); xs = {d: X(d) for d in P}; xs[0] = mp.mpf(0); ys = dict(P); ys[0] = mp.mpf(2); x = X(D); W = {}
    for i in xs:
        w = mp.mpf(1)
        for j in xs:
            if j != i: w *= (x - xs[j]) / (xs[i] - xs[j])
        W[i] = w
    return sum(W[i] * ys[i] for i in xs), W
print("last digit of a stored reading:", {D: f(mp.mpf(10) ** -29) for D in (4000,)}, "old readings", len(old))
print("D      reading - (15 old)   reading - (15 old + 3214)   weight of 3214's error   sum of |weights| of the old 15")
for D in (3214, 4628, 8000, 10000):
    a, Wa = pred(old, D)
    b, Wb = pred({**old, 3214: NEW[3214]}, D) if D != 3214 else (None, None)
    print(f"{D:6d}   {f(NEW[D] - a):>10s}   {f(NEW[D] - b) if b else '-':>10s}   {f(Wb[3214]) if b else '-':>10s}   {f(sum(abs(w) for d, w in Wa.items() if d))}")
print("\n3214 predicted from the old 15 plus other rereads; e = reading minus prediction, and what that e does at 8000 and 10000 through the weights")
W8, W10, W4 = (pred({**old, 3214: NEW[3214]}, D)[1][3214] for D in (8000, 10000, 4628))
for k in range(1, 4):
    for c in itertools.combinations((4628, 8000, 10000), k):
        p, W = pred({**old, **{d: NEW[d] for d in c}}, 3214); e = NEW[3214] - p
        print("  +", c, "e =", f(e), " sum|w|", f(sum(abs(w) for d, w in W.items() if d)), " -> 4628:", f(-W4 * e), " 8000:", f(-W8 * e), " 10000:", f(-W10 * e))
print("\nleave one out, all 19 with the rereads: reading minus prediction, |w|-sum")
al = {**old, **NEW}
for D in sorted(al):
    p, W = pred(al, D); print(f"  {D:6d} {f(al[D] - p):>10s}  {f(sum(abs(w) for d, w in W.items() if d))}")
print("\npredictions for the two runs left: 15 old + 4628, 8000, 10000 (no 3214); the propagated error for 1e-26 per reading, independent; the same with 3214")
for D in (20000, 32000):
    p, W = pred({**old, **{d: NEW[d] for d in (4628, 8000, 10000)}}, D); s = mp.sqrt(sum(w * w for d, w in W.items() if d)) * mp.mpf("1e-26")
    q, Wq = pred(al, D); sq = mp.sqrt(sum(w * w for d, w in Wq.items() if d)) * mp.mpf("1e-26")
    c2, _ = pred({**old, 3214: NEW[3214]}, D); c1, W1 = pred(old, D)
    print(D, mp.nstr(p, 31), "+-", f(s), "| with 3214", mp.nstr(q, 31), "+-", f(sq), "| registered centre minus this:", f(c2 - p), "| 15 old minus this:", f(c1 - p))
