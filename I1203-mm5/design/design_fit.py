#!/usr/bin/env python3
"""#1203 design study: which gamma points below D 3.0625 would make step 4's planted test pass? Planted data only. Rules: criteria.md.

    python3 -I design_fit.py noise                                  # the noise scaling and the sds it gives
    python3 -I design_fit.py selftest                               # sha of fit_gamma.py, set specs, noise consistency
    python3 -I design_fit.py run TABLE.csv OUT.json [--procs=15] [--draws=100] [--sets=all|N9,A1,...] [--step4=PLANTED.json]
                                                    [--mutate=tau0|noneg|ignorenew]
    python3 -I design_fit.py selftest --mutate=lowenv                # must exit 1: an envelope below the measured changes

The fitting code is fits/fit_gamma.py (sha256 below, checked before import): pl_fit, off_fit, verdict, truths, wrong_calls.
What changes is only the set of eps, the windows' eps_min (all points, drop the lowest) and the noise sd of the added points.
Spreads are ranges over the 16 fit choices: not enclosures, not standard errors."""
import csv
import json
import math
import os
import sys
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FITS = os.path.join(HERE, "..", "fits")
FIT_SHA = "dcf71169019fba5de2e69b29d0571aa6f7225340c3cac416c2fd8ca6d93a9e15"
sys.path.insert(0, FITS)
import hashlib  # noqa: E402

_have = hashlib.sha256(open(os.path.join(FITS, "fit_gamma.py"), "rb").read()).hexdigest()
if _have != FIT_SHA:
    sys.exit(f"fits/fit_gamma.py sha256 {_have} is not {FIT_SHA}")
import fit_gamma as fg  # noqa: E402  (parses this script's argv too: harmless, tau is passed explicitly below)

argv = sys.argv[1:]
pos = [a for a in argv if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in argv if a.startswith("--") and "=" in a)
mut = opt.get("mutate", "")
TAU = 0.0 if mut == "tau0" else 0.02
NINE = list(fg.EXPECT_EPS)
CAND = [0.04, 0.035, 0.03, 0.025, 0.02]            # D 3.04, 3.035, 3.03, 3.025, 3.02: the slot of each candidate in the noise stream
NEAR_FIRST = CAND                                   # chain A adds in this order
LOW_FIRST = CAND[::-1]                              # chain B adds in this order
SETS = {"N9": []}
for _k in range(1, 6):
    SETS[f"A{_k}"] = NEAR_FIRST[:_k]
    if _k < 5:
        SETS[f"B{_k}"] = LOW_FIRST[:_k]
SPACES, EMAX = fg.SPACES, fg.EMAX
LEVELS = ("N1", "N2", "N1s")                        # N1 scored; N2 (x100) and N1s (steeper growth) reported
FLOOR = (1e-7, 1e-5, 1e-7)                          # the nine's sd at each level (step 4's two sds, and N1's again)
NOISE_ANCHOR = 0.044375


# ---------------------------------------------------------------- noise scaling
def measured_changes():
    """|gamma(M' 128) - gamma(M' 96)| at the seven D of the table that have both, from the stored CSVs."""
    out = []
    for r in csv.DictReader(open(os.path.join(FITS, "inputs", "grid_gamma.csv"))):
        if r["Mprime"] == "128":
            out.append((float(r["D"]) - 3, abs(float(r["gamma_change"]))))
    for r in csv.DictReader(open(os.path.join(FITS, "inputs", "gamma_tau_lowD.csv"))):
        if abs(float(r["D"]) - 3.044375) < 1e-12 and r["Mp"] == "128":
            out.append((0.044375, abs(float(r["gamma_change_from_lower_Mp"]))))
    return sorted(out)


