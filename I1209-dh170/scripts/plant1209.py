"""#1209 planted checks of criteria.md ("Plants" and Amendment 1). Exit 0 iff every item holds; with --mutate=<name> a control, which must exit 1.

    plant1209.py [--mutate=gridmin|swapmax|shiftD|wrongslice|radone] [--scratch DIR]
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib1209 as L  # noqa: E402

SCR = os.environ.get("SCRATCH1209", "/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/plants1209")
mutate = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), "")
if "--scratch" in sys.argv:
    SCR = sys.argv[sys.argv.index("--scratch") + 1]
os.makedirs(SCR, exist_ok=True)

RAW = os.path.expanduser("~/Source/choptuik-large-d-raw-push")
TEMPLATE = RAW + "/I1153-dh610/pilot/pilot_D3.0425_M320.npz"
DP = [3.031, 3.0325, 3.035, 3.03875, 3.040, 3.0425, 3.045, 3.05]      # primary, M 320
DS = [3.033, 3.036, 3.038, 3.0425, 3.045, 3.05]                       # secondary, M 384
TH0 = 0.3711 * np.pi
DELTA = 2.33
NUS = [0.0, 1e-6, 1e-4, 1e-3]
PLANTS = {
    "P1": (lambda D: 10 * (D - 3.0295), 3.0295),
    "P2": (lambda D: 1.2 * np.sqrt(D - 3.0295), 3.0295),
    "P1b": (lambda D: 10 * (D - 3.0150), 3.0150),
    "P3": (lambda D: 0.06 + 2 * (D - 3.031), None),
    "P4": (lambda D: 0.08 + 100 * (D - 3.031) ** 2, None),
}
fails = []
tmeta = json.loads(str(np.load(TEMPLATE, allow_pickle=False)["meta"]))


def check(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg, flush=True)
    if not cond:
        fails.append(msg)


def write_plant(name, D, M, mval, kappa, lam=1.0, tag="", eps=0.0):
    """a state file: p1, c0 and node 0's c = Sum_k C_k x0^k of the plant's own series (Amendment 2); meta copied from a real state with D and M replaced.
    eps: the stored c0 is changed by this relative amount after node 0's c is formed"""
    th = np.pi * np.arange(M) / M
    c0 = (mval + 0.3 * (1 - np.exp(kappa * (np.cos(2 * (th - TH0)) - 1)))) * lam
    p1 = 0.2 * np.cos(th - 0.3) + 0.05 * np.sin(3 * th)
    K = len(tmeta["nodes"])
    x0 = tmeta["nodes"][0]
    Cs = L.centre(dict(D=D, M=M, Delta=DELTA, p1=p1, c0=c0))[3]
    zz = np.zeros(2 * M + 4 * M * K + 2 * M + 1)
    zz[:M], zz[M:2 * M] = p1, c0 * (1 + eps)
    zz[2 * M + 3 * M:2 * M + 4 * M] = sum(Cs[k][0][:M] * x0 ** k for k in range(L.KC + 1))
    zz[-1] = DELTA
    meta = dict(tmeta, D=D, M=M)
    path = os.path.join(SCR, "%s_%s_D%.5f_M%d%s%s.npz" % (name, tag, D, M, "" if lam == 1.0 else "_lam%g" % lam, "" if eps == 0 else "_eps%g" % eps))
    np.savez(path, zh=zz, zl=np.zeros_like(zz), meta=json.dumps(meta))
    return path


def series(name, Ds, M, nu, kappa, seed, want_R=False):
    f = PLANTS[name][0]
    rng = np.random.default_rng(seed)
    rows = []
    for D in Ds:
        mval = float(f(D)) * (1 + nu * rng.standard_normal())
        S = L.read_state(write_plant(name, D, M, mval, kappa, tag="k%g_nu%g" % (kappa, nu)), mutate)
        m, th, mg = L.min_c0(S["c0"], mutate)
        rows.append(dict(D=D, m=m, theta=th, mtrue=mval, R=(L.series_R(S, mutate)[0] if want_R else None)))
    return rows


