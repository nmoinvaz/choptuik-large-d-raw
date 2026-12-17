#!/usr/bin/env python3
# m463 copy of m462's dscan.py (sha256 prefix 5483c87ea9388285; m462's copy of m460's). Changes (diff in dscan_m462_to_m463.diff): the state is a
# parameter of spec() (z65r = W65r's state, z66 = W66r's), the plan is W66r's stored plan for every evaluation except `pipe`, the default vecdir
# is m463_vectors, and evals.jsonl rows carry the plan's hash and the valley segment's length. `eval` is the only command m463 uses (the analysis
# is cmp63.py). The reports below are m460's and are not used.
# m460: the residual vector F(z; D_k) of W66r's state z on W66r's stored plan, for D_k = D66 + k dD, k = -3..3, and its
# sixth difference in k. Glue for rii.py's build(): the state, tilt chart and plan are build()'s, D and the stored z are
# overridden through hpkernel.driver.load, and the residual vector is captured from mode_matched.residual_max.
#   dscan.py eval NAME [--vecdir DIR]   one evaluation (kernel), writes DIR/NAME.npz and a row of evals.jsonl
#   dscan.py report [--vecdir DIR] [--series a,b[,c]]   d6 norms, rules, top 20 (no kernel); `pipe`: the pipeline checks only
#   dscan.py --selftest [--mutate=nojitter|nopipe|noctl|nostep]   the reading rules on planted data (no kernel)
import sys, os, json, time, math, hashlib, argparse
from fractions import Fraction
from decimal import Decimal
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.expanduser("~")
M, K = 320, 22
NTOT = 4 * M + 4 * M * K + 1
C6 = [-1, 6, -15, 20, -15, 6, -1]            # k = -3..3
KS = list(range(-3, 4))
D66 = float("3.00884375")                     # W66r's meta D, a double
BASE_F = 2.745e-28                            # W66r's |F| on its stored plan (m455 checks.log, m457 z_base)
BASE_STATE = HOME + "/Source/raw-1274/I1153-mm5/frontier/h22/W66_r5/nh30884375h22wr_D3.008844_M320.npz"
BASE_SHA = "c44820ac6ae2c656b62377877a0345fcaa7ab02c99bf2e7ef7399a087c6c8281"
CTL_STATE = HOME + "/Source/i1274-scratch/m457_inputs/z_wlate.npz"     # z + w late, rebuilt by m457_sigma_eff/build_w.py
CTL_SHA = "215db3517b8d2eaa16814fa5ae861e0fa9f4ac45fc198b3690495f9d01ff04cd"
SMOOTH, JITTER, CTL_MIN, PIPE_TOL = 1e-15, 1e-8, 1e-6, 2e-3
Z65_STATE = HOME + "/Source/raw-1274/I1153-mm5/frontier/h22/W65_r5/nh308875h22wr_D3.008875_M320.npz"
Z65_SHA = "08f880c5e0198c6363c89a11472d8f8d8e71c24471fb118545ffc639866b2c61"
D65 = float("3.008875")                       # W65r's meta D, a double
PIPE65 = 1.380e-28                            # W65r's |F| on its own stored plan (planchk/W65_r5_pt_stored.log, 2026-12-17 11:35)


def dvalue(series, k):
    if series == "a":                         # dD = 2^-15: every D_k is a double, so the solver's D has no rounding
        d = D66 + k * 2.0 ** -15
        assert Fraction(d) == Fraction(D66) + Fraction(k, 2 ** 15)
        return d
    if series == "b":                         # dD = 2^-14
        d = D66 + k * 2.0 ** -14
        assert Fraction(d) == Fraction(D66) + Fraction(k, 2 ** 14)
        return d
    if series == "d":                         # dD = 2^-18 (added after a_p2 read NaN, see README: deviation 1)
        d = D66 + k * 2.0 ** -18
        assert Fraction(d) == Fraction(D66) + Fraction(k, 2 ** 18)
        return d
    if series == "f":                         # dD = 2^-20 (m462 line scan)
        d = D66 + k * 2.0 ** -20
        assert Fraction(d) == Fraction(D66) + Fraction(k, 2 ** 20)
        return d
    if series == "e":                         # dD = 2^-17, the second step of d
        d = D66 + k * 2.0 ** -17
        assert Fraction(d) == Fraction(D66) + Fraction(k, 2 ** 17)
        return d
    if series == "c":                         # the walk's own decimals, D66 + k 3.125e-5, each rounded to a double
        return float(Decimal("3.00884375") + k * Decimal("3.125e-5"))
    raise ValueError(series)