def noise_model():
    m = measured_changes()
    if len(m) != 7:
        sys.exit(f"noise: expected 7 measured changes, found {len(m)}")
    le, ld = np.log([a for a, _ in m]), np.log([b for _, b in m])
    b, a = np.polyfit(le, ld, 1)
    res = ld - (a + b * le)
    se = float(res.std(ddof=2) / math.sqrt(np.sum((le - le.mean()) ** 2)))
    R = float(np.exp(res.max()))
    return dict(measured=m, a=float(a), b=float(b), se=se, R=R, rms=float(res.std(ddof=2)))


NM = noise_model()


def s_env(e):
    """Trend of the measured changes times the largest measured-to-trend ratio: covers all seven by construction."""
    return (0.1 if mut == "lowenv" else 1.0) * NM["R"] * math.exp(NM["a"]) * e ** NM["b"]


def s_steep(e):
    """Steeper growth: the envelope's value at eps 0.044375, then slope b - 2 se."""
    return s_env(NOISE_ANCHOR) * (e / NOISE_ANCHOR) ** (NM["b"] - 2 * NM["se"])


def sd_vec(eps, li):
    out = []
    for e in eps:
        if any(abs(e - n) < 1e-12 for n in NINE):
            out.append(FLOOR[li])
        elif li == 0:
            out.append(max(1e-7, s_env(e)))
        elif li == 1:
            out.append(100 * max(1e-7, s_env(e)))
        else:
            out.append(max(1e-7, s_steep(e)))
    return np.array(out)


# ---------------------------------------------------------------- fits over a set
def variants_set(eps):
    s = np.sort(eps)
    return [(sp, em, en) for sp in SPACES for em in EMAX for en in (float(s[0]), float(s[1]))]


def all_fits_set(eps, gam):
    out = dict(pl=[], off=[], variants=variants_set(eps))
    for sp, em, en in out["variants"]:
        k = (eps >= en - 1e-12) & (eps <= em + 1e-12)
        x, y = eps[k], gam[k]
        meta = dict(space=sp, emax=em, emin=en, n=int(k.sum()))
        assert k.sum() >= 5, meta
        out["pl"].append({**meta, **fg.pl_fit(x, y, sp)})
        out["off"].append({**meta, **fg.off_fit(x, y, sp)})
    return out


def cell(args):
    name, ti, li, g1, g2, draws = args
    eps_all = np.array(sorted(NINE + SETS[name]))
    T = fg.truths(g1, g2)[ti]
    rng = np.random.default_rng(np.random.SeedSequence([20261206, ti, min(li, 2)]))     # the nine: 9 normals a draw, as in step 4
    rng_c = np.random.default_rng(np.random.SeedSequence([20261206, ti, min(li, 2), 1]))  # the candidates: their own stream
    base = np.array([T["f"](e) for e in eps_all])
    sd = sd_vec(eps_all, li)
    slot = np.array([NINE.index(min(NINE, key=lambda n: abs(n - e))) if any(abs(e - n) < 1e-12 for n in NINE)
                     else 9 + CAND.index(min(CAND, key=lambda c: abs(c - e))) for e in eps_all])
    new = np.array([not any(abs(e - n) < 1e-12 for n in NINE) for e in eps_all])
    cnt = dict(ZERO=0, POSITIVE=0, NEGATIVE=0, OPEN=0)
    cnt2 = dict(ZERO=0, POSITIVE=0, NEGATIVE=0, OPEN=0)      # secondary rule SEC: the 8 variants with eps_max 0.3 and 0.2 only
    cov_p = cov_q = n_cov = 0
    g0s, g0v = [], []
    for _ in range(draws):
        z = np.concatenate([rng.standard_normal(9), rng_c.standard_normal(len(CAND))])  # common to every set; N9 repeats step 4's stream
        y = base + sd * z[slot]
        if mut == "ignorenew":
            keep = ~new
            f = all_fits_set(eps_all[keep], y[keep])
        else:
            f = all_fits_set(eps_all, y)
        v, lo, hi, _ = fg.verdict(f["off"], TAU, mut == "noneg")
        cnt[v] += 1
        cnt2[fg.verdict([x for x in f["off"] if x["emax"] <= 0.3 + 1e-12], TAU, mut == "noneg")[0]] += 1
        if math.isfinite(lo):
            g0s.append((lo, hi))
        g0v.append([x["gamma0"] for x in f["off"]])
        pp = [x["p"] for x in f["pl"] if math.isfinite(x["p"])]
        qq = [x["q"] for x in f["off"] if math.isfinite(x["q"])]
        if T["cls"] == "T0" and pp:
            n_cov += 1
            cov_p += min(pp) <= T["p"] <= max(pp)
        elif T["cls"] != "T0" and qq:
            n_cov += 1
            cov_q += min(qq) <= T["q"] <= max(qq)
    wc = sum(cnt[k] for k in fg.wrong_calls(T["cls"]))
    wc2 = sum(cnt2[k] for k in fg.wrong_calls(T["cls"]))
    return dict(set=name, added=SETS[name], level=LEVELS[li], name=T["name"], cls=T["cls"], want=T["want"], draws=draws, counts=cnt, wrong=wc,
                power=cnt[T["want"]] / draws, counts_sec=cnt2, wrong_sec=wc2, power_sec=cnt2[T["want"]] / draws, n_sd=[float(s) for s in sd],
                cover_p=cov_p / n_cov if T["cls"] == "T0" and n_cov else None,
                cover_q=cov_q / n_cov if T["cls"] != "T0" and n_cov else None,
                gamma0_range_median=[float(np.median([a for a, _ in g0s])), float(np.median([b for _, b in g0s]))] if g0s else [float("nan")] * 2,
                gamma0_variant_median=[float(np.median(c)) for c in np.array(g0v).T],
                variants=[list(v) for v in variants_set(eps_all if mut != "ignorenew" else eps_all[~new])],
                truth={k: v for k, v in T.items() if k in ("p", "q", "c", "g0")})


