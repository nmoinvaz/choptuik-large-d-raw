"""compare_all.py: the reruns of #1167's part B against the stored numbers. Run from the folder that holds css/, near_amp/, pade/ (the evidence copy)."""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "D:/choptuik-i1167"


def walk(a, b, path, out):
    if isinstance(a, dict):
        for k in a:
            if k in b:
                walk(a[k], b[k], f"{path}/{k}", out)
    elif isinstance(a, list):
        for i, (x, y) in enumerate(zip(a, b)):
            walk(x, y, f"{path}[{i}]", out)
    elif isinstance(a, float) and a != b:
        out.append((abs(a - b) / max(abs(a), abs(b), 1e-300), path, a, b))


print("== css_fit_k1.json: the new file against the stored one (entries that move by more than 1e-9)")
new = json.load(open(os.path.join(HERE, "css", "css_fit_k1_new.json")))
old = json.loads(subprocess.run(["git", "-C", REPO, "show", "origin/main:solver/matter/data/css_fit_k1.json"], capture_output=True, text=True).stdout)
o = []
walk(new, old, "", o)
for r, p, a, b in sorted(o, reverse=True):
    if r > 1e-9:
        print(f"  {p}: stored {b:.4e} -> new {a:.4e}  (relative {r:.1e})")
print(f"  {len(o)} floats differ in all; the largest of the rest: {max([r for r, *_ in o if r <= 1e-9] or [0]):.1e}")

print("== near_amp: new JSONs against the stored ones, and the quoted entries of check_numbers.near_amp()")
for stored, tag in (("near_amp_planted", "planted"), ("near_amp", "real"), ("near_amp_posthoc", "posthoc")):
    A = json.loads(subprocess.run(["git", "-C", REPO, "show", f"origin/main:hp/data/{stored}.json"], capture_output=True, text=True).stdout)
    B = json.load(open(os.path.join(HERE, "near_amp", f"new_{tag}.json")))
    out = []
    walk(B, A, "", out)
    print(f"  {stored}.json: {len(out)} floats differ, largest relative {max([r for r, *_ in out] or [0]):.1e}")
ph = json.load(open(os.path.join(HERE, "near_amp", "new_posthoc.json")))
phs = json.loads(subprocess.run(["git", "-C", REPO, "show", "origin/main:hp/data/near_amp_posthoc.json"], capture_output=True, text=True).stdout)
for nm, d in (("stored (float64)", phs), ("new (double-double)", ph)):
    o_ = d["offset"]["1e-05"]
    ks = sorted(o_, key=float)
    print(f"  offset 1e-5, {nm}: a2 {o_[ks[0]]['a2']:.3g} to {o_[ks[-1]]['a2']:.3g}, a3 {o_[ks[0]]['a3']:.3g} to {o_[ks[-1]]['a3']:.3g}")

print("== pade_twin_peak peak stage: the second table and the summary lines, quoted / old code on win2 / new code on win2")
quoted = {  # PADE_FAR_END.md, 'The smallest peak density' table
    ("0.99", "23"): ("2.654", "4.411–4.413", "2.460–2.461", "0.925", "1.662–1.663", "1.54"),
    ("0.99", "31"): ("2.667", "4.810–4.843", "2.467", "0.929", "1.804–1.816", "1.69"),
    ("1.0", "23"): ("2.698–2.699", "4.088–4.089", "2.529", "0.923", "1.515", "1.40"),
    ("1.0", "31"): ("2.711", "4.392–4.404", "2.537–2.538", "0.928", "1.620–1.625", "1.51"),
    ("1.01", "23"): ("2.763", "3.830–3.831", "2.647", "0.922", "1.386–1.387", "1.28"),
    ("1.01", "31"): ("2.776", "4.023–4.045", "2.658", "0.926", "1.449–1.457", "1.35")}


def rng(lo, hi):
    a, b = f"{lo:.3f}", f"{hi:.3f}"
    return a if a == b else f"{a}–{b}"


def table(tag):
    d = json.load(open(os.path.join(HERE, "pade", tag, "peak_plants.json")))
    rows, gaps, chis, p0, rho31 = {}, [], [], [], []
    for wf, nd in d["nodes"].items():
        for n in ("23", "31"):
            own = nd["own"][n]["P_own"]
            c2, aj, ar = (nd["twins"][k][n] for k in ("chord2", "arcjump", "arc"))
            rows[(wf, n)] = (rng(c2["P_lo"], c2["P_hi"]), rng(aj["P_lo"], aj["P_hi"]), rng(ar["P_lo"], ar["P_hi"]), f"{c2['P_lo'] / own:.3f}",
                             rng(aj["P_lo"] / c2["P_hi"], aj["P_hi"] / c2["P_lo"]), f"{aj['P_hi'] / own:.2f}")
            p0.append(c2["P_lo"] / own)
            if n == "31":
                rho31 += [aj["P_lo"] / c2["P_hi"], aj["P_hi"] / c2["P_lo"]]
        for key in ("twins", "twins_ctx"):
            for rec in nd[key].values():
                for r in rec.values():
                    gaps.append(r["P_hi"] / r["P_lo"] - 1)
                    chis.append(r["chi_check"])
    return rows, f"P_gap {min(gaps):.2e} to {max(gaps):.2e}; P0 {min(p0):.3f} to {max(p0):.3f}; rho(n 31) {min(rho31):.2f} to {max(rho31):.2f}; chi at 250 digits at most {max(chis):.9f}"


(old_rows, old_sum), (new_rows, new_sum) = table("old"), table("new")
cols = ("chord2", "arcjump", "arc", "chord2/own", "rho", "arcjump/chord2's own")
for k, q in quoted.items():
    for i, c in enumerate(cols[:5]):
        flag = "" if q[i] == old_rows[k][i] == new_rows[k][i] else "   <--"
        if flag:
            print(f"  wf {k[0]} n {k[1]} {c}: quoted {q[i]}, old {old_rows[k][i]}, new {new_rows[k][i]}{flag}")
print("  old:", old_sum)
print("  new:", new_sum)
print("  quoted: P_gap 3.4e-5 to 6.8e-3, P0 0.922-0.929, rho(n 31) 1.45-1.82, chi at most 0.999999999")
