"""col.py REPO_INNER_CONV CENTER.json V.npz --blk=J,M,N [--kappa=5,4,16] [--fill=2] [--thr=0] [--Mw=200] [--jstep=1]
Forecast only.  nk_second.py's window columns one at a time: the same sums as Bounds.window, as dot products, over the columns
just past the block (|mu| from M + 1 to Mw in the block's powers, and powers J + 1 to J + 3 at every |mu|).  v from a float
profile, `fill` on block rows it does not have.  --col=j,mu prints one column's parts."""
import json, sys, time
import numpy as np

sys.path.insert(0, sys.argv[1])
import nk_second as ns

args = [a for a in sys.argv[2:] if not a.startswith("--")]; kw = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
t0 = time.time(); d = json.load(open(args[0])); ns.S = d["S"]; ns.RHO = tuple(d["rho"]); cen = ns.load_centre(args[0])
JB, MB, NB = map(int, kw["blk"].split(",")); kb, ko, kf = map(float, kw.get("kappa", "5,4,16").split(","))
Mw, fill, thr = int(kw.get("Mw", "200")), float(kw.get("fill", "2")), float(kw.get("thr", "0"))
far = int(kw.get("far", "0"))                                              # nk_second.py's Mw, for its farj and farm classes
Mw = max(Mw, far)
Yf, cf, w = cen.floats(); rho = cen.rho_num / cen.rho_den; fl = ns.Float(rho, w)
if "fft" in kw: q = fl.products(Yf, cf)                                     # second_forecast_361.py's way: noise at every harmonic
else:
    P1 = ns.conv_direct(cf, Yf); q = dict(P1=P1, Z=fl.B(P1), Y2=ns.conv_direct(Yf, Yf))


def small(a):
    a = np.abs(a); a[a < thr] = 0
    return a


cA, YA, ZA, PA, Y2A = map(small, (cf, Yf, q["Z"], q["P1"], q["Y2"]))
Jc, Mc = cA.shape[0], ns.hw(cA); Jw = JB + 6
R = Jw + 2 * Jc + 4; Mg = Mw + 4 * Mc + 4
j = np.arange(R)[:, None]; m = np.arange(-Mg, Mg + 1)[None, :]
al = 1 / np.hypot(2 * j + 1, m * w); be = np.where(j > 0, 2 * j / np.hypot(2 * np.maximum(j, 1), m * w) / rho, 0)

z = np.load(args[1]); nY = len(z["yj"]); v = z["v"]
WY = np.ones((R, 2 * Mg + 1)); Wc = np.full((R, 2 * Mg + 1), ko); Wc[JB + 1:] = kf
WY[:JB + 1, Mg - MB:Mg + MB + 1] = fill; Wc[:JB + 1, Mg - NB:Mg + NB + 1] = kb * fill
for y_, m_, x in zip(z["yj"], z["ym"], v[:nY]):
    if y_ <= JB and abs(m_) <= MB: WY[y_, Mg + m_] = x
for y_, m_, x in zip(z["cj"], z["cm"], v[nY:-1]):
    if y_ <= JB and abs(m_) <= NB: Wc[y_, Mg + m_] = kb * x
alWY = al * WY
# only the rows and harmonics the columns below can ask for
S2 = ns.corr(cA, alWY, 0, Jw + Jc, Mw + 2 * Mc)
R1 = np.zeros((Jw + Jc + 1, 2 * (Mw + 2 * Mc) + 1)); R1[1:] = be[1:Jw + Jc + 1, Mg - Mw - 2 * Mc:Mg + Mw + 2 * Mc + 1] * S2
pp = np.maximum(j, 1)
H1 = np.where(j > 0, 0.5 * rho / pp * Wc, 0); H2 = np.where(j > 0, 0.25 * rho / pp * Wc, 0)


def dot(kern, g, j0, m0, sh):
    mk, mg = ns.hw(kern), ns.hw(g)
    return float((kern * g[j0 + sh:j0 + sh + kern.shape[0], mg + m0 - mk:mg + m0 + mk + 1]).sum())


