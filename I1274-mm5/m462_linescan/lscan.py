#!/usr/bin/env python3
# m462: analysis of the line scan F(z66; D_j), D_j = D66 + j 2^-20, j = -20..20, from the stored residual vectors (no kernel).
#   lscan.py report [--vecdir DIR] [--m460 DIR] [--m460vec DIR]   d6 at strides 1, 2, 4 per block, ratios, jumps, control, checks
#   lscan.py --selftest [--mutate=nostride|nojump|noctl|nobit]    the rules on planted data
# d6 is exact: every entry is an integer multiple of 2^-400 (hi + lo), the stencil sum is an integer, one rounding at the end.
# Exit codes of report: 0 ok, 3 pipeline check, 4 control (as ordered) fails, 5 missing or non-finite vector, 6 a cross-check fails.
import sys, os, json, math, argparse
from fractions import Fraction
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dscan

HOME = os.path.expanduser("~")
SCB = 400
SC = 2.0 ** SCB
SCI = 2 ** SCB
J = list(range(-20, 21))
STRIDES = (1, 2, 4)
C6 = dscan.C6
FIXED = ["n6.a", "n6.c", "n7.p", "n7.m"]
SM_LO, SM_HI, NS_LO, NS_HI = 30.0, 100.0, 0.3, 3.0
RFLOOR = 1e-24                                   # a ratio with a term below this is "at the floor"
JUMP_FLOOR, JUMP_RATIO = 1e-10, 10.0
CLUSTER, BIGSTEP = 5.0, 100.0
CTL_RISE = 10.0
MUT = ""

NAMES = [dscan.label(i)[0] for i in range(dscan.NTOT)]
IDX = {}
for _i, _n in enumerate(NAMES): IDX.setdefault(_n, []).append(_i)
IDX = {k: np.array(v) for k, v in IDX.items()}


def to_int(fh, fl):
    fh, fl = np.asarray(fh, dtype=float), np.asarray(fl, dtype=float)
    if not np.isfinite(fh + fl).all(): raise ValueError("non-finite entry")
    return np.array([int(h * SC) + int(l * SC) for h, l in zip(fh.tolist(), fl.tolist())], dtype=object)


def to_float(a):
    return np.array([x / SCI for x in a], dtype=float)           # int / int is correctly rounded


def d6_int(V, c, s):
    acc = None
    for t, coef in zip(range(-3, 4), C6):
        v = coef * V[c + t * s]
        acc = v if acc is None else acc + v
    return to_float(acc)


def blocknorms(d):
    return {n: (float(np.abs(d[ix]).max()), math.sqrt(math.fsum(float(v) ** 2 for v in d[ix]))) for n, ix in IDX.items()}


def ratio(num, den):
    return None if (num < RFLOOR or den < RFLOOR) else num / den


def read(rm, rl):
    if rm is None or rl is None: return "at the floor"
    if SM_LO <= rm <= SM_HI and SM_LO <= rl <= SM_HI: return "smooth"
    if NS_LO <= rm <= NS_HI and NS_LO <= rl <= NS_HI: return "non-smooth"
    return "between"


def analyse(V, centre=0):
    """per block: d6 max and 2-norm at strides 1, 2, 4 about `centre`, R21, R42 and their readings"""
    nb = {}
    for s in STRIDES:
        ss = 1 if MUT == "nostride" else s              # mutation: the same stencil at every stride
        nb[s] = blocknorms(d6_int(V, centre, ss))
    out = {}
    for n in IDX:
        m = [nb[s][n][0] for s in STRIDES]
        l = [nb[s][n][1] for s in STRIDES]
        r21 = (ratio(m[1], m[0]), ratio(l[1], l[0]))
        r42 = (ratio(m[2], m[1]), ratio(l[2], l[1]))
        out[n] = dict(max=m, l2=l, R21=r21, R42=r42, read21=read(*r21), read42=read(*r42))
    return out


def flag_jumps(D):
    """D: (40, ne) first differences. Flag |D_t| >= JUMP_FLOOR and > JUMP_RATIO x each neighbour (edge: its one). -> [(entry, t, |D|, ratio)]"""
    if MUT == "nojump": return []
    ad = np.abs(D)
    out = []
    for t in range(ad.shape[0]):
        nbrs = [ad[u] for u in (t - 1, t + 1) if 0 <= u < ad.shape[0]]
        big = np.max(nbrs, axis=0)
        ok = (ad[t] >= JUMP_FLOOR) & np.all([ad[t] > JUMP_RATIO * x for x in nbrs], axis=0)
        for e in np.nonzero(ok)[0]:
            out.append((int(e), t, float(ad[t, e]), float(ad[t, e] / big[e]) if big[e] > 0 else math.inf))
    return out


