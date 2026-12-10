"""#1153 H3 desk test: per D, the tilted chart's margin (min(c-x), and min(c-x+omega x_theta)) with theta index, the seed's largest
centre residual with theta index, the seed pivot and the a-tail; power fit of residual/tail against 1/margin; the peak of each saved
weak direction's centre data. Usage: h3_margin.py   (from I1153-macm3/m384b; reads the stored seed outputs, runs no solve)"""
import json, sys
import numpy as np

M = 384
SRC = {3.028: ("lift3028/S3seed_D3.0280_M384", "lift3028/S3seed_D3.0280_M384_F.npz"),
       3.024: ("seedjumps/sj_D3.0240_M384", "seedjumps/sj_D3.0240_M384_F.npz"),
       3.022: ("seedjumps/sj_D3.0220_M384", "seedjumps/sj_D3.0220_M384_F.npz"),
       3.020: ("diag3020/diag384w16_D3.0200_M384", "diag3020/diag384w16_D3.0200_M384_F.npz"),
       3.019: ("seedjumps/sj_D3.0190_M384", "seedjumps/sj_D3.0190_M384_F.npz"),
       3.018: ("diag3018/diag384w4_D3.0180_M384", "diag3018/diag384w4_D3.0180_M384_F.npz"),
       3.017: ("seedjumps/sj_D3.0170_M384", "seedjumps/sj_D3.0170_M384_F.npz"),
       3.016: ("diag3016/diag384w4_D3.0160_M384", "diag3016/diag384w4_D3.0160_M384_F.npz"),
       3.0155: ("seedjumps/sj_D3.0155_M384", "seedjumps/sj_D3.0155_M384_F.npz")}
FIELDS = "pmac"


def peak(F):
    """centre block (first 4M entries, fields p m a c): the field and theta index of its largest |F|, every field's index"""
    blk = np.asarray(F[:4 * M]).reshape(4, M)
    idx = [int(np.abs(f).argmax()) for f in blk]
    mx = [float(np.abs(f).max()) for f in blk]
    f = int(np.argmax(mx))
    return FIELDS[f], idx[f], mx[f], idx


# planted control: a known peak at idx 37 is found; the same finder fails to report 12 for it
rng = np.random.default_rng(1)
Fp = np.zeros(4 * M + 5); Fp[2 * M + 37] = 1.0; Fp[:4 * M] += 1e-3 * rng.standard_normal(4 * M)
assert peak(Fp)[:2] == ("a", 37), peak(Fp)
assert peak(Fp)[1] != 12
print("planted control: peak at idx 37 found, and 12 is not reported")

tails = {}
for l in open("desk/tail_vs_jump.out").read().splitlines()[1:10]:
    c = [x.strip() for x in l.split("|")]
    tails[float(c[0])] = float(c[4])

rows = []
bad = False
for D, (js, fz) in SRC.items():
    j = json.load(open(js + ".json"))
    z = np.load(fz); F = z["Fh"] + z["Fl"]
    fld, ix, mx, allix = peak(F)
    b0 = j["blocks"][0]
    ok = (abs(mx - b0["max"]) <= 1e-12 * max(mx, 1e-300) and allix == b0["theta_index"])
    if not ok:
        bad = True
        print(f"CONTROL FIRED at {D}: F.npz peak {allix} {mx:.4e} vs JSON {b0['theta_index']} {b0['max']:.4e}")
    rows.append(dict(D=D, gap=j["gap_min"], gi=j["gap_theta_index"], mg=j["margin_min"], mi=j["margin_theta_index"], fld=fld, pk=ix,
                     res=mx, allix=allix, piv=j["pivots"][0], tail=tails[D], seg=j["valley_segment"], M=j["M"]))
assert all(r["M"] == M for r in rows)
print("control 1 (peak recomputed from F.npz equals the JSON's):", "FAILED" if bad else "holds at all nine D")

print("\nD | min(c-x) | idx | margin(chart) | idx | seed centre residual | field @ idx (p m a c idx) | pivot | a tail | res/tail | dist(peak, c-x idx) | dist(peak, margin idx)")
for r in rows:
    print(f"{r['D']} | {r['gap']:.3e} | {r['gi']} | {r['mg']:.3e} | {r['mi']} | {r['res']:.3e} | {r['fld']} @ {r['pk']} ({' '.join(map(str, r['allix']))}) | "
          f"{r['piv']:.2e} | {r['tail']:.3e} | {r['res'] / r['tail']:.3e} | {abs(r['pk'] - r['gi'])} | {abs(r['pk'] - r['mi'])}")

lo = [r for r in rows if r["D"] <= 3.018]
for name, key in (("min(c-x)", "gap"), ("margin", "mg")):
    n = sum(abs(r["pk"] - r["gi" if key == "gap" else "mi"]) > 3 for r in lo)
    sh = abs(rows[0][key]) / abs(rows[-1][key])
    print(f"\n[{name}] rule 1: peak more than 3 indices away at {n} of {len(lo)} D (3.018..3.0155; reject if >= 2): {'REJECT' if n >= 2 else 'support'}")
    print(f"[{name}] rule 2: |margin| 3.028 / 3.0155 = {sh:.3g} (reject if < 10): {'REJECT' if sh < 10 else 'support'}")
    fit = [r for r in rows if r["D"] <= 3.020]
    x = np.log(1 / np.abs([r[key] for r in fit])); y = np.log([r["res"] / r["tail"] for r in fit])
    A = np.vstack([x, np.ones_like(x)]).T
    (p, c), res, *_ = np.linalg.lstsq(A, y, rcond=None)
    s = np.sqrt(((y - A @ [p, c]) ** 2).sum() / (len(x) - 2) / ((x - x.mean()) ** 2).sum())
    loo = []
    for i in range(len(x)):
        m = np.arange(len(x)) != i
        loo.append(np.linalg.lstsq(A[m], y[m], rcond=None)[0][0])
    print(f"[{name}] fit on D <= 3.020 (6 points): log(res/tail) = p log(1/|margin|) + c: p = {p:.1f} +- {s:.1f} (least-squares standard error), "
          f"leave-one-out range {min(loo):.1f}..{max(loo):.1f}; 1/|margin| spans a factor {np.exp(x.max() - x.min()):.2f}, res/tail a factor {np.exp(y.max() - y.min()):.3g}")

print("\nweak directions (centre data p1 = x[0:M], c0 = x[M:2M]): theta index of the largest |value| and the next two")
for tag, f in (("3.018", "diag3018/diag384w4_D3.0180_M384_weak.npz"), ("3.016", "diag3016/diag384w4_D3.0160_M384_weak.npz")):
    w = np.load(f); S, X = w["sigma"], w["X"]
    for jx in range(len(S)):
        out = []
        for nm, lo_ in (("p1", 0), ("c0", M)):
            v = np.abs(X[lo_:lo_ + M, jx]); o = np.argsort(-v)[:3]
            out.append(f"{nm} idx {','.join(map(str, o))} ({v[o[0]] / np.linalg.norm(X[:2 * M, jx]):.2f} of centre norm)")
        print(f"{tag} dir {jx} sigma {S[jx]:.2e}: " + "; ".join(out))
sys.exit(1 if bad else 0)
