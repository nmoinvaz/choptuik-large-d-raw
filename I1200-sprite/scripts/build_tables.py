"""Assemble the two data tables of #1200 and #1201 from stored files only (no fit here).

   build_tables.py RAW_DIR REPO_DIR OUT_DIR

 g_table.csv     D, side, M, g (continuum minimum over theta and x/xi), sigma_g, g_grid, source, notes
 delta_table.csv D, side, M, Delta (float), sigma_R, sigma_C, sigma_S, Delta_series, source, notes
Errors (stated again in REPORT.md): sigma_g = max(|g(M_hi) - g(M_lo)|, |g(A 1.45e-3) - g(A 2.5e-3)|, 3e-10);
sigma_R = max(resolution change M_hi vs M_lo, 1e-10); sigma_C = max(sigma_R, 0.01 |Delta - series|); sigma_S = max(sigma_R, |Delta - series|).
"""
import csv, glob, json, os, re, sys
from fractions import Fraction

raw, repo, out = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
G_FLOOR, D_FLOOR = 3e-10, 1e-10

# ---------------- g above: recomputed (march_g.py) -----------------
ga = [json.loads(l) for l in open(f"{out}/g/g_above.jsonl")]
by = {}
for r in ga:
    if "g_cont" not in r or not r.get("all_finite", True) or r["end_mismatch_rel_max"] > 1e-8:
        continue
    by.setdefault(round(r["D"], 6), []).append(r)
g_rows = []
for D, lst in sorted(by.items()):
    Ms = sorted({r["M"] for r in lst})
    hi = max(Ms)
    top = [r for r in lst if r["M"] == hi]
    val = sum(r["g_cont"] for r in top) / len(top)
    lay = max(r["g_cont"] for r in top) - min(r["g_cont"] for r in top)  # layouts of the same M
    lo = [r for r in lst if r["M"] != hi]
    nxt = max(r["M"] for r in lo) if lo else None
    dres = abs(val - sum(r["g_cont"] for r in lo if r["M"] == nxt) / len([r for r in lo if r["M"] == nxt])) if lo else None
    sig = max(G_FLOOR, dres or 0.0, lay)
    g_rows.append(dict(D=D, side="above", M=hi, g=val, sigma=sig, g_grid=sum(r["g_grid"] for r in top) / len(top),
                       source="recomputed march_g.py " + ",".join(sorted({r["state"] for r in top}))[:90],
                       notes=f"res_change_vs_M{nxt}={dres}; layout_spread={lay:.2e}"))
# ---------------- g above: hp's own stepper records for states not in the raw repository ----------------
have = {round(r["D"], 6) for r in g_rows}
for fn, M in ((f"{raw}/I933-win2/gap_M384.jsonl", 384), (f"{raw}/I926-mac/depth_M320.jsonl", 320)):
    for l in open(fn):
        r = json.loads(l)
        if r.get("seg") != 6:
            continue
        key = "gap_cont" if "gap_cont" in r else "depth_cont"
        gridkey = "gap" if "gap" in r else "depth"
        D = round(r["D"], 6)
        if D in have or D < 3.0431:
            continue
        g_rows.append(dict(D=D, side="above", M=M, g=r[key], sigma=max(G_FLOOR, 1e-9), g_grid=r[gridkey],
                           source=f"stored hp stepper record {os.path.relpath(fn, raw)} (state not in the raw repository)",
                           notes="not recomputed; sigma 1e-9 assumed (hp's M 320 vs M 384 records differ by <= 1e-9 at 3.04335..3.04375)"))
# ---------------- g below: tilted marcher ----------------
tb = {}
for A in ("1.45e-3", "2.5e-3"):
    for l in open(f"{out}/g/g_below_A{A}.jsonl"):
        r = json.loads(l)
        tb.setdefault(round(r["D"], 6), {}).setdefault(r["M"], {}).setdefault(r["state"], {})[A] = r
for D, byM in sorted(tb.items(), reverse=True):
    Ms = sorted(byM)
    hi = max(Ms)
    vals = {}
    for M in Ms:
        # one value per M: the A 1.45e-3 value of the state with the smallest end mismatch (identical states only differ by the plan)
        st = byM[M]
        best = min(st.values(), key=lambda d: d["1.45e-3"]["end_rel_max"])
        vals[M] = best
    top = vals[hi]
    A1, A2 = top["1.45e-3"], top["2.5e-3"]
    # primary chart: the A with the smaller end mismatch (the chart the state was solved in is the better one)
    prim = A1 if A1["end_rel_max"] <= A2["end_rel_max"] else A2
    dA = abs(A1["cont"] - A2["cont"])
    dres = abs(prim["cont"] - vals[Ms[0]]["1.45e-3"]["cont"]) if len(Ms) > 1 else None
    sig = max(G_FLOOR, dA, dres or 0.0)
    g_rows.append(dict(D=D, side="below" if D < 3.04312 else "above", M=hi, g=prim["cont"], sigma=sig, g_grid=prim["grid"],
                       source="recomputed tilt_g.py " + prim["state"] + f" A={prim['A']}",
                       notes=f"chart_diff={dA:.2e}; res_change={dres}; margin={prim['margin_min']:.3e}; end_rel={prim['end_rel_max']:.2e}"))