def null_count(ne=320, nd=40, seeds=50, sigma=1e-6):
    c = []
    for sd in range(seeds):
        F = np.random.default_rng(1000 + sd).standard_normal((nd + 1, ne)) * sigma
        c.append(len(flag_jumps(np.diff(F, axis=0))))
    return float(np.mean(c)), int(np.max(c))


def jump_verdict(flags, n0mean):
    per_t = np.bincount([f[1] for f in flags], minlength=40) if flags else np.zeros(40, int)
    mean_t = len(flags) / 40
    clustered = bool(flags) and per_t.max() >= CLUSTER and per_t.max() >= CLUSTER * mean_t
    big = [f for f in flags if f[3] >= BIGSTEP]
    if clustered or big:
        return "jump", per_t
    return ("no jump (flags at most 2 N0, spread)" if len(flags) <= 2 * n0mean else "between (more flags than 2 N0, not clustered)"), per_t


def control(V, ctl, centre=0):
    """as ordered: whole-vector max-norm d6 at stride 1 must rise >= CTL_RISE x with V[centre] replaced by ctl; entry rule: the entry of the largest increment"""
    base = d6_int(V, centre, 1)
    W = dict(V); W[centre] = ctl
    dc = d6_int(W, centre, 1)
    inc = to_float(ctl - V[centre])
    X = int(np.argmax(np.abs(inc)))
    mb, mc = float(np.abs(base).max()), float(np.abs(dc).max())
    rise_all = mc / mb if mb > 0 else math.inf
    rise_x = abs(dc[X]) / abs(base[X]) if base[X] != 0 else math.inf
    ok_all = True if MUT == "noctl" else rise_all >= CTL_RISE
    return dict(base_max=mb, ctl_max=mc, rise_all=rise_all, entry=X, label=dscan.label(X), inc=float(abs(inc[X])),
                d6_inc_expected=20 * float(abs(inc[X])), base_entry=float(abs(base[X])), ctl_entry=float(abs(dc[X])), rise_entry=rise_x,
                ok_all=ok_all, ok_entry=rise_x >= CTL_RISE)


def identical(a, b):
    """bit identity of two (fh, fl)"""
    return bool(np.array_equal(a[0], b[0]) and (MUT == "nobit" or np.array_equal(a[1], b[1])))


# ---- report -------------------------------------------------------------------------------------------------------------------------------

def vec_path(d, name): return os.path.join(d, name + ".npz")


def load_pair(d, name):
    z = np.load(vec_path(d, name))
    return z["fh"], z["fl"]