def score(cells, sec=False):
    """P1, P2 at level N1, per set: no wrong call on any truth (c = -0.25 included); every truth of a class reaches it in >= 50%.
    sec: the secondary rule (variants with eps_max <= 0.3 only), same P1 and P2."""
    res = {}
    W, P = ("wrong_sec", "power_sec") if sec else ("wrong", "power")
    for name in SETS:
        cs = [c for c in cells if c["set"] == name and c["level"] == "N1"]
        if not cs:
            continue
        wrong = [(c["name"], c[W]) for c in cs if c[W] > 0]
        cls = {}
        for c in cs:
            if c["name"] == "T0_c-0.25":
                continue
            cls.setdefault(c["want"], []).append(c[P] >= fg.POWER_BAR)
        quot = {k: all(v) for k, v in cls.items()}
        res[name] = dict(P1=not wrong, wrong=wrong, quotable=quot, P2=all(quot.values()) and len(quot) == 3, PASS=(not wrong) and all(quot.values()) and len(quot) == 3)
    return res


# ---------------------------------------------------------------- commands
def cmd_noise():
    print(f"measured |gamma(M' 128) - gamma(M' 96)| at {len(NM['measured'])} D (eps, change):")
    for e, d in NM["measured"]:
        print(f"  eps {e:.6f}  {d:.3e}   envelope {s_env(e):.3e}  ratio {d / s_env(e):.2f}")
    print(f"ln-ln fit: change = exp({NM['a']:.4f}) eps^({NM['b']:.4f}); residual rms in ln {NM['rms']:.3f}; se of slope {NM['se']:.3f}; largest measured/trend {NM['R']:.3f}")
    print(f"N1  envelope S(eps) = {NM['R']:.3f} * trend; candidate sd = max(1e-7, S); the nine at 1e-7")
    print(f"N2  = 100 x N1's candidate sd; the nine at 1e-5")
    print(f"N1s steeper: S(0.044375) * (eps/0.044375)^({NM['b'] - 2 * NM['se']:.3f}); candidate sd = max(1e-7, .)")
    print("\n   eps      D      N1 sd       N2 sd       N1s sd")
    for e in CAND:
        print(f"  {e:.3f}  {3 + e:.3f}  {sd_vec(np.array([e]), 0)[0]:.3e}  {sd_vec(np.array([e]), 1)[0]:.3e}  {sd_vec(np.array([e]), 2)[0]:.3e}")


