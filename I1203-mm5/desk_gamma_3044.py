#!/usr/bin/env python3
"""#1203 step 1 (desk): which gamma(3.044375) fits the gamma(D) curve, 0.19452 (#1072, unmatched determinant) or 0.15793
(#1078, matched determinant)?

    python3 -I desk_gamma_3044.py [--mutate=swap | --mutate=planted]

Reads nothing but the numbers below, each with its source. No solver is run: this is a plausibility reading of
the curve and gives no pass rule for the root itself. The roots' own evidence is in README.md (the matched determinant's
checks at D 3.15, the planted root, the four-rate test).

The recipe: x = ln(D - 3), y = ln gamma; a quadratic in x through the three given points, evaluated at the target.
Its extrapolation error scale is measured by predicting known points the same way (the leave-out rows).
--mutate=swap  runs the pass line on the unmatched value: it must fail.
--mutate=planted  replaces the data by ln gamma = ln 0.5 + 0.3 x + 0.02 x^2 (x = ln(D - 3)): the recipe, a quadratic in x, must
                  return it to 1e-12 in y, a wrong value 20% high must fail the pass line, and the true one must pass."""
import math
import sys

# D, gamma, source. gamma(3.5) the uniform M 128 root (hp/data/lowD_gamma_i628.jsonl); gamma(3.15) the mapped M' 128 root
# (raw I1072-dh370/gamma_D3.15.jsonl, L 0.7); gamma(3.1) Ecker et al.'s 512-mode value (raw I1073-rpi5/report1073.txt line 11).
PTS = {
    4.0: (0.37396071598076647, "hp/data/lowD_gamma.jsonl M 80"),
    3.7: (0.34865018963297023, "hp/data/lowD_gamma.jsonl M 80"),
    3.6: (0.3368409842110796, "hp/data/lowD_gamma_local_B3.60.jsonl M 96"),
    3.5: (0.3223855827556097, "hp/data/lowD_gamma_i628.jsonl M 128"),
    3.15: (0.22738715046178662, "raw I1072-dh370/gamma_D3.15.jsonl mapped M' 128 L 0.7"),
    3.1: (0.200572328, "Ecker et al. 512 modes, raw I1073-rpi5/report1073.txt"),
}
D0 = 3.044375
MATCHED = (0.1579347401232502, "hp/data/gamma_tau_lowD.csv M' 160 (matched root, #1078)")
UNMATCHED = (0.19452215190758035, "raw I1072-dh370/gamma_D3.0444.jsonl M' 128 (unmatched, #1072)")
mut = [a for a in sys.argv[1:] if a.startswith("--mutate=")]
mut = mut[0][9:] if mut else None


def X(D):
    return math.log(D - 3)


def fit(ds, pts):
    # exact quadratic through three points (Lagrange form) in x, on y = ln gamma
    xs = [X(d) for d in ds]
    ys = [math.log(pts[d][0]) for d in ds]

    def f(D):
        x = X(D)
        t = 0.0
        for i in range(3):
            li = 1.0
            for j in range(3):
                if j != i:
                    li *= (x - xs[j]) / (xs[i] - xs[j])
            t += li * ys[i]
        return math.exp(t)
    return f


def expo(a, ga, b, gb):
    return math.log(ga / gb) / math.log((a - 3) / (b - 3))


pts = dict(PTS)
if mut == "planted":
    def truth(d):
        return 0.5 * math.exp(0.3 * X(d) + 0.02 * X(d) ** 2)
    pts = {d: (truth(d), "planted") for d in PTS}
    MATCHED = (truth(D0), "planted truth")
    UNMATCHED = (MATCHED[0] * 1.2, "planted wrong value")

print("local exponent p = d ln gamma / d ln(D - 3) between consecutive points")
print("| from D | to D | p |\n|---|---|---|")
ds = sorted(pts, reverse=True)
for a, b in zip(ds, ds[1:]):
    print(f"| {a} | {b} | {expo(a, pts[a][0], b, pts[b][0]):.4f} |")
low = ds[-1]
for name, (g, src) in (("matched", MATCHED), ("unmatched", UNMATCHED)):
    print(f"| {low} | {D0} ({name}) | {expo(low, pts[low][0], D0, g):.4f} |")

# extrapolation error scale: predict each known point from the three nearest points above it (or, for the lowest, the
# three nearest above)
print("\nthe recipe predicting a known point from the three nearest points above it")
print("| target D | from D | predicted | actual | ln(pred/actual) |\n|---|---|---|---|---|")
errs = []
for i, t in enumerate(ds):
    above = [d for d in ds if d > t][-3:]
    if len(above) == 3 and t < 3.6:
        p = fit(above, pts)(t)
        e = math.log(p / pts[t][0])
        errs.append(abs(e))
        print(f"| {t} | {above} | {p:.6f} | {pts[t][0]:.6f} | {e:+.4f} |")
scale = max(errs)
tri = ds[-3:]
pred = fit(tri, pts)(D0)
print(f"\nprediction at D {D0} from D {tri}: gamma {pred:.6f}")
ok = {}
for name, (g, src) in (("matched", MATCHED), ("unmatched", UNMATCHED)):
    e = math.log(g / pred)
    ok[name] = abs(e) <= 3 * scale
    print(f"  {name:9s} {g:.6f} ({src}): ln(value/prediction) {e:+.4f} = {abs(e) / scale:.1f} x the largest leave-out error {scale:.4f}")
# the repo's published two-digit value at D 3.05 (hp/data/published_lowD_limits.json, Ecker et al.'s text, not data)
PUB = (3.05, 0.16, 0.005)
for name, (g, src) in (("matched", MATCHED), ("unmatched", UNMATCHED)):
    q = expo(low, pts[low][0], D0, g)
    g305 = g * ((PUB[0] - 3) / (D0 - 3)) ** q
    print(f"  {name:9s} carried to D {PUB[0]} with its own exponent {q:.4f}: {g305:.4f}; published {PUB[1]} (two digits, half-unit {PUB[2]}): "
          f"{'inside' if abs(g305 - PUB[1]) <= PUB[2] else 'outside'} by {abs(g305 - PUB[1]) / PUB[2]:.1f} half-units")
print("pass line: |ln(value/prediction)| <= 3 x the largest leave-out error (information, not a proof)")
cand = UNMATCHED if mut == "swap" else MATCHED
res = abs(math.log(cand[0] / pred)) <= 3 * scale
print(f"candidate {'unmatched (control)' if mut == 'swap' else 'matched'}: {'PASS' if res else 'FAIL'}")
if mut == "planted":
    assert abs(math.log(pred / MATCHED[0])) < 1e-12, "recipe is not exact on its own family"
    assert not ok["unmatched"], "planted wrong value (+20%) not rejected"
    assert ok["matched"], "planted truth rejected"
    print("planted: recipe exact to 1e-12, the true value passes, the +20% wrong value fails")
sys.exit(0 if res else 1)
