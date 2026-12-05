"""Markdown tables for REPORT.md from the result files (no numbers typed by hand).   make_tables.py  ->  results/tables/*.md"""
import csv
import glob
import json
import os

import numpy as np

R = "/home/sprite/out1200/results"
T = f"{R}/tables"
os.makedirs(T, exist_ok=True)


def md(rows, header):
    s = "| " + " | ".join(header) + " |\n|" + "|".join("---" for _ in header) + "|\n"
    for r in rows:
        s += "| " + " | ".join(str(c) for c in r) + " |\n"
    return s


def sci(x, n=3):
    return "" if x is None else f"{x:.{n}e}"


def load_json(p):
    return json.load(open(p)) if os.path.exists(p) else None


# ---------------------------------------------------------------- g table
def g_table(Dc):
    rows = []
    for r in csv.DictReader(open(f"{R}/g_table.csv")):
        D, g = float(r["D"]), float(r["g"])
        rows.append((f"{D:.6g}", r["side"], r["M"], "1" if r["use"] == "1" else "0", sci(g, 6), sci(float(r["sigma"]), 1), sci(float(r["g_grid"]), 6),
                     f"{g / (D - Dc):.5f}", r["source"][:70]))
    open(f"{T}/g_table.md", "w").write(md(rows, ["D", "side", "M", "used", "g (continuum)", "σ_g", "g (grid)", f"g/(D−{Dc:.7f})", "source"]))


# ---------------------------------------------------------------- planted tables
def _det(rec, z):
    return bool(rec) and rec["ratio"] <= 0.5 and abs(rec["zb"]) >= z


def planted_tab(prefix, label, Z=6.0):
    out = []
    for p in sorted(glob.glob(f"{R}/p1/{prefix}_*.json"), key=lambda s: float(s.split("_")[-1][:-5])):
        j = json.load(open(p))
        w = j["window"]
        tab = []
        for key, lst in j["runs"].items():
            fam, sz = key.split("|")
            row = dict(truth=fam, s=float(sz), n=len(lst))
            for t in ("K32", "KL", "KJ"):
                row["det_" + t] = float(np.mean([_det(r[t], Z) for r in lst]))
            row["any"] = float(np.mean([any(_det(r[t], Z) for t in ("K32", "KL", "KJ")) for r in lst]))
            dcs = np.array([r["S_Dc"] for r in lst if r["S_Dc"] is not None])
            row["Dc_sd"] = float(dcs.std()) if len(dcs) else None
            tab.append(row)
        smooth = next(t for t in tab if t["truth"] == "S")
        fp = {t: smooth["det_" + t] for t in ("K32", "KL", "KJ")}
        sstar = {}
        for t in ("K32", "KL", "KJ"):
            rows = sorted([x for x in tab if x["truth"] == t], key=lambda x: x["s"])
            ok = [x["s"] for x in rows if x["det_" + t] >= 0.8]
            sstar[t] = min(ok) if ok else None
        sd = [x["Dc_sd"] for x in tab if x["truth"] == "S" and x.get("Dc_sd") is not None]
        out.append((w, j["n"], j["base"]["k"], sci(j["base"]["loo"], 2), f"{fp['K32']:.3f}", f"{fp['KL']:.3f}", f"{fp['KJ']:.3f}",
                    sci(sstar["K32"], 0) if sstar["K32"] else "none", sci(sstar["KL"], 0) if sstar["KL"] else "none",
                    sci(sstar["KJ"], 0) if sstar["KJ"] else "none", sci(sd[0], 1) if sd else ""))
    hdr = ["window D ≤", "rows", "base k", "base LOO", "FP |u|^1.5", "FP u ln|u|", "FP jump", "s* |u|^1.5", "s* u ln|u|", "s* jump", "sd(D_c) smooth plants"]
    open(f"{T}/{label}.md", "w").write(md(out, hdr))
    # full power curves
    cur = []
    for p in sorted(glob.glob(f"{R}/p1/{prefix}_*.json"), key=lambda s: float(s.split("_")[-1][:-5])):
        j = json.load(open(p))
        for key, lst in j["runs"].items():
            fam, sz = key.split("|")
            if fam != "S":
                cur.append((j["window"], fam, sci(float(sz), 0), len(lst), f"{np.mean([_det(r[fam], Z) for r in lst]):.2f}",
                            f"{np.mean([any(_det(r[t], Z) for t in ('K32', 'KL', 'KJ')) for r in lst]):.2f}"))
    open(f"{T}/{label}_curves.md", "w").write(md(cur, ["window", "planted kink", "s", "n", "own type detected", "any type detected"]))