def cmd_selftest():
    bad = []
    for e, d in NM["measured"]:
        if d > s_env(e) * (1 + 1e-9):
            bad.append(f"envelope below a measured change at eps {e}")
    for e in CAND:
        if sd_vec(np.array([e]), 0)[0] < 1e-7:
            bad.append(f"sd of the added eps {e} is below the 1e-7 floor")
    if not (sd_vec(np.array([0.02]), 2)[0] > sd_vec(np.array([0.02]), 0)[0]):
        bad.append("N1s is not steeper than N1 at eps 0.02")
    if fg.TAU != TAU:
        bad.append(f"fit_gamma.TAU {fg.TAU} != design TAU {TAU}")
    if variants_set(np.array(NINE)) != fg.variants():
        bad.append("the windows of the nine are not step 4's 16 variants")
    for n, a in SETS.items():
        if len(variants_set(np.array(sorted(NINE + a)))) != 16:
            bad.append(f"{n}: not 16 variants")
    if SETS["A5"] != sorted(SETS["B4"] + [0.04], reverse=True):
        bad.append("A5 and B4 plus 0.04 differ")
    for b in bad:
        print("FAIL", b)
    print("selftest:", "FAIL" if bad else "ok")
    sys.exit(1 if bad else 0)


def read_table(p):
    eps, gam, _ = fg.read_table(p)
    return eps, gam


