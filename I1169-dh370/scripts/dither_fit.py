"""Fit the one unknown (e1 for h1, e2 for h2: a double) of a segment's first step to the dithered points of a build, with
the step h = correctly rounded (fl(tol/e))^(1/k) (the new planner's powr), and test the old build's points against
glibc's pow(fl(tol/e), fl(1/k)) at the same e. mpmath at 60 digits is the oracle.
usage: dither_fit.py <new.json> <old.json>"""
import sys, json, math
import mpmath as mp
mp.mp.dps = 60
new = json.load(open(sys.argv[1])); old = json.load(open(sys.argv[2]))
kt = new["kt"]
fh = float.fromhex
tols = [fh(r[0]) for r in new["rows"]]; x0 = fh(new["rows"][0][1])
Pn = [fh(r[2]) for r in new["rows"]]; Po = [fh(r[2]) for r in old["rows"]]
assert [r[0] for r in new["rows"]] == [r[0] for r in old["rows"]]
def cr_root(x, k):
    return float(mp.root(mp.mpf(x), k))
def pt_new(e, t, k):
    return x0 + cr_root(t / e, k)
def pt_old(e, t, k):
    return x0 + math.pow(t / e, 1.0 / k)
for k in (kt - 1, kt):
    h0 = Pn[0] - x0
    e0 = tols[0] / h0 ** k
    # the point rounds h to a few ulps, so the window is about +-k * ulp(x0 + h) / h
    w = 4 * k * math.ulp(Pn[0]) / h0
    lo, hi = e0 * (1 - w), e0 * (1 + w)
    cands = []
    e = lo
    while e < hi:
        cands.append(e); e = math.nextafter(e, math.inf)
    keep = cands
    used = 0
    for j in range(len(tols)):
        keep = [e for e in keep if pt_new(e, tols[j], k) == Pn[j]]
        used = j + 1
        if len(keep) <= 1: break
    print(f"k {k}: window +-{w:.1e}, {len(cands)} doubles; after {used} dithers {len(keep)} consistent with the new build's points")
    if not keep: continue
    full = [e for e in keep if all(pt_new(e, t, k) == p for t, p in zip(tols, Pn))]
    print(f"   all {len(tols)} new points: {len(full)} candidates")
    for e in full[:3]:
        okold = sum(pt_old(e, t, k) == p for t, p in zip(tols, Po))
        print(f"   e = {e!r}: glibc pow reproduces {okold} of {len(tols)} old points")
        # the first point, which is the moved one
        t = tols[0]; x = t / e
        r = mp.root(mp.mpf(x), k)
        hn = cr_root(x, k); ho = math.pow(x, 1.0 / k)
        u = math.ulp(ho)
        print(f"   tol {t!r}: x = tol/e = {x!r}")
        print(f"     exact x^(1/{k}) = {mp.nstr(r, 40)}")
        print(f"     powr rounded    = {hn!r}  ({mp.nstr((mp.mpf(hn) - r) / u, 4)} ulps from exact)")
        print(f"     libm pow(x,1/k) = {ho!r}  ({mp.nstr((mp.mpf(ho) - r) / u, 4)} ulps from exact)")
        print(f"     points: x0 + h_new = {x0 + hn!r} (new build {Pn[0]!r}); x0 + h_old = {x0 + ho!r} (old build {Po[0]!r})")
        # how many of the dithers does libm's pow miss the correctly rounded root, and by how much
        ds = []
        for t in tols:
            x = t / e; r = mp.root(mp.mpf(x), k); ho = math.pow(x, 1.0 / k)
            ds.append(float((mp.mpf(ho) - r) / math.ulp(ho)))
        nbad = sum(1 for d in ds if abs(d) > 0.5)
        print(f"   over the {len(tols)} dithers: libm pow is more than 0.5 ulp from the exact root in {nbad}, worst {max(map(abs, ds)):.2f} ulps")
