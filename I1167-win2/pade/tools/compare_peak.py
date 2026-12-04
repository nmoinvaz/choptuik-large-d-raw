"""compare_peak.py A.json B.json [TABLE.json]: every number of two peak_plants.json files (the largest relative difference per field), and the
note's second table and summary lines from TABLE.json (default A)."""
import json
import sys

A, B = (json.load(open(p)) for p in sys.argv[1:3])
T = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else A


def walk(a, b, path, out):
    if isinstance(a, dict):
        for k in a:
            walk(a[k], b[k], path + "/" + k, out)
    elif isinstance(a, list):
        for i, (x, y) in enumerate(zip(a, b)):
            walk(x, y, f"{path}[{i}]", out)
    elif isinstance(a, float):
        out.append((abs(a - b) / max(abs(a), abs(b), 1e-300), path, a, b))


out = []
walk(A["nodes"], B["nodes"], "", out)
out.sort(reverse=True)
n_diff = sum(1 for r in out if r[0] > 0)
print(f"{len(out)} floats, {n_diff} differ; the largest relative differences:")
for r, p, a, b in out[:6]:
    print(f"  {r:.2e}  {p}: {a!r} vs {b!r}")
key = [r for r in out if r[0] > 0 and any(k in r[1] for k in ("P_lo", "P_hi", "tau_ipm", "gap", "chi"))]
print(f"  among P_lo, P_hi, tau_ipm, gap and chi: {len(key)} differ, largest {key[0][0]:.2e} at {key[0][1]}" if key else "  P_lo, P_hi, tau_ipm, gap and chi: identical")


def rng(lo, hi):
    a, b = f"{lo:.3f}", f"{hi:.3f}"
    return a if a == b else f"{a}–{b}"


rows, gaps, chis, p0, rho31 = [], [], [], [], []
for wf, nd in T["nodes"].items():
    for n in ("23", "31"):
        own = nd["own"][n]["P_own"]
        c2, aj, ar = (nd["twins"][k][n] for k in ("chord2", "arcjump", "arc"))
        rows.append(f"| {float(wf):.2f} | {n} | {own:.3f} | {rng(c2['P_lo'], c2['P_hi'])} | {rng(aj['P_lo'], aj['P_hi'])} | {rng(ar['P_lo'], ar['P_hi'])} | "
                    f"{c2['P_lo'] / own:.3f} | {rng(aj['P_lo'] / c2['P_hi'], aj['P_hi'] / c2['P_lo'])} | {aj['P_hi'] / own:.2f} |")
        p0.append(c2["P_lo"] / own)
        if n == "31":
            rho31 += [aj["P_lo"] / c2["P_hi"], aj["P_hi"] / c2["P_lo"]]
    for k in ("twins", "twins_ctx"):
        for rec in nd[k].values():
            for r in rec.values():
                gaps.append((r["P_hi"] / r["P_lo"] - 1, k, wf, r.get("thr")))
                chis.append(r["chi_check"])
print("\n".join(rows))
print(f"P_gap {min(gaps)[0]:.2e} {min(gaps)[1:]} to {max(gaps)[0]:.2e} {max(gaps)[1:]}; P0 {min(p0):.3f} to {max(p0):.3f}; rho(n 31) {min(rho31):.3f} to {max(rho31):.3f}; "
      f"chi at 250 digits at most {max(chis):.9f}")
