#!/usr/bin/env python3
"""#1203 step 1: every figure the desk reconciliation of gamma(3.044375) quotes, read from the stored records.

    python3 -I step1_check.py RAWCLONE REV CSV [--mutate=fourout | --mutate=shiftgamma | --mutate=scanflip]

RAWCLONE is a clone of choptuik-large-d-raw (blob-filtered is fine: the files are read with `git cat-file -p REV:path`), REV the
commit to read (the folder's README gives the one used), CSV the code repo's hp/data/gamma_tau_lowD.csv. Exit 0 when every
check holds, 1 otherwise.
--mutate=fourout   feeds the outward determinant's four-rate record (I1083-dh370/four_out.jsonl) where the matched one belongs:
                   the one-line check must fail.
--mutate=shiftgamma  adds 1e-9 to the M' 160 gamma before the 1/lambda check: that check must fail.
--mutate=scanflip  flips the sign of the scan point at lam 5.1, just under #1072's lam: the scan checks must fail."""
import csv
import json
import subprocess
import sys

RAW, REV, CSV = sys.argv[1:4]
mut = next((a[9:] for a in sys.argv[4:] if a.startswith("--mutate=")), None)
bad = []


def rd(path):
    return subprocess.run(["git", "-C", RAW, "cat-file", "-p", f"{REV}:{path}"], check=True, capture_output=True, text=True).stdout


def jl(path):
    return [json.loads(x) for x in rd(path).splitlines() if x.strip()]


def check(name, ok, text):
    print(f"{'ok  ' if ok else 'FAIL'} {name}: {text}")
    if not ok:
        bad.append(name)


# 1. the table's three rows: gamma = 1/lambda, and the table's F is the outward plan's
rows = list(csv.DictReader(open(CSV, encoding="utf-8")))
for r in rows:
    g = float(r["gamma"]) + (1e-9 if mut == "shiftgamma" and r["Mp"] == "160" else 0.0)
    check(f"csv M' {r['Mp']} gamma = 1/lam", abs(g - 1 / float(r["lam"])) < 1e-15, f"gamma {g!r} lam {r['lam']} 1/lam {1 / float(r['lam'])!r}")

# 2. the matched determinant at the four rates of #1078 (7120204793): one line, sign -1; the outward one is not
fn = "I1083-dh370/four_out.jsonl" if mut == "fourout" else "I1083-dh370/four.jsonl"
f4 = [x for x in jl(fn) if x["kind"] == "four"]
f1 = [x["sign"] * 2.718281828459045 ** (x["ln"] - f4[0]["ln"]) for x in f4]
line = max(abs((f1[i] - f1[0]) - (f1[3] - f1[0]) * (f4[i]["lam"] - f4[0]["lam"]) / (f4[3]["lam"] - f4[0]["lam"])) for i in range(4)) / max(abs(v) for v in f1)
check("D_m four rates on one line", line < 1e-6 and all(x["sign"] == -1 for x in f4),
      f"signs {[int(x['sign']) for x in f4]}, residual {line:.2e} (bar 1e-6), pivot ratio {min(x['pmin'] / x['pmax'] for x in f4):.2e} (bar 1e-20)")
fo = [x for x in jl("I1083-dh370/four_out.jsonl") if x["kind"] == "four"]
check("D_out four rates NOT on one line (the unmatched one is noise)", [int(x["sign"]) for x in fo] == [1, 1, -1, 1],
      f"signs {[int(x['sign']) for x in fo]}, ln|det| {[round(x['ln'], 3) for x in fo]}, pivot ratio {fo[0]['pmin'] / fo[0]['pmax']:.1e} (bar 1e-20)")

# 3. where D_out is resolved (D 3.15), the roots of D_m and D_out and #1072's agree
rt = {x["which"]: x for x in jl("I1083-dh370/root_D3.15_h0.001.jsonl") if x["kind"] == "root"}
g72 = [x for x in jl("I1072-dh370/gamma_D3.15.jsonl") if x["M"] == 96][0]["gamma"]
check("D 3.15 roots", abs(rt["m"]["gamma"] - g72) < 1e-12 and abs(rt["out"]["gamma"] - g72) < 1e-12,
      f"gamma D_m {rt['m']['gamma']!r}, D_out {rt['out']['gamma']!r}, #1072 {g72!r}: differences {rt['m']['gamma'] - g72:+.1e}, {rt['out']['gamma'] - g72:+.1e}")