def report(vecdir, m460, m460vec):
    res, rc = {}, 0
    names = {j: dscan.vname("f", j) for j in J}
    miss = [n for n in list(names.values()) + ["ctl"] if not os.path.exists(vec_path(vecdir, n))]
    if miss:
        print("missing vectors:", miss); return 5
    P = {j: load_pair(vecdir, names[j]) for j in J}
    PC = load_pair(vecdir, "ctl")
    try:
        V = {j: to_int(*P[j]) for j in J}
        VC = to_int(*PC)
    except ValueError as e:
        print("non-finite vector:", e); return 5
    print(f"vectors: {len(J)} line vectors + ctl, all finite, {dscan.NTOT} entries each: ok")

    f0 = float(np.abs(P[0][0] + P[0][1]).max())
    ok = dscan.pipeline_ok(f0)
    print(f"pipeline check: max abs F(z66; D66) = {f0:.4e}, expected {dscan.BASE_F:.3e} within {dscan.PIPE_TOL:g} relative: {'ok' if ok else 'FAIL'}")
    res["pipeline"] = dict(F0=f0, ok=ok)
    if not ok: return 3

    xc = []
    for j in (-12, -8, -4, 0, 4, 8, 12):
        o = "k0" if j == 0 else f"d_{'m' if j < 0 else 'p'}{abs(j) // 4}"
        xc.append((names[j], o, identical(P[j], load_pair(m460vec, o))))
    xc.append(("ctl", "ctl", identical(PC, load_pair(m460vec, "ctl"))))
    for a, b, same in xc: print(f"  bit-identity of {a} with m460's {b}: {'yes' if same else 'NO'}")
    d6d = np.load(os.path.join(m460, "d6_d.npz"))["d6"]
    mine4 = d6_int(V, 0, 4)
    same_d = bool(np.array_equal(mine4, d6d))
    print(f"  d6 at stride 4, centre 0 equals m460's d6_d.npz entry for entry: {'yes' if same_d else 'NO'} (max abs difference {np.abs(mine4 - d6d).max():.3e})")
    res["crosscheck"] = dict(bit=[[a, b, bool(s)] for a, b, s in xc], d6_d_equal=same_d)
    if not (all(s for _, _, s in xc) and same_d):
        print("cross-check FAILED: no verdict"); return 6

    A = analyse(V)
    others = sorted((n for n in IDX if n not in FIXED), key=lambda n: -A[n]["max"][0])[:5]
    rows = FIXED + others
    print("\nd6 per block, centre j = 0, steps 2^-20, 2^-19, 2^-18 (max norm | 2-norm), ratios R21 = d6(2^-19)/d6(2^-20), R42 = d6(2^-18)/d6(2^-19)")
    print(f"{'block':7s} {'max s=1':>10s} {'max s=2':>10s} {'max s=4':>10s} | {'2n s=1':>10s} {'2n s=2':>10s} {'2n s=4':>10s} | {'R21 max':>8s} {'R21 2n':>8s} {'reading':>11s} | {'R42 max':>8s} {'R42 2n':>8s} {'reading':>11s}")
    f = lambda x: "floor" if x is None else f"{x:.3g}"
    for n in rows:
        a = A[n]
        print(f"{n:7s} " + " ".join(f"{v:10.3e}" for v in a["max"]) + " | " + " ".join(f"{v:10.3e}" for v in a["l2"]) +
              f" | {f(a['R21'][0]):>8s} {f(a['R21'][1]):>8s} {a['read21']:>11s} | {f(a['R42'][0]):>8s} {f(a['R42'][1]):>8s} {a['read42']:>11s}" + ("   (largest other)" if n == others[0] else ""))
    wv = [max(A[n]["max"][k] for n in IDX) for k in range(3)]
    print(f"whole vector max norm: " + " ".join(f"{v:.3e}" for v in wv) + f"; R21 {f(ratio(wv[1], wv[0]))}, R42 {f(ratio(wv[2], wv[1]))}")
    res["blocks"] = {n: A[n] for n in rows}
    res["whole_max"] = wv

    # jumps: first differences of the n6.a entries over j
    ix = IDX["n6.a"]
    M6 = np.array([V[j][ix] for j in J], dtype=object)
    Dd = np.array([[x / SCI for x in row] for row in (M6[1:] - M6[:-1])], dtype=float)         # (40, 320), D_t between j = t-20 and t-19
    flags = flag_jumps(Dd)
    n0, n0max = null_count()
    verdict, per_t = jump_verdict(flags, n0)
    print(f"\njumps (first differences of the 320 n6.a entries over j; flag: abs >= {JUMP_FLOOR:g} and > {JUMP_RATIO:g}x each neighbour):")
    print(f"  flagged {len(flags)} steps in {len({f_[0] for f_ in flags})} entries; planted white noise of the same size: mean {n0:.1f}, max {n0max} (50 seeds)")
    print(f"  per step t (between j = t-20 and t-19), counts: {per_t.tolist()}")
    print(f"  verdict: {verdict}")
    big = sorted(flags, key=lambda x: -x[3])[:10]
    with open(os.path.join(HERE, "jumps.txt"), "w") as fh:
        fh.write(f"flagged steps of n6.a first differences, rule |D|>={JUMP_FLOOR:g} and >{JUMP_RATIO:g}x each neighbour; null mean {n0:.1f} max {n0max}\n")
        fh.write("entry(idx in n6.a)  step between j=a and a+1  abs(D)  ratio to larger neighbour\n")
        for e, t, v, r in sorted(flags, key=lambda x: (x[1], x[0])): fh.write(f"{e:5d}  {t - 20:+3d}  {v:.3e}  {r:.3g}\n")
    print("  ten largest ratios (entry, a, abs D, ratio): " + "; ".join(f"({e},{t - 20:+d},{v:.2e},{r:.3g})" for e, t, v, r in big))
    res["jumps"] = dict(flags=len(flags), entries=len({f_[0] for f_ in flags}), null_mean=n0, null_max=n0max, per_t=per_t.tolist(), verdict=verdict)

    # control
    C = control(V, VC)
    print(f"\ncontrol (z + w late at j = 0 only), d6 at 2^-20:")
    print(f"  whole-vector max norm: base {C['base_max']:.4e}, with ctl {C['ctl_max']:.4e}, rise {C['rise_all']:.3g}x (as ordered: at least {CTL_RISE:g}x): {'ok' if C['ok_all'] else 'FAILS'}")
    print(f"  entry of the largest increment {C['label']}: increment {C['inc']:.3e} (20x = {C['d6_inc_expected']:.3e}), d6 base {C['base_entry']:.3e} -> {C['ctl_entry']:.3e}, rise {C['rise_entry']:.3g}x: {'ok' if C['ok_entry'] else 'FAILS'}")
    res["control"] = C
    if not C["ok_all"]: rc = 4

    # supplementary (post-hoc)
    print("\nsupplementary (post-hoc, not part of the order): d6 at stride 1 over every allowed centre")
    print(f"{'c':>4s} {'whole max':>10s} {'n6.a 2n':>10s} {'n6.c 2n':>10s} {'n7.p 2n':>10s}")
    cen = []
    for c in range(-17, 18):
        nb = blocknorms(d6_int(V, c, 1))
        wm = max(v[0] for v in nb.values())
        cen.append((c, wm, nb["n6.a"][1], nb["n6.c"][1], nb["n7.p"][1]))
        print(f"{c:+4d} {wm:10.3e} {nb['n6.a'][1]:10.3e} {nb['n6.c'][1]:10.3e} {nb['n7.p'][1]:10.3e}")
    wms = [x[1] for x in cen]
    print(f"  whole-vector max norm over centres: min {min(wms):.3e}, max {max(wms):.3e}, spread {max(wms) / min(wms):.3g}x")
    res["centres"] = cen
    for e in (29, 169):
        k = e
        print(f"  first differences of n6.a {e} over j = -20..19 (x1e-6): " + " ".join(f"{Dd[t, k] * 1e6:+.2f}" for t in range(40)))
    json.dump(res, open(os.path.join(HERE, "results.json"), "w"), indent=1, default=lambda o: None if o is None else str(o))
    return rc