def cmd_run():
    eps, gam = read_table(pos[1])
    g1 = float(gam[np.argmin(abs(eps - fg.ANCHORS[0]))])
    g2 = float(gam[np.argmin(abs(eps - fg.ANCHORS[1]))])
    draws = int(opt.get("draws", 100))
    names = list(SETS) if opt.get("sets", "all") == "all" else opt["sets"].split(",")
    nt = len(fg.truths(g1, g2))
    jobs = [(n, ti, li, g1, g2, draws) for li in range(len(LEVELS)) for n in names for ti in range(nt)]
    with Pool(int(opt.get("procs", 2))) as P:
        cells = P.map(cell, jobs, chunksize=1)
    sc, sc2 = score(cells), score(cells, sec=True)
    print(f"design run: sets {names}; tau {TAU}; mutate '{mut or '-'}'; draws {draws}; anchors gamma(0.044375) {g1:.10f}, gamma(0.3) {g2:.10f}")
    for li, lv in enumerate(LEVELS):
        print(f"\n== noise {lv}" + (" (scored)" if li == 0 else " (reported)"))
        print("set  added eps                      truth          ZERO POS NEG OPEN | wrong power | median gamma0 range")
        for n in names:
            for c in [c for c in cells if c["set"] == n and c["level"] == lv]:
                k = c["counts"]
                print(f"{n:3s}  {','.join(f'{e:g}' for e in c['added']) or '-':28s} {c['name']:13s} {k['ZERO']:5d}{k['POSITIVE']:4d}{k['NEGATIVE']:4d}{k['OPEN']:5d} | {c['wrong']:5d} {c['power']:5.2f} | "
                      f"[{c['gamma0_range_median'][0]:+.4f}, {c['gamma0_range_median'][1]:+.4f}]")
    print("\nscore at N1 (P1: no wrong call at sd 1e-7 level, c = -0.25 included; P2: ZERO, POSITIVE, NEGATIVE each quotable):")
    for n in names:
        s = sc[n]
        print(f"  {n:3s} added {','.join(f'{e:g}' for e in SETS[n]) or '-':28s} P1 {'PASS' if s['P1'] else 'FAIL'}  P2 {'PASS' if s['P2'] else 'FAIL'}  quotable {s['quotable']}  wrong {s['wrong']}  => {'PASS' if s['PASS'] else 'FAIL'}")
    print("\nsecondary rule SEC (reported, not step 4's: only the 8 variants with eps_max 0.3 and 0.2; same P1 and P2):")
    for n in names:
        s = sc2[n]
        print(f"  {n:3s} added {','.join(f'{e:g}' for e in SETS[n]) or '-':28s} P1 {'PASS' if s['P1'] else 'FAIL'}  P2 {'PASS' if s['P2'] else 'FAIL'}  quotable {s['quotable']}  wrong {s['wrong']}  => {'PASS' if s['PASS'] else 'FAIL'}")
    print("\nT0 c = -0.1, N1: median gamma0 of each of the 16 variants (space emax emin), by set:")
    for n in names:
        c = [c for c in cells if c["set"] == n and c["level"] == "N1" and c["name"] == "T0_c-0.1"][0]
        print(f"  {n:3s} " + " ".join(f"{v[0]}:{v[1]:g}:{v[2]:g}={g:+.4f}" for v, g in zip(c["variants"], c["gamma0_variant_median"])))
    rc = 0
    n1 = {(c["set"], c["name"]): c for c in cells if c["level"] == "N1"}

    def same(a, b):
        return a["counts"] == b["counts"] and a["gamma0_range_median"] == b["gamma0_range_median"]
    if "N9" in names and len(names) > 1:
        diff = {n: any(not same(n1[(n, c["name"])], n1[("N9", c["name"])]) for c in cells if c["set"] == n and c["level"] == "N1") for n in names if n != "N9"}
        print("\nthe added points move the result (some N1 cell differs from N9's):", diff)
        if mut == "ignorenew":
            sig = not any(diff.values())
            print("control ignorenew:", "FIRED (no set differs from N9)" if sig else "DID NOT FIRE (a set differs from N9 although the added points were dropped)")
            rc = 1 if sig else 0
        elif mut == "":
            if not all(diff.values()):
                print("FAIL: a set with added points gives N9's result in every N1 cell")
                rc = 3
    if mut == "tau0":
        sig = any(c["wrong"] > 0 or c["power"] < fg.POWER_BAR for (n, nm), c in n1.items() if nm == "T0_c0")
        print("control tau0:", "FIRED (T0 c = 0 is called wrong or not ZERO in some set)" if sig else "DID NOT FIRE")
        rc = 1 if sig else 0
    if mut == "noneg":
        sig = any(c["wrong"] > 0 for (n, nm), c in n1.items() if nm.startswith("T2"))
        print("control noneg:", "FIRED (T2 is called ZERO in some set)" if sig else "DID NOT FIRE")
        rc = 1 if sig else 0
    if "step4" in opt and "N9" in names and mut == "":
        old = json.load(open(opt["step4"]))
        bad = []
        for c in [c for c in cells if c["set"] == "N9" and c["level"] in ("N1", "N2")]:
            o = [x for x in old["cells"] if x["name"] == c["name"] and abs(x["sd"] - (1e-7 if c["level"] == "N1" else 1e-5)) < 1e-12][0]
            if o["counts"] != c["counts"] or abs(o["gamma0_range_median"][0] - c["gamma0_range_median"][0]) > 1e-12 or abs(o["gamma0_range_median"][1] - c["gamma0_range_median"][1]) > 1e-12:
                bad.append(c["name"] + " " + c["level"])
        print(f"\nbaseline N9 against step 4's planted.json ({len(old['cells'])} cells): {'reproduced, counts and median gamma0 ranges identical' if not bad else 'DIFFERENT: ' + str(bad)}")
        rc = rc or (0 if not bad else 2)
    json.dump(dict(mutate=mut, tau=TAU, draws=draws, sets={n: SETS[n] for n in names}, noise=NM, cells=cells, score=sc, score_sec=sc2), open(pos[2], "w"), indent=1)
    sys.exit(rc)


if __name__ == "__main__":
    cmd = pos[0] if pos else ""
    {"noise": cmd_noise, "selftest": cmd_selftest, "run": cmd_run}.get(cmd, lambda: sys.exit(__doc__))()