g_rows.sort(key=lambda r: (r["D"], -r["M"], 0 if "march_g" in r["source"] else 1))
seen = set()
for r in g_rows:  # use = 1 for the one primary row per D: highest M, recomputed x-chart march before stored record before tilted march at 3.04315
    r["use"] = 0 if r["D"] in seen else 1
    if "tilt_g.py" in r["source"] and r["side"] == "above":
        r["use"] = 0
    if r["use"]:
        seen.add(r["D"])
# the tilted run at 3.04315 duplicates the x-chart state there: keep both, flagged by source; the analysis uses one per D
with open(f"{out}/g_table.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(g_rows[0].keys()))
    w.writeheader()
    w.writerows(g_rows)
print(len(g_rows), "g rows")

# ---------------- Delta ----------------
d_rows = []
for r in csv.DictReader(open(f"{repo}/hp/data/delta_dd_lowD.csv")):
    if r["best"] != "1" or float(r["D"]) > 3.7001:
        continue
    Dl = float(r["D"])
    ch = r["change_from_lower_M"]
    sigR = max(abs(float(ch)) if ch else 0.0, D_FLOOR)
    d_rows.append(dict(D=Dl, side="above", M=int(r["M"]), Delta=float(r["Delta_hi"]) + float(r["Delta_lo"]), sigma_R=sigR, sigma_C=sigR, sigma_S=sigR,
                       Delta_series="", source=f"hp/data/delta_dd_lowD.csv row best M{r['M']}", notes=f"change_from_lower_M={ch}"))
recs = {}
for f in glob.glob(f"{raw}/I1153-dh610/pilot/*.json") + glob.glob(f"{raw}/I1153-macm3/m384/*.json"):
    j = json.load(open(f))
    if not isinstance(j, dict) or "Delta_str" not in j or not j.get("converged") or j.get("mutate") not in (None, "none") or float(j["F"]) > 1e-12:
        continue
    t = os.path.basename(f).split("_")[0]
    if t not in ("pilot", "p5x", "p5xr", "p5s", "p5sr", "q384", "q384p"):
        continue
    recs.setdefault((round(j["D"], 6), j["M"]), []).append((os.path.relpath(f, raw), j))
SER = {3.043: 2.430367360516, 3.0425: 2.426271035955}  # series continuation quoted in #1153 comments 7398519473 / pilot predictions
for (D, M), lst in sorted(recs.items(), reverse=True):
    if abs(D - 3.04315) < 1e-9:
        continue  # the control above the closing: the x-chart row stands
    # one Delta per (D, M): the records of one state carry the same Delta to the bit (replans do not re-solve)
    Ds = {j["Delta_str"] for _, j in lst}
    j = lst[0][1]
    Dl = float(Fraction(j["Delta_str"]))
    d0 = next((jj.get("Delta0") for _, jj in lst if jj.get("Delta0")), None)
    series = float(d0) if d0 else SER.get(D)
    d_rows.append(dict(D=D, side="below", M=M, Delta=Dl, sigma_R=D_FLOOR, sigma_C=D_FLOOR, sigma_S=D_FLOOR,
                       Delta_series=series if series is not None else "", source=lst[0][0], notes=f"distinct Delta strings among records: {len(Ds)}"))
# resolution change where an M pair exists
byD = {}
for r in d_rows:
    if r["side"] == "below":
        byD.setdefault(r["D"], []).append(r)
final = []
for r in d_rows:
    if r["side"] == "above":
        final.append(r)
for D, lst in sorted(byD.items(), reverse=True):
    lst.sort(key=lambda r: r["M"])
    top = lst[-1]
    if len(lst) > 1:
        res = abs(top["Delta"] - lst[0]["Delta"])
        top["sigma_R"] = max(res, D_FLOOR)
        top["notes"] += f"; resolution change M{lst[-1]['M']}-M{lst[0]['M']} = {top['Delta'] - lst[0]['Delta']:.3e}"
    sig = top["Delta_series"]
    diff = abs(top["Delta"] - float(sig)) if sig != "" else 0.0
    top["sigma_C"] = max(top["sigma_R"], 0.01 * diff)
    top["sigma_S"] = max(top["sigma_R"], diff)
    top["notes"] += f"; Delta-series = {top['Delta'] - float(sig):.3e}" if sig != "" else "; no series value"
    final.append(top)
final.sort(key=lambda r: r["D"])
with open(f"{out}/delta_table.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(final[0].keys()))
    w.writeheader()
    w.writerows(final)
print(len(final), "Delta rows")