# ---- selftest ------------------------------------------------------------------------------------------------------------------------------

def exact_pair(vals):
    hi = np.array([float(v) for v in vals])
    lo = np.array([float(v - Fraction(float(v))) for v in vals])
    return hi, lo


def synth(rng, kind):
    """a planted dict j -> int vector over the full layout: monomials a (j h)^6 in n6.c and n7.p, noise in n6.a, zero elsewhere"""
    h = Fraction(1, 1 << 10)
    ac = [Fraction(int(x), 1 << 10) for x in rng.integers(1, 1 << 20, len(IDX["n6.c"]))]
    ap = [Fraction(int(x), 1 << 12) for x in rng.integers(1, 1 << 20, len(IDX["n7.p"]))]
    noise = rng.standard_normal((len(J), len(IDX["n6.a"]))) * 1e-6
    V = {}
    for jj, j in enumerate(J):
        hi, lo = np.zeros(dscan.NTOT), np.zeros(dscan.NTOT)
        x = (Fraction(j) * h) ** 6
        for ix, a in ((IDX["n6.c"], ac), (IDX["n7.p"], ap)):
            hh, ll = exact_pair([c * x for c in a]); hi[ix], lo[ix] = hh, ll
        hi[IDX["n6.a"]] = noise[jj]
        V[j] = to_int(hi, lo)
    return V, ac, ap, h


