#!/usr/bin/env python3
"""#1206 planted truth (criteria.md, "Planted truth" and Amendment 1): four plants through the refit's own code path.

Delta_p(D) = 1.64389 + 0.8 z (1 + z / 2) + A F(z), z = zeta(D) at n_s = -18.2, A = 0.05, evaluated at 80 digits (mpmath) on every row's D.
Data = Delta_p + sigma * N(0, 1) per row (numpy default_rng(seed), seeds 1-5) and the noise-free vector. The scan, the pass rule and the
selected-K rule are scan_lib's (criteria.md). Also: the coefficient rule, the mutated plants (c_j + 10 sigma_j), the misspecified cut.
    python3 plants.py [--out DIR] [--hp DIR] [--plants S1,S2,S3,P1] [--seeds 5] [--no-mis]
"""
import json
import os
import sys
import time

import mpmath as mp
import numpy as np
from flint import arb, ctx

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))     # -I drops the script's directory
import scan_lib as S  # noqa: E402

R = S.R
arg = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = arg("--out", os.path.join(HERE, "..", "plants"))
TILTED = os.path.join(HERE, "..", "step1", "tilted_points.csv")
mp.mp.dps = 80
NS_PLANT, A, BASE = mp.mpf("-18.2"), mp.mpf("0.05"), mp.mpf("1.64389")
KS = [int(k) for k in os.environ.get("KS", "16,20,24,28,32,36,40,48").split(",")]  # Amendment 7: KS=...,48,56
SEEDS = list(range(1, int(arg("--seeds", 5)) + 1))
E = R.ladder()[1]
THETA = mp.mpf(131.8) * mp.pi / 180
ZC = mp.exp(1j * THETA)
PLANTS = {
    "S1": lambda z: mp.sqrt(1 + z),
    "S2": lambda z: mp.sqrt(1 + z / mp.mpf("0.42")),
    "S3": lambda z: mp.re(mp.sqrt(1 - z / ZC)),
    "P1": lambda z: mp.re(1 / (1 - z / ZC)),
}


def zeta_mp(r):
    """zeta at the row's D: the exact decimal of its string, or with D_READER=float (the first run's reader) its double"""
    n = (mp.mpf(r.D) if R.D_READER == "float" else mp.mpf(r.Ds)) - 2
    u = (2 * n - (1 + NS_PLANT)) / (1 - NS_PLANT)
    return u - mp.sqrt(u * u - 1)


def plant_values(name, rows):
    F = PLANTS[name]
    vals = []
    for r in rows:
        z = zeta_mp(r)
        vals.append(BASE + mp.mpf("0.8") * z * (1 + z / 2) + A * F(z))
    assert abs(BASE + A * F(mp.mpf(0)) - (BASE + A)) < mp.mpf("1e-70"), "F(0) must be 1"
    return vals


def to_arb(v):
    ctx.prec = 1024
    return arb(mp.nstr(v, 80))


def noisy(vals, rows, seed):
    ctx.prec = 1024
    if seed is None:
        return [to_arb(v) for v in vals]
    g = np.random.default_rng(seed).standard_normal(len(rows))
    return [to_arb(v) + arb(float(r.sigma * x)) for v, r, x in zip(vals, rows, g)]


class Scan:
    """the K scan at one n_s: metrics and PASS for one data vector, both precisions"""

    def __init__(self, rows, ns):
        self.rows, self.ns = rows, ns
        self.sys = S.build(rows, ns, KS)
        self._formal = {}
        ht, hd = R.indices(rows, ("Ht",)), R.indices(rows, ("Hd",))
        self.v = {K: dict(Ht=S.pred_var(self.sys[K][1024], ht), Hd=S.pred_var(self.sys[K][1024], hd)) for K in KS}

    def formal(self, K, bits):
        if (K, bits) not in self._formal:
            self._formal[(K, bits)] = self.sys[K][bits].formal()
        return self._formal[(K, bits)]

    def run(self, y, dinf_ref):
        out = {}
        for K in KS:
            m, c = {}, {}
            for bits in (256, 1024):
                sy = self.sys[K][bits]
                c[bits] = sy.solve(y)
                m[bits] = S.metrics(sy, c[bits], y, dinf_ref, bits, self.v[K])
            p = S.passes(m[256], m[1024], E)
            out[K] = dict(m=m, c=c, p=p)
        ok = {K: out[K]["p"]["a"] and out[K]["p"]["b"] and out[K]["p"]["c"] and out[K]["p"]["d"] for K in KS}
        Ksel = S.select(KS, ok)
        # reported, not the rule: (a)-(c) read from the 1024-bit fit at every K, so that (d) cannot block a K
        ok1024 = {K: bool(np.abs(out[K]['m'][1024]['zHt']).max() <= S.MAXS and np.abs(out[K]['m'][1024]['zHd']).max() <= S.MAXS
                          and abs(out[K]['m'][1024]['dinf']) <= E) for K in KS}
        self.Ksel1024 = S.select(KS, ok1024)
        Kbest = min(KS, key=lambda K: out[K]["p"]["W"])
        return out, ok, Ksel, Kbest

    def coef_rule(self, res, c0, K):
        bits = res[K]["p"]["source"]
        sj, _ = self.formal(K, bits)
        return S.coef_rule(res[K]["c"][bits], c0[K]["c"][bits], sj)


def row(K, d):
    m, p = d["m"][d["p"]["source"]], d["p"]
    return (f"  K {K:2d} src {p['source']:4d} max|zHt| {np.abs(m['zHt']).max():8.3g} max|zHd| {np.abs(m['zHd']).max():8.3g} "
            f"dDinf/E {m['dinf'] / E:9.3g}  a {int(p['a'])} b {int(p['b'])} c {int(p['c'])} d {int(p['d'])}  W {p['W']:9.3g}"
            f"  (r: max|rHt| {np.abs(m['rHt']).max():8.3g} max|rHd| {np.abs(m['rHd']).max():8.3g} a0 {int(p['a0'])} b0 {int(p['b0'])})")


