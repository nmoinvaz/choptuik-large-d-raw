"""sigma_1(D) laws at M 320: power (log10 s = a + p log10(D-3)) and exp(-c/(D-3)) (log10 s = a + b/(D-3)), both by la.lstsq (double-double QR,
solver/proof/la.py), equal weights in log10 s. Usage: k3_fit.py OUT.json [--mutate]. Run it with the venv python that imports la.
Controls: planted noiseless power and exp data on the same D must be fitted by their own model to rms < 1e-9 and by the other to rms > 1e-4;
--mutate permutes sigma over D and the fit of the real data must then get worse (exit 1 if it does not)."""
import json, sys, os, numpy as np
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-i1231r5/solver/proof")); import la
W = os.path.dirname(os.path.abspath(__file__)) + "/../out/weak/"
PTS = [("rn_mq_D3.0220_M320", "mq rn"), ("k3_mqfr_D3.0200_M320", "mqfr"), ("k3_nh3150r_D3.0150_M320", "nh3150r"), ("nh3140r_M320", "nh3140r"),
       ("nh3130r_M320", "nh3130r"), ("nh3125r_M320", "nh3125r"), ("nh3120r_M320", "nh3120r"), ("k3_nh3115r_D3.0115_M320", "nh3115r")]
def load():
    rows = []
    for f, name in PTS:
        p = W + f + ".json"
        if not os.path.exists(p): continue
        j = json.load(open(p)); s = j["sigma_exact"]; wh = j["where"]
        med = [w["centre_k_quantiles_10_50_90"][1] for w in wh]
        low = [s[i] for i in range(len(s)) if med[i] < 150]; band = [s[i] for i in range(len(s)) if med[i] >= 250]
        rows.append(dict(name=name, D=j["D"], s1=s[0], low=min(low) if low else None, band=min(band) if band else None))
    return rows
def fit(D, s, model):
    D, s = np.asarray(D, float), np.asarray(s, float)
    x = np.log10(D - 3) if model == "power" else 1 / (D - 3)
    A = np.stack([np.ones_like(x), x], 1); y = np.log10(s)
    r = la.lstsq(A, y, cov=False); res = y - A @ np.asarray(r.x)
    return dict(model=model, a=float(r.x[0]), slope=float(r.x[1]), rms_dex=float(np.sqrt(np.mean(res ** 2))), max_dex=float(np.max(abs(res))),
                resid_dex=[float(v) for v in res], n=len(D))
def both(D, s): return {m: fit(D, s, m) for m in ("power", "exp")}
def main():
    out = sys.argv[1]; mut = "--mutate" in sys.argv
    rows = load(); D = [r["D"] for r in rows]; s = [r["s1"] for r in rows]
    if mut: s = list(np.random.default_rng(1).permutation(s))
    res = {"points": rows, "mutated": mut}
    sets = {"all": list(range(len(rows))), "no_3.0125": [i for i, r in enumerate(rows) if r["name"] != "nh3125r"]}
    for k, ix in sets.items(): res["fit_s1_" + k] = both([D[i] for i in ix], [s[i] for i in ix])
    for fam in ("low", "band"):
        ix = [i for i, r in enumerate(rows) if r[fam] is not None]
        if len(ix) >= 3 and not mut: res["fit_" + fam] = both([D[i] for i in ix], [rows[i][fam] for i in ix])
    Dp = np.array(D); ok = True; ctl = {}
    for truth, (a, b) in (("power", (-3.0, -2.7)), ("exp", (-9.0, 0.04))):
        sp = 10 ** (a + b * np.log10(Dp - 3)) if truth == "power" else 10 ** (a + b / (Dp - 3))
        f = both(Dp, sp); own, other = f[truth]["rms_dex"], f["exp" if truth == "power" else "power"]["rms_dex"]
        ctl[truth] = dict(own=own, other=other, ok=bool(own < 1e-9 and other > 1e-4)); ok &= ctl[truth]["ok"]
    res["controls_planted"] = ctl
    json.dump(res, open(out, "w"), indent=1)
    for k in [k for k in res if k.startswith("fit_")]:
        for m, f in res[k].items(): print(f"{k:16s} {m:6s} n {f['n']} a {f['a']:+.4f} slope {f['slope']:+.4f} rms {f['rms_dex']:.4f} dex max {f['max_dex']:.4f}")
    print("planted controls", "ok" if ok else "FAIL", {k: (f"{v['own']:.1e}", f"{v['other']:.1e}") for k, v in ctl.items()})
    if mut:
        base = json.load(open(out.replace("_mutated", "")))["fit_s1_all"]["power"]["rms_dex"] if os.path.exists(out.replace("_mutated", "")) else None
        worse = base is None or res["fit_s1_all"]["power"]["rms_dex"] > 2 * base
        print("mutation: rms", res["fit_s1_all"]["power"]["rms_dex"], "vs unmutated", base, "-> fires" if worse else "-> DID NOT FIRE"); sys.exit(0 if worse else 1)
    sys.exit(0 if ok else 1)
main()
