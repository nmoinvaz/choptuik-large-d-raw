"""#1230 step 2: planted truth for the across-D fit of the 24 near-null coordinates.

Truth: smooth functions of x = 1/(D - 1) at each coordinate's size and availability pattern (from step 1), plus Gaussian noise
of absolute size eps on the stored values. D = 1000 is left out, fitted by fitlib.fit (the code step 3 runs on the real
coordinates), and predicted. The planted value at D = 1000 is known, so pred - truth is the fit's true error.
Per (family, eps) cell it reports: the 50/90/100th percentile of |pred - truth| / eps; the fraction with |pred - truth|
<= 3 loo_rms (the error bar's coverage); the fraction with |pred - truth| <= 3 spread. Mutation (--mutate=shift10): one
available D (not 1000) is shifted by 10 eps; "caught" = that D has the largest |LOO| and it exceeds 5x the median of the
others'. The unmutated fits give the false-flag rate of the same rule.
The pass rule is in criteria_step2.md, written before this ran.
  planted_fit.py --coords=coords_all.json --out=planted_fit.json [--trials=R] [--eps=1e-24,1e-20,1e-16] [--procs=2] [--ks=22,23]
"""
import json, os, sys, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # -I drops the script's directory
import mpmath as mp
import fitlib as fl
from multiprocessing import Pool

mp.mp.dps = 150


def arg(name, default=None):
    for a in sys.argv[1:]:
        if a.startswith(f"--{name}="):
            return a.split("=", 1)[1]
    return default


FAMILIES = ("poly6", "pole_far", "asym", "pole_near")
TARGET = 1000


def truth_fn(fam, rng):
    """a function of xt = x / x(D=250) in (0, 1], values O(1); parameters from rng"""
    g = lambda: mp.mpf(rng.gauss(0, 1))
    if fam == "poly6":
        a = [g() * mp.mpf("0.6") ** j for j in range(7)]
        return lambda xt: mp.fsum(a[j] * xt ** j for j in range(7))
    if fam == "pole_far":  # pole at xt = -2
        a, b, c = g(), g(), g()
        return lambda xt: a + b / (1 + xt / 2) + c * xt
    if fam == "asym":  # factorially divergent series, truncated at 14 terms (the 1/n expansions are asymptotic)
        a = [g() for _ in range(15)]
        gg = mp.mpf("0.05")
        return lambda xt: mp.fsum(a[j] * mp.factorial(j) * (gg * xt) ** j for j in range(15))
    if fam == "pole_near":  # pole at xt = -1/12, next to the D = 20000 end: slow convergence on purpose
        a, b = g(), g()
        return lambda xt: a + b / (1 + 12 * xt)
    raise ValueError(fam)