# 4. the roots at D 3.044375: the matched ones, and #1072's
m96 = [x for x in jl("I1078-win2/4_root_m96_6.25_6.50.jsonl") if x["kind"] == "verdict"][0]
m128 = [x for x in jl("I1078-win2/root_m128.jsonl") if x["kind"] == "verdict"][0]
m160 = [x for x in jl("I1078-dh370/m160_root/root_M160.jsonl") if x["kind"] == "root"][0]
h001 = [x for x in jl("I1078-win2/root_m96_h0.001.jsonl") if x["kind"] == "verdict"][0]
u = {x["M"]: x for x in jl("I1072-dh370/gamma_D3.0444.jsonl")}
tab = {int(r["Mp"]): float(r["gamma"]) for r in rows}
scan = sorted((x["lam"], x["sign"], x["ratio"]) for x in jl("I1078-win2/scan_m96.jsonl") if x["kind"] == "det")
if mut == "scanflip":  # one grid point under #1072's lam gets the other sign: the check must see D_m change there
    scan = [(l, -sg if l == 5.1 else sg, r) for l, sg, r in scan]
flips = [(a[0], b[0]) for a, b in zip(scan, scan[1:]) if a[1] != b[1]]
lam72 = u[128]["lam"]
nb = [[x for x in scan if x[0] <= lam72][-1], [x for x in scan if x[0] >= lam72][0]]
check("D_m scan at M' 96: one sign change, pivot ratios resolved", len(scan) == 37 and len(flips) == 1 and min(x[2] for x in scan) > 1e-20 and flips[0][0] < m96["lam"] < flips[0][1],
      f"{len(scan)} points lam {scan[0][0]} to {scan[-1][0]}, change {flips}, smallest pivot ratio {min(x[2] for x in scan):.2e}")
check("D_m has no sign change at #1072's lam", nb[0][1] == nb[1][1] == -1, f"D_m at lam {[x[0] for x in nb]} signs {[int(x[1]) for x in nb]}; #1072's lam {lam72:.6f}")
check("matched roots = the table", all(abs(tab[M] - x["gamma"]) < 1e-15 for M, x in ((96, m96), (128, m128), (160, m160))), "M' 96, 128, 160")
check("one sign change each", m96["n_signchanges"] == m128["n_signchanges"] == m160["n_signchanges"] == 1, f"{m96['n_signchanges']}, {m128['n_signchanges']}, {m160['n_signchanges']}")
check("hmax 0.001 root = hmax 0.05 root at M' 96", h001["lam"] == m96["lam"], f"{h001['lam']!r} and {m96['lam']!r}")
print(f"     matched gamma: M' 96 {m96['gamma']!r}, 128 {m128['gamma']!r} ({m128['gamma'] - m96['gamma']:+.3e}), 160 {m160['gamma']!r} ({m160['gamma'] - m128['gamma']:+.3e})")
print(f"     #1072 (unmatched): M' 96 {u[96]['gamma']!r}, 128 {u[128]['gamma']!r}; its lam {u[128]['lam']!r} lies where D_m = -1 (four, above)")
print(f"     difference matched M' 160 minus #1072 M' 128: {m160['gamma'] - u[128]['gamma']:+.5f}")

# 5. the residual of the matched plan against win2's own criterion 1 ("|F| <= 1e-27 on both plans", #1078 comment 2026-11-24 17:40)
print("     |F| of the two plans (bar 1e-27 on both, win2's criterion 1; the table gate reads F_out):")
for M, x in ((96, m96), (128, m128), (160, m160)):
    print(f"       M' {M}: F_out {x['F_out']:.3e}, F_m {x['F_m']:.3e} ({x['F_m'] / 1e-27:.1f} x the bar)")
print(f"     F_m within the bar: {'yes' if all(x['F_m'] <= 1e-27 for x in (m96, m128, m160)) else 'NO (a miss of the stated criterion; reported, not a check of this script)'}")
sys.exit(1 if bad else 0)
