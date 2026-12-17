# m457: the noise vectors w of the h22 walk states and the perturbed copies of W66r, exact (Fractions); no solver run.
# usage: build_w.py <frontier/h22 dir> <out dir>
import numpy as np, glob, json, re, sys
from fractions import Fraction as Fr
H, OUT = sys.argv[1], sys.argv[2]
M, K = 320, 22
COEF = [-1, 6, -15, 20, -15, 6, -1]          # the sixth difference's binomials, centre +20
SCALE = Fr(20, 924)                            # minimum-variance estimate of the centre's own noise from d6


def path(w):
    if w in (65, 66): return glob.glob(f"{H}/W{w}_r5/nh*wr_D*_M320.npz")[0]
    c = [p for p in glob.glob(f"{H}/W{w}/nh*_M320.npz") if "ckpt" not in p and "wc_" not in p]
    assert len(c) == 1, (w, c)
    return c[0]


def load(w):
    z = np.load(path(w), allow_pickle=True)
    return z["zh"], z["zl"], z["meta"]


def exact(zh, zl): return [Fr(float(a)) + Fr(float(b)) for a, b in zip(zh, zl)]


def blocks():
    out = [("p1", 0, M), ("c0", M, M)]
    for i in range(K):
        for j, f in enumerate("pmac"): out.append((f"n{i}.{f}", 2 * M + 4 * M * i + j * M, M))
    out += [("m_h", 2 * M + 4 * M * K, M), ("a_h", 3 * M + 4 * M * K, M), ("Delta", 4 * M + 4 * M * K, 1)]
    return out


def wvec(ws):
    zs = [exact(*load(w)[:2]) for w in ws]
    return [SCALE * sum(c * z[i] for c, z in zip(COEF, zs)) for i in range(len(zs[0]))]


def norms(w, tag):
    f = np.array([float(x) for x in w])
    mx, l2 = np.abs(f).max(), np.sqrt((f * f).sum())
    per = {n: np.abs(f[o:o + L]).max() for n, o, L in blocks()}
    top = sorted(per.items(), key=lambda t: -t[1])[:6]
    print(f"{tag}: max {mx:.4e} at {max(per, key=per.get)}, 2-norm {l2:.4e}; largest blocks " + ", ".join(f"{n} {v:.2e}" for n, v in top))
    return mx, l2, f


def save(name, base_w, add, k, meta=None):
    bh, bl, m0 = load(base_w)
    meta = m0 if meta is None else meta
    z0 = exact(bh, bl)
    zn = [a + k * b for a, b in zip(z0, add)]
    hi = np.array([float(x) for x in zn]); lo = np.array([float(x - Fr(float(h))) for x, h in zip(zn, hi)])
    ap = np.array([float(x - y) for x, y in zip(zn, z0)])
    np.savez(f"{OUT}/{name}.npz", zh=hi, zl=lo, meta=meta)
    print(f"  {name}: applied perturbation max {np.abs(ap).max():.4e}, 2-norm {np.sqrt((ap * ap).sum()):.4e}")


late = [60, 61, 62, 63, 64, 65, 66]
early = [52, 53, 54, 55, 56, 57, 58]
wl = wvec(late); we = wvec(early)
mxl, l2l, fl = norms(wl, "w_late (W60..W66r, centre W63 = point 64)")
mxe, l2e, fe = norms(we, "w_early (W52..W58, centre W55 = point 56)")
z66, z65 = exact(*load(66)[:2]), exact(*load(65)[:2])
s = [a - b for a, b in zip(z66, z65)]
mxs, l2s, fs = norms(s, "smooth step z(W66r) - z(W65r), unscaled")
c = Fr(mxl / mxs).limit_denominator(10 ** 12)
s = [c * x for x in s]
print(f"smooth step scaled by {float(c):.6e} to equal max norm; 2-norm ratio w/s = {l2l / (float(c) * l2s):.3f}")
meta = load(66)[2]
# p1 split of w_late (extras)
nop1 = [Fr(0) if i < M else x for i, x in enumerate(wl)]
onlyp1 = [x if i < M else Fr(0) for i, x in enumerate(wl)]
nop1e = [Fr(0) if i < M else x for i, x in enumerate(we)]
save("z_base", 66, wl, 0, meta)
save("z_wlate", 66, wl, 1, meta)
save("z_wlate_x1000", 66, wl, 1000, meta)
save("z_step", 66, s, 1, meta)
save("z_wearly", 66, we, 1, meta)
save("z_wlate_nop1", 66, nop1, 1, meta)
save("z_wlate_p1only", 66, onlyp1, 1, meta)
save("z_wearly_nop1", 66, nop1e, 1, meta)
save("z63_wlate", 63, wl, 1)
save("z55_wearly", 55, we, 1)
json.dump(dict(max_late=mxl, l2_late=l2l, max_early=mxe, l2_early=l2e, max_step=float(c) * mxs, l2_step=float(c) * l2s,
               states_late=[path(w) for w in late], states_early=[path(w) for w in early], base=path(66)),
          open(f"{OUT}/norms.json", "w"), indent=1)