def one(job):
    fam, eps, k, seed, Ds, size, mutate = job
    rng = random.Random(f"{fam}|{eps}|{k}|{seed}")
    eps_m = mp.mpf(eps)
    f = truth_fn(fam, rng)
    xhi = fl.XHI
    tr = {D: mp.mpf(size) * f(fl.xof(D) / xhi) for D in Ds}
    st = {D: tr[D] + eps_m * mp.mpf(rng.gauss(0, 1)) for D in Ds}
    fitD = [D for D in Ds if D != TARGET]
    sh = None
    if mutate:
        sh = fitD[seed % len(fitD)]  # cycles through every fitted D, so the ends and the interior are all tested
        st[sh] += 10 * eps_m * (1 if rng.random() < 0.5 else -1)
    r = fl.fit(fitD, [st[D] for D in fitD], targets=(TARGET,))
    p = r["pred"][TARGET]
    err = abs(p["pred"] - tr[TARGET])
    loo = dict(r["loo_std"])
    order = sorted(loo, key=lambda D: -abs(loo[D]))
    top = order[0]
    med_rest = sorted(abs(loo[D]) for D in order[1:])[len(order[1:]) // 2]
    flag = abs(loo[top]) > 5 * med_rest
    end = sh is not None and (sh in sorted(fitD)[:2] or sh in sorted(fitD)[-2:])
    out = dict(fam=fam, eps=eps, k=k, seed=seed, n_fit=len(fitD), end=bool(end), degree=r["degree"], err_over_eps=float(err / eps_m),
               err_over_loo=float(err / r["loo_rms"]) if r["loo_rms"] != 0 else float("inf"),
               err_over_spread=float(err / p["spread"]) if p["spread"] != 0 else float("inf"),
               err_over_nbr=float(err / p["loo_nbr"]) if p["loo_nbr"] else float("inf"),
               nbr_over_eps=float(p["loo_nbr"] / eps_m),
               loo_rms_over_eps=float(r["loo_rms"] / eps_m), spread_over_eps=float(p["spread"] / eps_m),
               top=top, flag=bool(flag), shifted=sh, caught=bool(flag and top == sh) if sh is not None else None, size=size)
    return out


def pct(v, q):
    v = sorted(v)
    return v[min(len(v) - 1, int(q * len(v)))]


def main():
    cj = json.load(open(arg("coords")))
    Ds, avail, sizes = cj["Ds"], cj["avail"], cj["sizes"]  # avail[k][str(D)] bool
    trials = int(arg("trials", "3"))
    epsl = arg("eps", "1e-24,1e-20,1e-16").split(",")
    procs = int(arg("procs", "2"))
    ksel = [int(x) for x in arg("ks", "").split(",") if x] or list(range(len(sizes)))  # --ks=22,23: those coordinates only
    jobs = []
    for mutate in (False, True):
        for fam in FAMILIES:
            for eps in epsl:
                for k in ksel:
                    Dk = [D for D in Ds if avail[k][str(D)] or D == TARGET]
                    for seed in range(trials):
                        jobs.append((fam, eps, k, seed, Dk, sizes[k], mutate))
    print(f"{len(jobs)} fits, {procs} procs", flush=True)
    t0 = time.time()
    with Pool(procs) as P:
        res = P.map(one, jobs, chunksize=8)
    print(f"done in {time.time() - t0:.0f} s", flush=True)
    cells = {}
    for mutate in (False, True):
        for fam in FAMILIES:
            for eps in epsl:
              for cls in ("full", "sparse"):
                rs = [r for j, r in zip(jobs, res) if j[0] == fam and j[1] == eps and bool(j[6]) == mutate
                      and ((r["n_fit"] >= 8) == (cls == "full"))]
                if not rs:
                    continue
                e = [r["err_over_eps"] for r in rs]
                c = dict(fam=fam, eps=eps, mutate=mutate, n=len(rs),
                         p50=pct(e, .5), p90=pct(e, .9), p100=pct(e, 1.0),
                         cover_loo=sum(r["err_over_loo"] <= 3 for r in rs) / len(rs),
                         cover_spread=sum(r["err_over_spread"] <= 3 for r in rs) / len(rs),
                         cover_nbr=sum(r["err_over_nbr"] <= 3 for r in rs) / len(rs),
                         nbr_over_eps_p50=pct([r["nbr_over_eps"] for r in rs], .5),
                         loo_over_eps_p50=pct([r["loo_rms_over_eps"] for r in rs], .5),
                         flag_rate=sum(r["flag"] for r in rs) / len(rs),
                         caught_rate=(sum(r["caught"] for r in rs) / len(rs)) if mutate else None,
                         caught_interior=(lambda q: sum(r["caught"] for r in q) / len(q) if q else None)([r for r in rs if mutate and not r["end"]]),
                         caught_end=(lambda q: sum(r["caught"] for r in q) / len(q) if q else None)([r for r in rs if mutate and r["end"]]),
                         cls=cls,
                         degree_median=pct([r["degree"] for r in rs], .5))
                cells[f"{fam}|{eps}|{'mut' if mutate else 'clean'}|{cls}"] = c
    print(f"{'family':10s} {'cls':6s} {'eps':>6s} {'run':5s} {'n':>4s} {'p50':>8s} {'p90':>8s} {'max':>8s} {'cov_loo':>7s} {'cov_nbr':>7s} {'cov_spr':>7s} "
          f"{'loo/eps':>8s} {'nbr/eps':>8s} {'flag':>5s} {'cgt_in':>6s} {'cgt_end':>7s} {'deg':>3s}   (errors in units of eps)")
    for key, c in cells.items():
        print(f"{c['fam']:10s} {c['cls']:6s} {c['eps']:>6s} {'mut' if c['mutate'] else 'clean':5s} {c['n']:4d} {c['p50']:8.3g} {c['p90']:8.3g} "
              f"{c['p100']:8.3g} {c['cover_loo']:7.3f} {c['cover_nbr']:7.3f} {c['cover_spread']:7.3f} {c['loo_over_eps_p50']:8.2g} {c['nbr_over_eps_p50']:8.2g} "
              f"{c['flag_rate']:5.2f} {(c['caught_interior'] if c['caught_interior'] is not None else float('nan')):6.2f} {(c['caught_end'] if c['caught_end'] is not None else float('nan')):6.2f} {c['degree_median']:3d}")
    json.dump(dict(cells=cells, trials=trials, eps=epsl, families=FAMILIES, n_fits=len(jobs), seconds=time.time() - t0,
                   records=res), open(arg("out", "planted_fit.json"), "w"), indent=0)


if __name__ == "__main__":
    main()