def selftest(mutate):
    global MUT
    MUT = mutate
    rng = np.random.default_rng(5)
    res = []

    def chk(name, ok, text):
        print(f"selftest {name}: {text}: {'ok' if ok else 'FAIL'}"); res.append(ok)

    x = np.array([0.0, 1.0, -3.5e-30, 2.0 ** -300, 1.0 + 2.0 ** -52]); l = np.array([0.0, 2.0 ** -60, 1e-47, 2.0 ** -360, 2.0 ** -80])
    ok = all(abs(to_float(to_int(x, l))[i] - float(Fraction(float(x[i])) + Fraction(float(l[i])))) == 0 for i in range(5))
    chk("round trip", ok, "hi + lo -> integer -> float equals the exact sum rounded once")

    V, ac, ap, h = synth(rng, "mono")
    A = analyse(V)
    for n, a in (("n6.c", ac), ("n7.p", ap)):
        r = A[n]
        d1 = max(abs(float(720 * c * h ** 6)) for c in a)
        ok = (abs(r["max"][0] / d1 - 1) < 1e-9 and abs(r["R21"][0] - 64) < 1e-6 and abs(r["R42"][0] - 64) < 1e-6 and abs(r["R21"][1] - 64) < 1e-6 and r["read21"] == "smooth" and r["read42"] == "smooth")
        chk(f"monomial {n}", ok, f"d6 max {r['max'][0]:.4e} (expect {d1:.4e}), R21 {r['R21'][0]:.8g}, R42 {r['R42'][0]:.8g} -> {r['read21']} (expect 64, smooth)")
    r = A["n6.a"]
    chk("white noise", r["read21"] == "non-smooth" and r["read42"] == "non-smooth",
        f"n6.a noise: R21 {r['R21'][0]:.3g}/{r['R21'][1]:.3g}, R42 {r['R42'][0]:.3g}/{r['R42'][1]:.3g} -> {r['read21']}, {r['read42']} (expect non-smooth)")
    r = A["n7.m"]
    chk("floor", r["read21"] == "at the floor", f"n7.m (all zero): {r['read21']} (expect at the floor)")

    ne = 320
    F = np.zeros((41, ne))
    for e in range(ne): F[:, e] = 1e-4 * (e % 7 + 1) * np.arange(41)           # smooth, slope 1e-4 per j and more
    F[27:, 11] += 1e-1                                                           # a step between j = +6 and +7 (t = 26)
    fl = flag_jumps(np.diff(F, axis=0))
    chk("planted step", len(fl) == 1 and fl[0][0] == 11 and fl[0][1] == 26 and fl[0][3] > 150,
        f"flags {[(e, t - 20, round(r)) for e, t, _, r in fl]} (expect entry 11 at a = +6 only, ratio about 200)")
    n0, n0max = null_count()
    chk("null count", n0 > 0, f"white noise 320 x 41: flagged mean {n0:.1f}, max {n0max} (must be above 0, else the rule never fires)")
    vs, _ = jump_verdict([(3, 26, 1e-2, 150.0)], n0)
    chk("verdict", vs == "jump", f"one step of ratio 150: '{vs}' (expect jump)")

    # control: a bump of 8e-6 (d6 increment 1.6e-4) at an entry of n5.a, on a smooth base and on a base with the n6.a noise
    bump = np.zeros(dscan.NTOT); bump[IDX["n5.a"][29]] = 8e-6
    ctl = V[0] + to_int(bump, np.zeros(dscan.NTOT))
    Vm = {j: V[j].copy() for j in J}
    for j in J: Vm[j][IDX["n6.a"]] = 0 * V[j][IDX["n6.a"]]                         # no noise: smooth base
    Cs, Cn = control(Vm, ctl + 0 * Vm[0]), control(V, ctl)
    chk("control smooth base", Cs["ok_all"] and Cs["ok_entry"] and abs(Cs["inc"] - 8e-6) < 1e-12, f"rise whole {Cs['rise_all']:.3g}x, entry {Cs['rise_entry']:.3g}x (expect both at least 10x)")
    chk("control noisy base", (not Cn["ok_all"]) and Cn["ok_entry"], f"rise whole {Cn['rise_all']:.3g}x (expect below 10: fails as ordered), entry {Cn['rise_entry']:.3g}x (expect at least 10x)")

    a = (np.array([1.0, 2.0]), np.array([1e-20, 2e-20])); b = (a[0].copy(), a[1].copy())
    b[1][1] = np.nextafter(b[1][1], 1.0)
    chk("bit identity", identical(a, a) and not identical(a, b), "equal vectors are identical; one ulp in a low part is detected")
    print("selftest result:", "all ok" if all(res) else "FAILED")
    return 0 if all(res) else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", default="")
    ap.add_argument("--vecdir", default=HOME + "/Source/i1274-scratch/m462_vectors")
    ap.add_argument("--m460", default=HOME + "/Source/raw-1274/I1274-mm5/m460_dscan")
    ap.add_argument("--m460vec", default=HOME + "/Source/i1274-scratch/m460_vectors")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--mutate", default="")
    a = ap.parse_args()
    if a.selftest: sys.exit(selftest(a.mutate))
    if a.cmd == "report": sys.exit(report(a.vecdir, a.m460, a.m460vec))
    ap.error("report | --selftest")