def main():
    t0 = time.time()
    os.makedirs(OUT, exist_ok=True)
    rows = R.load_rows(os.environ.get("DATA_COMMIT", "fae52d9b"), os.environ.get("TILTED", TILTED))
    names = arg("--plants", ",".join(PLANTS)).split(",")
    report = {"E": E, "KS": KS, "seeds": SEEDS, "plants": {}}
    sc = Scan(rows, -18.2)
    print(f"setup {time.time() - t0:.0f} s; {len(rows)} rows ({sum(r.role == 'fit' for r in rows)} fit, "
          f"{sum(r.role in ('Ht', 'Hd') for r in rows)} held out, {sum(r.role == 'excl' for r in rows)} excluded)")
    for name in names:
        vals = plant_values(name, rows)
        dref = BASE + A
        y0 = noisy(vals, rows, None)
        res0, ok0, Ksel0, Kbest0 = sc.run(y0, dref)
        print(f"\n== {name}: noise-free (Delta_inf of the plant {mp.nstr(dref, 8)}; E {E:.3e}); selected K {Ksel0}")
        for K in KS:
            print(row(K, res0[K]))
        rep = dict(noise_free=dict(Ksel=Ksel0, W={K: res0[K]["p"]["W"] for K in KS}), seeds={})
        seed_res = {}
        for seed in SEEDS:
            y = noisy(vals, rows, seed)
            res, ok, Ksel, Kbest = sc.run(y, dref)
            K_used = Ksel if Ksel is not None else Kbest
            cr = sc.coef_rule(res, res0, K_used)
            seed_res[seed] = (res, Ksel, K_used, cr, y)
            rep["seeds"][seed] = dict(Ksel=Ksel, K_used=K_used, coef_rule_max_sigma=cr, coef_ok=bool(cr <= S.COEF_BAR),
                                      W={K: res[K]["p"]["W"] for K in KS}, ok={K: bool(ok[K]) for K in KS})
            if seed == 1:
                print(f"-- {name}, seed 1")
                for K in KS:
                    print(row(K, res[K]))
            print(f"  seed {seed}: selected K {Ksel}, K used {K_used}, coefficient rule max |dc|/sigma_j {cr:.3g} (bar {S.COEF_BAR}), "
                  f"PASS seeds so far {sum(1 for s, v in seed_res.items() if v[1] is not None and v[3] <= S.COEF_BAR)}")
        npass = sum(1 for v in seed_res.values() if v[1] is not None and v[3] <= S.COEF_BAR)
        rep["n_pass_seeds"], rep["plant_pass"] = npass, bool(npass >= 4)
        print(f"== {name}: {npass} of {len(SEEDS)} seeds pass (needs 4): {'PASS' if npass >= 4 else 'FAIL'}")
        # mutated plant: seed 1, its K
        res, Ksel, K_used, _, y = seed_res[1]
        bits = res[K_used]["p"]["source"]
        sy = sc.sys[K_used][bits]
        sj, sinf = sc.formal(K_used, bits)
        rep["formal_sigma_Delta_inf_seed1"] = sinf
        mut = {}
        for j in sorted({1, K_used // 2, K_used}):
            c = list(res[K_used]["c"][bits])
            ctx.prec = bits
            c[j] = c[j] + arb(10 * sj[j])
            m = S.metrics(sy, c, y, dref, bits, sc.v[K_used])
            fire = dict(coef=True, a=bool(np.abs(m["zHt"]).max() > S.MAXS), b=bool(np.abs(m["zHd"]).max() > S.MAXS),
                        c=bool(abs(m["dinf"]) > E))
            mut[j] = dict(fire=fire, max_zHt=float(np.abs(m["zHt"]).max()), max_zHd=float(np.abs(m["zHd"]).max()), dinf_over_E=m["dinf"] / E)
            print(f"  mutated c_{j} + 10 sigma_j (K {K_used}): fails the combined rule {any(fire.values())}; fires {[k for k, v in fire.items() if v]};"
                  f" max|zHt| {mut[j]['max_zHt']:.3g} max|zHd| {mut[j]['max_zHd']:.3g} dDinf/E {mut[j]['dinf_over_E']:.3g}")
        rep["mutations"] = mut
        rep["mutations_all_fail"] = all(any(v["fire"].values()) for v in mut.values())
        report["plants"][name] = rep
    if "--no-mis" not in sys.argv:
        report["misspecified"] = {}
        for ns in (-18.0, -19.3, -20.0):
            scm = Scan(rows, ns)
            for name in [n for n in ("S1", "S2") if n in names]:
                vals = plant_values(name, rows)
                dref = BASE + A
                for seed in (None, 1):
                    y = noisy(vals, rows, seed)
                    res, ok, Ksel, Kbest = scm.run(y, dref)
                    key = f"{name} n_s {ns:g} seed {seed}"
                    report["misspecified"][key] = dict(Ksel=Ksel, W={K: res[K]["p"]["W"] for K in KS})
                    print(f"\n-- misspecified cut: {key}: selected K {Ksel}")
                    for K in KS:
                        print(row(K, res[K]))
    json.dump(report, open(os.path.join(OUT, "plants.json"), "w"), indent=1, default=float)
    print(f"\ndone in {time.time() - t0:.0f} s; written {os.path.join(OUT, 'plants.json')}")


if __name__ == "__main__":
    main()