# 1. reader precision at nu = 0
worst_m, worst_th = {}, {}
for kappa in (5.5, 200.0):
    for M, Ds in ((320, DP), (384, DS)):
        rows = series("P1", Ds, M, 0.0, kappa, 1)
        worst_m[(kappa, M)] = max(abs(r["m"] - r["mtrue"]) for r in rows)
        worst_th[(kappa, M)] = max(abs(r["theta"] - TH0) for r in rows)
for key in worst_m:
    print("  kappa %g M %d: worst |m - m_true| %.2e, worst |theta_min - theta0| %.2e" % (key + (worst_m[key], worst_th[key])))
check(all(v <= 1e-10 for v in worst_m.values()) and all(v <= 1e-6 for v in worst_th.values()),
      "(1) reader precision at nu 0: |m - m_true| <= 1e-10 and |theta_min - theta0| <= 1e-6 at kappa 5.5 and 200, M 320 and 384")

# 2 and 3. recovery and classes
RES = []
print("plant  nu      class      primary D0 spread (12 variants; n none)      m30 spread          secondary D0 spread (9)")
for name, (f, truth) in PLANTS.items():
    for ni, nu in enumerate(NUS):
        seed = 1209 + 100 * list(PLANTS).index(name) + ni
        rp = series(name, DP, 320, nu, 5.5, seed)
        rs = series(name, DS, 384, nu, 5.5, seed + 50)
        Dp, mp_ = np.array([r["D"] for r in rp]), np.array([r["m"] for r in rp])
        Ds_, ms_ = np.array([r["D"] for r in rs]), np.array([r["m"] for r in rs])
        Vp, Vs = L.variants(Dp, mp_, mutate=mutate), L.variants(Ds_, ms_, windows=(4, 5, 6), mutate=mutate)
        dM = {}
        for D in (3.0425, 3.045, 3.05):
            a = next(r["m"] for r in rp if r["D"] == D)
            b = next(r["m"] for r in rs if r["D"] == D)
            dM[D] = abs(a - b) / max(a, b)
        cls, why = L.classify(Dp, mp_, Vp, Vs, ms_[0], dM)
        z = [v["D0"] for v in Vp if v["D0"] is not None]
        zs = [v["D0"] for v in Vs if v["D0"] is not None]
        m30 = [v["m30"] for v in Vp]
        sp = "[%.5f, %.5f] n none %d" % (min(z), max(z), len(Vp) - len(z)) if z else "none (n none %d)" % len(Vp)
        ss = "[%.5f, %.5f]" % (min(zs), max(zs)) if zs else "none"
        print("%-5s %-7g %-10s %-44s [%.4f, %.4f]  %s%s" % (name, nu, cls, sp, min(m30), max(m30), ss, ("  (" + "; ".join(why) + ")") if why else ""))
        RES.append(dict(plant=name, nu=nu, cls=cls, why=why, D0_lo=min(z) if z else None, D0_hi=max(z) if z else None, m30_lo=min(m30), m30_hi=max(m30),
                        variants=Vp, own=None))
        if name in ("P1", "P2") and nu <= 1e-4:
            check(z and min(z) <= truth <= max(z), "(2) %s nu %g: true zero %.4f inside the fit-choice spread %s" % (name, nu, truth, sp))
        if name in ("P1", "P2") and nu <= 1e-6:
            fam = "lin" if name == "P1" else "sqrt"
            own = next(v for v in Vp if v["family"] == fam and v["w"] == 4)
            d0 = own["D0"]
            check(d0 is not None and abs(d0 - truth) <= 2e-4, "(2) %s nu %g: own-family window-4 zero %s within 2e-4 of %.4f" % (name, nu, "%.6f" % d0 if d0 else None, truth))
            RES[-1]["own"] = d0
        if name in ("P3", "P4", "P1b"):
            check(cls != "PHYSICAL", "(3) %s nu %g: not flagged PHYSICAL (%s)" % (name, nu, cls))
        if name in ("P1", "P2"):
            check(cls != "CHARTS", "(3) %s nu %g: not CHART'S (%s)" % (name, nu, cls))

# 4. layout check (Amendment 2)
print("layout check, tolerance %.0e:" % L.LAYOUT_TOL)
for kappa in (5.5, 200.0):
    for M in (320, 384):
        ok, d, tol = L.layout_check(L.read_state(write_plant("P1", 3.031, M, 0.015, kappa, tag="lay"), mutate))
        check(ok, "(4a) layout check on P1 D 3.031 kappa %g M %d: max difference %.2e" % (kappa, M, d))
