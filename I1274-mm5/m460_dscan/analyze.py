# m460: read-only analysis of the stored residual vectors (no kernel): reproducibility at equal D, block maxima of d6,
# one entry's F over k. usage: analyze.py [vecdir]
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dscan
V = sys.argv[1] if len(sys.argv) > 1 else dscan.HOME + "/Source/i1274-scratch/m460_vectors"
L = lambda n: (lambda z: z["fh"] + z["fl"])(np.load(f"{V}/{n}.npz"))
LL = lambda n: np.load(f"{V}/{n}.npz")
print("same D evaluated twice (d_p2 vs e_p1, d_m2 vs e_m1): D equal:", dscan.dvalue("d", 2) == dscan.dvalue("e", 1), dscan.dvalue("d", -2) == dscan.dvalue("e", -1))
for x, y in (("d_p2", "e_p1"), ("d_m2", "e_m1")):
    a, b = LL(x), LL(y)
    same = np.array_equal(a["fh"], b["fh"]) and np.array_equal(a["fl"], b["fl"])
    print(f"  {x} vs {y}: bit-identical {same}; max |diff| {np.abs((a['fh'] + a['fl']) - (b['fh'] + b['fl'])).max():.3e}")
for s in ("d", "e"):
    d = np.load(f"{dscan.HERE}/d6_{s}.npz")["d6"]
    print(f"series {s}: d6 entries above 1e-8: {int((np.abs(d) >= 1e-8).sum())}, above 1e-12: {int((np.abs(d) >= 1e-12).sum())}, above 1e-15: {int((np.abs(d) >= 1e-15).sum())} of {len(d)}")
    blk = {}
    for i in np.nonzero(np.abs(d) >= 1e-15)[0]:
        nm = dscan.label(int(i))[0]
        blk.setdefault(nm, []).append((abs(d[i]), dscan.label(int(i))[1]))
    for nm, v in sorted(blk.items(), key=lambda kv: -max(kv[1])[0]):
        idx = sorted(j for _, j in v)
        print(f"   {nm:6s} max {max(v)[0]:.3e} at idx {max(v)[1]:3d}; {len(v):4d} entries >= 1e-15 (idx {idx[0]}..{idx[-1]})")
for s in ("d", "e"):
    print(f"series {s}: F_k of n6.a 29 (k=-3..3) and of n5.a 29, linear part removed")
    for nm, off in (("n6.a", dscan.M * 2 + 4 * dscan.M * 6 + 2 * dscan.M + 29), ("n5.a", dscan.M * 2 + 4 * dscan.M * 5 + 2 * dscan.M + 29)):
        f = np.array([L(dscan.vname(s, k))[off] for k in dscan.KS])
        slope = (f[4] - f[2]) / 2
        print(f"   {nm}: F " + " ".join(f"{x:+.5e}" for x in f) + f" ; minus k*slope: " + " ".join(f"{x:+.2e}" for x in f - np.array(dscan.KS) * slope))
# post-hoc (not pre-registered): series a is finite at k=-3..+1, so a 4th difference of the five finite vectors exists at the
# walk's own step (3.05e-5 = 2^-15). A smooth F gives d4 ~ h^4 (tiny); also d6 at the largest-F entry of n6.a and the F scale per block.
print("post-hoc: series a (dD 2^-15, the walk's step), 4th difference d4 = F(-2)-4F(-1)+6F(0)-4F(1)+F(2) needs k=-2..2; k=+2 is NaN,")
print("  so use the one-sided 4th difference at k=-3..+1: F(-3)-4F(-2)+6F(-1)-4F(0)+F(1)")
fa = [L(f"a_{s}") for s in ("m3", "m2", "m1")] + [L("k0"), L("a_p1")]
d4 = fa[0] - 4 * fa[1] + 6 * fa[2] - 4 * fa[3] + fa[4]
print(f"  d4 max {np.abs(d4).max():.3e} at {dscan.label(int(np.abs(d4).argmax()))}; max |F| over the five {max(np.abs(f).max() for f in fa):.3e}")
for nm in ("n6.a", "n6.c", "n7.p", "n7.m"):
    sel = [i for i in range(len(d4)) if dscan.label(i)[0] == nm]
    print(f"  {nm}: d4 max {np.abs(d4[sel]).max():.3e}; F max over the five {max(np.abs(f[sel]).max() for f in fa):.3e}")
off6 = dscan.M * 2 + 4 * dscan.M * 6 + 2 * dscan.M
for idx in (29, 169):
    print(f"  n6.a {idx}: F(k=-3..+1) " + " ".join(f"{f[off6 + idx]:+.5e}" for f in fa) + f"  d4 {d4[off6 + idx]:+.3e}")
for s in ("d", "e"):
    dd = np.load(f"{dscan.HERE}/d6_{s}.npz")["d6"]
    print(f"series {s}: d6 at n6.a 169 {dd[off6 + 169]:+.3e}; at n6.a 29 {dd[off6 + 29]:+.3e}")
# post-hoc: per-entry d6(e)/d6(d) over n6.a entries with |d6| >= 1e-8 in both series, and sign agreement
dd_, de_ = (np.load(f"{dscan.HERE}/d6_{s}.npz")["d6"] for s in ("d", "e"))
sel = np.array([i for i in range(len(dd_)) if dscan.label(i)[0] == "n6.a" and abs(dd_[i]) >= 1e-8 and abs(de_[i]) >= 1e-8])
r = np.abs(de_[sel]) / np.abs(dd_[sel])
print(f"post-hoc: n6.a entries with |d6| >= 1e-8 in both series: {len(sel)}; ratio e/d median {np.median(r):.2f}, 10%..90% {np.percentile(r, 10):.2f}..{np.percentile(r, 90):.2f}; "
      f"same sign {int((np.sign(dd_[sel]) == np.sign(de_[sel])).sum())} of {len(sel)}")
hi = [i for i in sel if abs(dd_[i]) >= 1e-5]
print(f"  of those, |d6_d| >= 1e-5: {len(hi)}; harmonic idx range {min(dscan.label(int(i))[1] for i in hi)}..{max(dscan.label(int(i))[1] for i in hi)}" if hi else "  none >= 1e-5")
big = [i for i in sel if dscan.label(int(i))[1] >= 100]
rb = np.abs(de_[big]) / np.abs(dd_[big]) if big else np.array([])
print(f"  entries with harmonic idx >= 100: {len(big)}; ratio median {np.median(rb):.2f}; same sign {int((np.sign(dd_[big]) == np.sign(de_[big])).sum())}" if big else "  none with idx >= 100")