def real_tab(path, label, key="decide_refit", Z=6.0):
    j = load_json(path)
    if not j:
        return
    rows = []
    for w, r in j.items():
        d = r.get(key) or r.get("decide")
        Dc = d.get("S_Dc") or r.get("Dc")
        lim = r["limits"]
        rows.append((w, r["n"], "yes" if r["resolved"] else "no", d["S_k"], f"{d['S_loo']:.3g}",
                     "" if Dc is None else f"{Dc:.9f}",
                     *[f"{d[f]['ratio']:.2f} / {d[f]['zb']:.1f} / {'DETECTED' if _det(d[f], Z) else 'no'}{' (z5: ' + ('DETECTED' if d[f]['det'] else 'no') + ')' if _det(d[f], Z) != d[f]['det'] else ''}" if d[f] else "-" for f in ("K32", "KL", "KJ")],
                     *[f"{lim[f]['plus']:.2e} / {lim[f]['minus']:.2e}" if lim[f]['plus'] and lim[f]['minus'] else "n/a" for f in ("K32", "KL", "KJ")]))
    open(f"{T}/{label}.md", "w").write(md(rows, ["window", "rows", "resolved", "k", "smooth LOO", "D_c" if "g" in label else "D_c (fixed)",
                                                    "|u|^1.5: LOO ratio / z / verdict", "u ln|u|: ratio / z / verdict", "jump: ratio / z / verdict",
                                                    "3σ limit on |s| (+/−): |u|^1.5", "u ln|u|", "jump"]))


# ---------------------------------------------------------------- part 2
def p2_tables():
    out = []
    for em in ("R", "C", "S"):
        j = load_json(f"{R}/p2/real_{em}.json")
        if not j:
            continue
        for w, r in j.items():
            b = r["best"]
            out.append((em, w, r["n"], r["verdict"], f"{r['score_finite']:.3g}", f"{r['score_power']:.3g}",
                        f"F K={b['F']['K']}: {b['F']['loo']:.3g}", f"P K={b['P']['K']}, p={b['P']['theta']:.4f}: {b['P']['loo']:.3g}",
                        f"Q K={b['Q']['K']}, q={b['Q']['theta']:.3f}: {b['Q']['loo']:.3g}", f"L K={b['L']['K']}, j={b['L']['j']}: {b['L']['loo']:.3g}",
                        "—" if r['decisive_eps'] is None else f"{r['decisive_eps']:.4f}"))
    open(f"{T}/p2_real.md", "w").write(md(out, ["error model", "ε_max", "rows", "verdict", "LOO finite (min F,Q,L)", "LOO power (P)", "F", "P", "Q", "L", "ε* (F vs P ≥ 1e-5)"]))
    rows = []
    for em in ("R", "C", "S"):
        j = load_json(f"{R}/p2/real_{em}.json")
        if not j:
            continue
        for w, r in j.items():
            for f, d in r["pred"].items():
                rows.append((em, w, f, f"{d['3.02']:.4f}", f"{d['3.01']:.4f}", f"{d['3.0']:.4f}", f"{r['best'][f]['loo']:.3g}"))
    open(f"{T}/p2_pred.md", "w").write(md(rows, ["error model", "ε_max", "family", "Δ(3.02)", "Δ(3.01)", "Δ(3)", "its LOO"]))
    conf = []
    for p in sorted(glob.glob(f"{R}/p2/planted_*_C.json"), key=lambda s: float(os.path.basename(s).split("_")[1])):
        j = json.load(open(p))
        for T_, c in j["confusion"].items():
            conf.append((j["window"], T_, c["truth_class"], c["finite"], c["power"], c["undecided"], f"{c['rate']:.2f}"))
    open(f"{T}/p2_planted.md", "w").write(md(conf, ["ε_max", "truth family", "its class", "→ finite", "→ power", "→ undecided", "identified"]))


if __name__ == "__main__":
    import sys
    Dc = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0431231
    g_table(Dc)
    planted_tab("planted_g", "p1_planted_g", 6.0)
    planted_tab("planted_g", "p1_planted_g_z5", 5.0)
    planted_tab("planted_delta", "p1_planted_delta", 6.0)
    planted_tab("planted_delta", "p1_planted_delta_z5", 5.0)
    for f in glob.glob(f"{R}/p1/real_g*.json"):
        real_tab(f, "p1_" + os.path.basename(f)[:-5])
    for f in glob.glob(f"{R}/p1/real_delta*.json"):
        real_tab(f, "p1_" + os.path.basename(f)[:-5], key="decide")
    p2_tables()
    print("tables in", T, sorted(os.listdir(T)))