def spec(name):
    """(D, state, own): own True = the plan stored in the state, False = W66r's stored plan (the line's plan)"""
    if name == "pipe": return D65, Z65_STATE, True        # pipeline check: z65r at its own D on its own plan
    if name == "pmut": return D65, Z65_STATE, False       # its control: the same on W66r's plan, must not read PIPE65
    if name == "chk66": return D66, BASE_STATE, False     # z66 at D66 through this path, bit for bit m462's k0
    kk = name.split("_")[1]                               # g_z (j = 0), g_m<j>, g_p<j>: z65r on W66r's plan at D66 + j 2^-20
    j = 0 if kk == "z" else (-1 if kk[0] == "m" else 1) * int(kk[1:])
    return dvalue("f", j), Z65_STATE, False


def vname(series, k, ctl=False):
    if k == 0: return "ctl" if ctl else "k0"
    return f"{series}_{'m' if k < 0 else 'p'}{abs(k)}"


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def label(i):
    if i < M: return ("p1", i)
    if i < 2 * M: return ("c0", i - M)
    if i < 2 * M + 4 * M * K:
        j = i - 2 * M
        return (f"n{j // (4 * M)}." + "pmac"[(j % (4 * M)) // M], j % M)
    j = i - 2 * M - 4 * M * K
    if j < M: return ("m_h", j)
    if j < 2 * M: return ("a_h", j - M)
    return ("Delta", 0)


def reading(d):
    return "smooth" if d < SMOOTH else ("jittering" if d >= JITTER else "intermediate")


def pipeline_ok(F):
    return abs(F / BASE_F - 1) < PIPE_TOL


def d6_exact(vecs):
    """vecs: seven (fh, fl) pairs for k = -3..3 -> sixth difference per entry, float64 of the exact sum"""
    n = len(vecs[0][0])
    out = np.empty(n)
    for i in range(n):
        t = Fraction(0)
        for c, (h, l) in zip(C6, vecs):
            t += c * (Fraction(float(h[i])) + Fraction(float(l[i])))
        out[i] = float(t)
    return out


def norms(d):
    return float(np.abs(d).max()), math.sqrt(math.fsum(float(v) ** 2 for v in d))


def evaluate(name, vecdir):
    D, path, own = spec(name)
    sys.path.insert(0, os.environ.get("HPDIR", os.getcwd()))
    sys.path.insert(0, os.path.join(os.environ.get("HPDIR", os.getcwd()), "i1274"))
    import hpkernel.driver as drv
    import mode_matched as MMD
    import rii
    cap = {}
    real_load = drv.load
    plan66 = real_load(BASE_STATE)[2]["segs"]        # W66r's stored plan, as stored

    def load(p):
        zh, zl, meta = real_load(p)
        meta = dict(meta)
        meta["D"] = D
        if not own: meta["segs"] = plan66
        return zh, zl, meta

    def residual_max(s, zh, zl):
        fh, fl = s.residual(zh, zl)
        cap["fh"], cap["fl"] = np.array(fh), np.array(fl)
        return float(np.abs(np.asarray(fh) + np.asarray(fl)).max())

    drv.load, MMD.residual_max = load, residual_max
    a = argparse.Namespace(state=path, tilt=True, match="valley", threads=4, hmax=0.05, A=1.45e-3, kappa=5.5, plan="stored",
                           mutate="", sigma="0", tol=1e-13)
    t0 = time.time()
    s, zh, zl, meta, info, used, m = rii.build(a, lambda msg: print(f"[{time.time() - t0:5.0f} s] {msg}", flush=True))
    assert len(cap["fh"]) == NTOT == len(zh), (len(cap["fh"]), NTOT, len(zh))
    fin = np.isfinite(cap["fh"] + cap["fl"])
    nbad = int((~fin).sum())
    if nbad == 0: assert float(np.abs(cap["fh"] + cap["fl"]).max()) == info["F"]
    os.makedirs(vecdir, exist_ok=True)
    np.savez(os.path.join(vecdir, name + ".npz"), fh=cap["fh"], fl=cap["fl"])
    row = dict(name=name, D=D, D_hex=D.hex(), F=info["F"], state=os.path.basename(path), state_sha=sha(path),
               vec_sha=sha(os.path.join(vecdir, name + ".npz")), sec=round(time.time() - t0, 1), kernel=info["kernel"],
               plan=info["plan"], chart=info.get("chart"), match=info["match"], n_nonfinite=nbad,
               nonfinite_blocks=sorted({label(int(i))[0] for i in np.nonzero(~fin)[0]}, key=str)[:40],
               F_finite_max=float(np.abs((cap["fh"] + cap["fl"])[fin]).max()) if fin.any() else None)
    row.update(own_plan=own, plan_sha=hashlib.sha256(json.dumps(used).encode()).hexdigest()[:16], seg6_len=len(used[6]), match_node=m)
    assert row["state_sha"] == (Z65_SHA if path == Z65_STATE else BASE_SHA), "input state differs from the one pre-registered"
    with open(os.path.join(HERE, "evals.jsonl"), "a") as fh:
        fh.write(json.dumps(row) + "\n")
    print(f"EVAL {name}: D {D!r} |F| {info['F']:.4e}, non-finite entries {nbad}", flush=True)


def load_vec(vecdir, name):
    z = np.load(os.path.join(vecdir, name + ".npz"))
    return z["fh"], z["fl"]


def report(vecdir, series, quiet=False):
    out, rc = {}, 0
    P = (lambda *x: None) if quiet else print
    F0 = float(np.abs(sum(np.asarray(v, dtype=np.float64) for v in load_vec(vecdir, "k0"))).max())
    out["F_k0"] = F0
    ok = pipeline_ok(F0)
    P(f"pipeline check: |F(z66; D66)| = {F0:.4e}, expected {BASE_F:.3e} within {PIPE_TOL:g} relative: {'ok' if ok else 'FAILED, stop'}")
    if not ok: rc = 3
    if os.path.exists(os.path.join(vecdir, "mut.npz")):
        Fm = float(np.abs(np.asarray(load_vec(vecdir, "mut")[0]) + np.asarray(load_vec(vecdir, "mut")[1])).max())
        fires = not pipeline_ok(Fm)
        P(f"pipeline mutation (D + 2^-40): |F| = {Fm:.4e}; the check {'fires (good)' if fires else 'DOES NOT FIRE'}")
        if not fires: rc = 3
        out["F_mut"] = Fm
    for sname in series:
        vs = [load_vec(vecdir, vname(sname, k)) for k in KS]
        nb = [int((~np.isfinite(h + l)).sum()) for h, l in vs]
        if any(nb):
            P(f"series {sname}: F is not finite at some D_k (non-finite entries by k=-3..3: {nb}); d6 undefined")
            out[sname] = dict(undefined=True, nonfinite_by_k=nb)
            continue
        Fk = [float(np.abs(h + l).max()) for h, l in vs]
        d = d6_exact(vs)
        mx, l2 = norms(d)
        step = dict(a=2.0 ** -15, b=2.0 ** -14, c=3.125e-5, d=2.0 ** -18, e=2.0 ** -17)[sname]
        lin = float(np.abs(((vs[4][0] + vs[4][1]) - (vs[2][0] + vs[2][1])) / (2 * step)).max())
        res = dict(max=mx, l2=l2, reading=reading(mx), F_k=Fk, dFdD_max=lin, step=step)
        np.savez(os.path.join(HERE, f"d6_{sname}.npz"), d6=d)
        top = np.argsort(-np.abs(d))[:20]
        res["top20"] = [dict(i=int(i), block=label(int(i))[0], idx=label(int(i))[1], d6=float(d[i])) for i in top]
        P(f"series {sname} (dD {step:.7g}): |F(z66; D_k)| max by k=-3..3: " + " ".join(f"{x:.3e}" for x in Fk))
        P(f"  max|dF/dD| (central, k=+-1) {lin:.3e};  d6 of the residual vector: max-norm {mx:.4e}, 2-norm {l2:.4e}  -> {reading(mx)}")
        out[sname] = res
    for s1, s2 in (("a", "b"), ("d", "e")):
        if s1 in out and s2 in out and "max" in out[s1] and "max" in out[s2] and out[s1]["max"] > 0:
            r = out[s2]["max"] / out[s1]["max"]
            out["ratio_max_" + s1 + s2] = r
            P(f"scaling {s2}/{s1}: d6(2dD)/d6(dD) max-norm {r:.3g} (smooth: 64; i.i.d. jitter: about 1); 2-norm "
              f"{out[s2]['l2'] / out[s1]['l2']:.3g}")
    if os.path.exists(os.path.join(vecdir, "ctl.npz")):
        for sname in [x for x in series if x in ("a", "b", "d", "e") and "max" in out.get(x, {})]:
            vs = [load_vec(vecdir, vname(sname, k, ctl=True)) for k in KS]
            dc = d6_exact(vs)
            mc, l2c = norms(dc)
            good = mc >= CTL_MIN
            P(f"control (z + w late at k=0 only), series {sname}: d6 max-norm {mc:.4e}, 2-norm {l2c:.4e}; rule >= {CTL_MIN:g}: "
              f"{'ok' if good else 'CONTROL FAILED: the measurement says nothing, stop'}")
            out["ctl_" + sname] = dict(max=mc, l2=l2c, ok=good)
            if not good: rc = 4
    json.dump(out, open(os.path.join(HERE, "results.json") if not quiet else os.devnull, "w"), indent=1)
    if not quiet:
        with open(os.path.join(HERE, "top20.txt"), "w") as fh:
            for sname in [x for x in series if "top20" in out.get(x, {})]:
                fh.write(f"series {sname}: largest 20 entries of d6 (block, index in block, d6); reported when the reading is not 'smooth'\n")
                for t in out[sname]["top20"]:
                    fh.write(f"  entry {t['i']:6d}  {t['block']:6s} {t['idx']:4d}  {t['d6']:+.4e}\n")
    return rc


def selftest(mutate):
    rng = np.random.default_rng(3)
    n, bad = 64, []

    def planted(h, jitter, deg=5):
        coef = [rng.standard_normal(n) for _ in range(deg + 1)]
        vs = []
        for k in KS:
            x = [sum(Fraction(float(c[i])) * (Fraction(k) * Fraction(h)) ** p for p, c in enumerate(coef)) for i in range(n)]
            if jitter and k == 2: x[17] += Fraction(jitter)
            hi = np.array([float(v) for v in x]); lo = np.array([float(v - Fraction(float(v))) for v in x])
            vs.append((hi, lo))
        return vs
    d = d6_exact(planted(3e-5, 0.0))
    ok1 = np.abs(d).max() < SMOOTH
    print(f"selftest smooth degree-5 polynomial in k: d6 max {np.abs(d).max():.2e} -> {reading(np.abs(d).max())} (must be smooth): {'ok' if ok1 else 'FAIL'}")
    jit = 0.0 if mutate == "nojitter" else 1e-6
    d = d6_exact(planted(3e-5, jit))
    top = int(np.argmax(np.abs(d)))
    ok2 = reading(np.abs(d).max()) == "jittering" and top == 17 and abs(abs(d[17]) - 6e-6) < 1e-9
    print(f"selftest planted 1e-6 at k=+2, entry 17: d6 max {np.abs(d).max():.3e} at entry {top} (expect 6e-6 at 17) -> "
          f"{reading(np.abs(d).max())}: {'ok' if ok2 else 'FAIL'}")
    sc = []
    for h in (3e-5, 6e-5):
        vs = []
        for k in KS:
            x = Fraction(7, 5) * (Fraction(k) * Fraction(h)) ** 6
            vs.append((np.array([float(x)]), np.array([float(x - Fraction(float(x)))])))
        sc.append(np.abs(d6_exact(vs)).max())
    ratio = sc[1] / sc[0] if mutate != "nostep" else sc[0] / sc[0]
    ok3 = abs(ratio - 64) < 1e-6
    print(f"selftest h^6 scaling: d6(2h)/d6(h) = {ratio:.6g} (expect 64): {'ok' if ok3 else 'FAIL'}")
    ok4 = pipeline_ok(BASE_F) and not pipeline_ok(BASE_F * (1.01 if mutate != "nopipe" else 1.0))
    print(f"selftest pipeline check: accepts {BASE_F:.3e}, rejects 1% off: {'ok' if ok4 else 'FAIL'}")
    ok5 = (1.6e-4 >= CTL_MIN) and not (1e-7 >= CTL_MIN) and not (mutate == "noctl")
    print(f"selftest control rule: 1.6e-4 passes, 1e-7 fails: {'ok' if ok5 else 'FAIL'}")
    ok6 = (reading(1e-16), reading(1e-12), reading(1e-8), reading(3e-5)) == ("smooth", "intermediate", "jittering", "jittering")
    print(f"selftest reading bands: {'ok' if ok6 else 'FAIL'}")
    return 0 if all((ok1, ok2, ok3, ok4, ok5, ok6)) else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", default="")
    ap.add_argument("name", nargs="?", default="")
    ap.add_argument("--vecdir", default=HOME + "/Source/i1274-scratch/m463_vectors")
    ap.add_argument("--series", default="a,b")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--mutate", default="")
    a = ap.parse_args()
    if a.selftest: sys.exit(selftest(a.mutate))
    if a.cmd == "eval": evaluate(a.name, a.vecdir)
    elif a.cmd in ("report", "pipe"): sys.exit(report(a.vecdir, [x for x in a.series.split(",") if x] if a.cmd == "report" else []))
    else: ap.error("eval NAME | report | pipe | --selftest")
