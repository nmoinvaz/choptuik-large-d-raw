"""#1209 real read, as criteria.md (Main read, Amendment 1): the 49 states of ../states.json, the primary (M 320) and secondary (M 384) series, the 12 and 9 fit variants, dM, the plan
differences, the non-converged D 3.0300 table and the verdict. Exit 1 if a layout check fails on a converged state or a series is non-finite.

    real1209.py [--mutate=<lib1209 mutation>]
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib1209 as L  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.environ.get("RAW1204", os.path.expanduser("~/Source/choptuik-large-d-raw-push"))
mutate = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), "")
PRIMARY = [3.031, 3.0325, 3.035, 3.03875, 3.040, 3.0425, 3.045, 3.05]
SECONDARY = [3.033, 3.036, 3.038, 3.0425, 3.045, 3.05]
DM_D = [3.0425, 3.043, 3.04315, 3.045, 3.05]

states = json.load(open(os.path.join(HERE, "..", "states.json")))
rows = []
for s in states:
    path = s["path"].replace("$RAW", RAW).replace("~", os.path.expanduser("~"))
    S = L.read_state(path, mutate)
    ser = L.centre(S)
    ok, d, b = L.layout_check(S, ser)
    m, th, mg = L.min_c0(S["c0"], mutate)
    R, rng_, nk = L.series_R(S, mutate, ser)
    RC, rngC, _ = L.series_RC(S, mutate, ser)
    rows.append(dict(role=s["role"], D=S["D"], M=S["M"], Delta=S["Delta"], m=m, m_grid=mg, theta_min=th, tau_min=th / (2 * np.pi / S["Delta"]), lay_ok=ok, lay_d=d, lay_bound=b,
                     R=R, R_range=rng_, RC=RC, RC_range=rngC, Rm=R / m if m else float("nan"), c0max=float(S["c0"].max()), file=os.path.basename(path), path=s["path"]))
    print("%-12s D %-8g M %-4d m %.6e  (grid %.6e)  theta_min %.5f  tau_min %.5f  layout %s (%.2e / %.0e)  R %.4e (range %.1e)  R_C %.4e (range %.1e)  R/m %.4g" % (
        s["role"], S["D"], S["M"], m, mg, th, th / (2 * np.pi / S["Delta"]), "ok" if ok else "FAIL", d, b, R, rng_, RC, rngC, R / m), flush=True)

conv = [r for r in rows if r["role"] != "nonconverged"]
fails = []


def pick(role, M, Dlist):
    out = []
    for D in Dlist:
        c = [r for r in rows if r["role"] == role and r["M"] == M and abs(r["D"] - D) < 1e-9]
        if len(c) != 1:
            fails.append("series state D %g M %d: %d matches" % (D, M, len(c)))
            return None
        out.append(c[0])
    return out


P, Sd = pick("chain", 320, PRIMARY), pick("chain", 384, SECONDARY)
if any(not r["lay_ok"] for r in conv):
    fails.append("layout check failed on: " + ", ".join("%s D %g M %d" % (r["role"], r["D"], r["M"]) for r in conv if not r["lay_ok"]))
if not all(np.isfinite([r["m"] for r in conv] + [r["R"] for r in conv] + [r["RC"] for r in conv])):
    fails.append("non-finite m or R on a converged state")
if fails or P is None or Sd is None:
    print("STOP:", fails)
    json.dump(dict(mutate=mutate, rows=rows, fails=fails), open(os.path.join(HERE, "real1209.json"), "w"), indent=1, default=str)
    sys.exit(1)

# dM, plan differences
dM = {}
for D in DM_D:
    a = [r for r in rows if r["role"] in ("chain", "pair") and r["M"] == 320 and abs(r["D"] - D) < 1e-9]
    b = [r for r in rows if r["role"] in ("chain", "pair") and r["M"] == 384 and abs(r["D"] - D) < 1e-9]
    if len(a) == 1 and len(b) == 1:
        dM[D] = abs(a[0]["m"] - b[0]["m"]) / max(a[0]["m"], b[0]["m"])
plan = []
for v in [r for r in rows if r["role"] == "variant"]:
    c = [r for r in rows if r["role"] == "chain" and r["M"] == v["M"] and abs(r["D"] - v["D"]) < 1e-9]
    if len(c) == 1:
        plan.append(dict(D=v["D"], M=v["M"], file=v["file"], m_variant=v["m"], m_chain=c[0]["m"], rel=abs(v["m"] - c[0]["m"]) / c[0]["m"]))

Dp, mp_ = np.array([r["D"] for r in P]), np.array([r["m"] for r in P])
Ds_, ms_ = np.array([r["D"] for r in Sd]), np.array([r["m"] for r in Sd])
Vp, Vs = L.variants(Dp, mp_, mutate=mutate), L.variants(Ds_, ms_, windows=(4, 5, 6), mutate=mutate)
cls, why = L.classify(Dp, mp_, Vp, Vs, ms_[0], dM)


def fmt(v):
    return "none" if v is None else "%.5f" % v


print("\nprimary series (chain, M 320): D, m, R (range), R_C (range), R/m")
for r in P:
    print("  %-8g %.6e  %.4e (%.1e)  %.4e (%.1e)  %.4g" % (r["D"], r["m"], r["R"], r["R_range"], r["RC"], r["RC_range"], r["Rm"]))
print("secondary series (chain, M 384)")
for r in Sd:
    print("  %-8g %.6e  %.4e (%.1e)  %.4e (%.1e)  %.4g" % (r["D"], r["m"], r["R"], r["R_range"], r["RC"], r["RC_range"], r["Rm"]))
print("\nM-pair difference dM = |m(M 320) - m(M 384)| / m:", {k: "%.3e" % v for k, v in dM.items()})
print("plan differences |m(variant) - m(chain)| / m(chain):", [("%g/%d" % (p["D"], p["M"]), "%.2e" % p["rel"]) for p in plan])
for name, V in (("primary (12 variants)", Vp), ("secondary (9 variants)", Vs)):
    print("\n" + name + ": family window  D0  m30")
    for v in V:
        print("  %-5s %d  D0 %s  m30 %.5f  %s" % (v["family"], v["w"], fmt(v["D0"]), v["m30"], "in window" if L.in_window(v["D0"]) else ""))
    z = [v["D0"] for v in V if v["D0"] is not None]
    print("  fit-choice spread: D0 in [%s, %s] (%d of %d have a zero below the data), m30 in [%.5f, %.5f]" % (
        fmt(min(z) if z else None), fmt(max(z) if z else None), len(z), len(V), min(v["m30"] for v in V), max(v["m30"] for v in V)))
m_inc = bool(np.all(np.diff(mp_[:6]) > 0))
Rm = np.array([r["Rm"] for r in P])
print("\nprediction: layout check passes on every converged state: %s; m rises with D over the lowest 6 primary points: %s; R/m within a factor 3 over the primary series: max/min = %.3g -> %s" % (
    "held" if all(r["lay_ok"] for r in conv) else "MISSED", "held" if m_inc else "MISSED", Rm.max() / Rm.min(), "held" if Rm.max() / Rm.min() <= 3 else "MISSED"))
print("radius trend (primary): R(3.031) %.4e, R(3.05) %.4e, ratio %.4g; log-slope d ln R / dD over the lowest 4: %.4g" % (
    P[0]["R"], P[-1]["R"], P[0]["R"] / P[-1]["R"], np.polyfit(Dp[:4], np.log([r["R"] for r in P[:4]]), 1)[0]))
ref_p = next(r for r in P if abs(r["D"] - 3.0425) < 1e-9)
ref_s = next(r for r in Sd if abs(r["D"] - 3.0425) < 1e-9)
trend = {}
for key, name in (("R", "p,m"), ("RC", "C")):
    trend[key] = (P[0][key] / ref_p[key], Sd[0][key] / ref_s[key])
    print("radius-trend ratios, estimator %s: primary R(%g)/R(3.0425) = %.4g, secondary R(%g)/R(3.0425) = %.4g" % (name, P[0]["D"], trend[key][0], Sd[0]["D"], trend[key][1]))
allv = [v for t in trend.values() for v in t]
radius_trend = "falls toward the wall" if all(v < 1 / 1.5 for v in allv) else "rises toward the wall" if all(v > 1.5 for v in allv) else "not determined by this estimator"
print("RADIUS TREND (rule of Amendment 2): %s" % radius_trend)
print("R(M 320) / R(M 384) at the paired D:", {"%g" % D: ("%.3g" % (a["R"] / b["R"]), "%.3g" % (a["RC"] / b["RC"])) for D in (3.0425, 3.045, 3.05)
      for a in [next(r for r in rows if r["role"] in ("chain", "pair") and r["M"] == 320 and abs(r["D"] - D) < 1e-9)]
      for b in [next(r for r in rows if r["role"] in ("chain", "pair") and r["M"] == 384 and abs(r["D"] - D) < 1e-9)]})
print("tau_min (primary):", ["%g: %.5f" % (r["D"], r["tau_min"]) for r in P])
print("theta_min (primary):", ["%g: %.5f" % (r["D"], r["theta_min"]) for r in P])

nc = [r for r in rows if r["role"] == "nonconverged"]
lo, hi = min(v["m30"] for v in Vp), max(v["m30"] for v in Vp)
print("\nnon-converged D 3.0300 states (not fitted, not in the verdict); primary-series m30 spread [%.5f, %.5f]" % (lo, hi))
for r in nc:
    print("  %-52s M %d m %.6e theta_min %.5f R %.4e R_C %.4e layout %s" % (r["file"], r["M"], r["m"], r["theta_min"], r["R"], r["RC"], "ok" if r["lay_ok"] else "fails (%.2e > %.2e)" % (r["lay_d"], r["lay_bound"])))
print("\nVERDICT CLASS: %s %s" % (cls, ("(" + "; ".join(why) + ")") if why else ""))
print("no M pair exists below D 3.0425, so the resolution at D 3.031 to 3.040 is untested")
json.dump(dict(mutate=mutate, cls=cls, why=why, radius_trend=radius_trend, trend=trend, rows=rows, dM=dM, plan=plan, primary=dict(D=list(Dp), m=list(mp_), variants=Vp), secondary=dict(D=list(Ds_), m=list(ms_), variants=Vs), fails=fails),
          open(os.path.join(HERE, "real1209%s.json" % ("_" + mutate if mutate else "")), "w"), indent=1, default=str)
sys.exit(0)