firstfail = None
for eps in (1e-12, 1e-11, 1e-10, 1e-9):
    ok, d, tol = L.layout_check(L.read_state(write_plant("P1", 3.031, 320, 0.015, 5.5, tag="lay", eps=eps), mutate))
    print("  stored c0 changed by relative %.0e: difference %.2e -> %s" % (eps, d, "passes" if ok else "fails"))
    if not ok and firstfail is None:
        firstfail = eps
check(not L.layout_check(L.read_state(write_plant("P1", 3.031, 320, 0.015, 5.5, tag="lay", eps=1e-9), mutate))[0], "(4b) c0 changed by relative 1e-9 in the stored array fails the layout check (smallest failing in the table: %s)" % firstfail)
check(not L.layout_check(L.read_state(write_plant("P1", 3.031, 320, 0.015, 5.5, tag="lay"), "wrongslice"))[0], "(4c) c0 read from the p1 slice fails the layout check")

# 5. radius estimator
rho = 0.07
nk = np.array([rho ** -k * (1 + 0.3 * (-1) ** k) for k in range(L.KC + 1)])
Rsyn = L.radius_from_norms(nk, mutate)[0]
check(abs(Rsyn - rho) <= 1e-3 * rho, "(5a) synthetic series with parity oscillation: R %.6g vs rho %.6g within 1e-3 relative" % (Rsyn, rho))
base = L.read_state(write_plant("P1", 3.031, 320, 0.015, 5.5, tag="rad"))
Rl = {}
for lam in (1e-3, 1e-4):
    S = L.read_state(write_plant("P1", 3.031, 320, 0.015, 5.5, lam=lam, tag="rad"))
    Rl[lam] = L.series_R(S, mutate)
ratio = Rl[1e-3][0] / Rl[1e-4][0]
print("  R(lam 1e-3) %.6g (window range %.2e), R(lam 1e-4) %.6g (%.2e), ratio %.6f" % (Rl[1e-3][0], Rl[1e-3][1], Rl[1e-4][0], Rl[1e-4][1], ratio))
check(abs(ratio / 10 - 1) <= 0.01, "(5b) R(c0 x 1e-3) / R(c0 x 1e-4) = %.5f, 10 within 1%%" % ratio)
R0 = L.series_R(base, mutate)[0]
rng = np.random.default_rng(1209)
pert = dict(base, p1=base["p1"] * (1 + 2.22e-16 * rng.uniform(-1, 1, base["p1"].shape)), c0=base["c0"] * (1 + 2.22e-16 * rng.uniform(-1, 1, base["c0"].shape)))
dR = abs(L.series_R(pert, mutate)[0] - R0) / R0
check(dR <= 1e-6, "(5c) R moves by %.2e relative under a 2.2e-16 random input change (<= 1e-6)" % dR)
print("  R at the plant P1 D 3.031: %.5g, m %.5g, R/m %.4g" % (R0, 0.015, R0 / 0.015))
nkc = np.array([rho ** -k if k % 2 == 0 else 0.0 for k in range(L.KC + 1)])
Rc = L.radius_from_norms(nkc, mutate, ks=(8, 10, 12, 14))[0]
check(abs(Rc - rho) <= 1e-3 * rho, "(5d) synthetic C series (even k only): R_C %.6g vs rho %.6g within 1e-3 relative" % (Rc, rho))
RC0 = L.series_RC(base, mutate)
RC1 = L.series_RC(pert, mutate)
check(abs(RC1[0] - RC0[0]) / RC0[0] <= 1e-6, "(5e) R_C moves by %.2e relative under a 2.2e-16 random input change (<= 1e-6)" % (abs(RC1[0] - RC0[0]) / RC0[0]))
print("  R_C at the plant P1 D 3.031: %.5g (window range %.2e)" % (RC0[0], RC0[1]))

json.dump(dict(mutate=mutate, fails=fails, results=RES, worst_m={str(k): v for k, v in worst_m.items()}), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "plant1209%s.json" % ("_" + mutate if mutate else "")), "w"), indent=1, default=str)
print("FAILED: %d" % len(fails) if fails else "all plant checks hold")
sys.exit(1 if fails else 0)