def column(j0, m0):
    """(total, parts) of the column (j0, m0): a Y column for odd m0, a c column for even"""
    if m0 % 2:
        p = dict(YtoY=dot(cA, R1, j0, m0, 0), Ytoc=dot(PA, H1, j0, m0, 1))
    else:
        k = ko if j0 <= JB else kf
        p = dict(cY_byZ=dot(ZA, alWY, j0, m0, 0) / k, cY_byY=dot(YA, R1, j0, m0, 0) / k, ctoc=dot(Y2A, H2, j0, m0, 1) / k)
    return sum(p.values()), p


if "col" in kw:
    j0, m0 = map(int, kw["col"].split(",")); t, p = column(j0, m0)
    print(f"column ({j0}, {m0}): {t:.6g}  " + "  ".join(f"{k} {x:.4g}" for k, x in p.items()))
    sys.exit(0)
step = int(kw.get("jstep", "1"))
if far:
    Jf = 130; R2 = Jf + 2 * Jc + 4
    nc, nY, nZ, nP, nY2 = (x.sum() for x in (cA, YA, ZA, PA, Y2A))
    farj_Y = nc * nc / (rho * (2 * Jf + 1)) + 0.5 * rho * kf * nP / (Jf + 2)
    farj_c = (nZ / (2 * Jf + 3) + nY * nc / (rho * (2 * Jf + 1)) + 0.25 * rho * kf * nY2 / (Jf + 2)) / kf
    edge = [s_ * m_ for s_ in (1, -1) for m_ in (far, far - 1)]
    NYc = max(column(j0, m0)[1]["Ytoc"] for j0 in range(JB + 7) for m0 in edge if m0 % 2)
    Ncc = max(column(j0, m0)[1]["ctoc"] for j0 in range(JB + 7) for m0 in edge if not m0 % 2)
    farm_Y = nc * nc / (rho * w * (far + 1 - 2 * Mc)) + NYc
    farm_c = (nZ / (w * (far + 1 - ns.hw(ZA))) + nY * nc / (rho * w * (far + 1 - ns.hw(YA) - Mc))) / ko + Ncc
    print(f"far classes at Mw {far}, Jw {Jf} (j0 <= {JB + 6} for the couplings): farj_Y {farj_Y:.4f} farj_c {farj_c:.4f} farm_Y {farm_Y:.4f} farm_c {farm_c:.4f}; norms c {nc:.3g} Y {nY:.3g} Z {nZ:.3g}, hw c {Mc} Y {ns.hw(YA)} Z {ns.hw(ZA)}")
print(f"blk {JB},{MB},{NB} kappa {kb},{ko},{kf} rho {rho:.6g} thr {thr:g} fill {fill:g} ({time.time() - t0:.0f} s)")
js = sorted(set(list(range(0, JB + 1, step)) + [0, 1, JB]))
for parity, name, top in ((1, "Y", MB), (0, "c", NB)):
    # past the block in |mu|, the block's powers
    best = {}
    for m0 in range(top + 1, Mw + 1):
        if m0 % 2 != parity: continue
        best[m0] = max((column(j0, s * m0)[0], j0, s * m0) for j0 in js for s in (1, -1))
    w1 = max(best.values())
    print(f"  {name} past |mu| {top}: max {w1[0]:.4g} at (j, mu) ({w1[1]}, {w1[2]}); by |mu| " + " ".join(f"{k}:{best[k][0]:.3g}" for k in sorted(best)[::max(1, len(best) // 14)]))
    # past the block in j, every |mu|
    best = {}
    for j0 in range(JB + 1, JB + 6):
        best[j0] = max((column(j0, m0)[0], j0, m0) for m0 in range(-Mw, Mw + 1) if m0 % 2 == parity)
    w2 = max(best.values())
    print(f"  {name} past j {JB}: max {w2[0]:.4g} at (j, mu) ({w2[1]}, {w2[2]}); by j " + " ".join(f"{k}:{best[k][0]:.3g}" for k in sorted(best)))
print(f"  ({time.time() - t0:.0f} s)")
