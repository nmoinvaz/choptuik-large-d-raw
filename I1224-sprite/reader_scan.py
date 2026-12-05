#!/usr/bin/env python3
"""Scan every tracked .py for readers of the D-keyed tables of hp/data: which tables it names, how it parses D.
python3 reader_scan.py ROOT > readers.csv"""
import subprocess, sys, os, re, csv, json
root = sys.argv[1]
files = subprocess.run(["git", "-C", root, "ls-files", "-z", "--", "*.py"], capture_output=True, text=True).stdout.split("\0")
files = [f for f in files if f]
# D-keyed csv tables of hp/data (first line has a D column)
tabs = []
for f in sorted(os.listdir(os.path.join(root, "hp", "data"))):
    if f.endswith(".csv"):
        h = open(os.path.join(root, "hp", "data", f), errors="replace").readline().strip().split(",")
        if "D" in h or "D_str" in h: tabs.append(f)
TAB = re.compile(r"\b(" + "|".join(re.escape(t[:-4]) for t in tabs) + r")(\.csv)?\b")
DELTA_TABS = {"delta_all", "delta_qd", "delta_series", "delta_replaced", "ladder_fit_band", "delta_dd", "delta_dd_lowD", "delta_kf21",
              "delta_pinned_qd", "delta_fits", "delta_err_terms", "delta_published_compare"}
HELP = re.compile(r"\b(dd_fits_mp|load_points|export_delta_all|track_c|freezing_cut|err_classes|delta_rows)\b")
FLOAT_D = re.compile(r"""float\(\s*[\w\.\[\]"']*?\[\s*f?["'](?:D|D_str|D_to|Db)["']\s*\]\s*\)|float\(\s*\w+\.get\(\s*["']D["']|round\(\s*float\(\s*\w+\[\s*["']D["']""")
FLOAT_POS = re.compile(r"""float\(\s*\w+\[0\]\s*\)|float\(\s*c\[0\]|round\(float\(\s*\w+\[0\]""")
EXACT_D = re.compile(r"""mpf\(\s*\w+\[\s*["'](?:D|D_str)["']\s*\]|Decimal\(\s*\w+\[\s*["']D|Fraction\(.*\[\s*["']D|arb\(\s*\w+\[\s*["']D|DX\(|exact_d""")
out = []
for f in files:
    try: t = open(os.path.join(root, f), encoding="utf-8", errors="replace").read()
    except OSError: continue
    names = sorted({m.group(1) for m in TAB.finditer(t)})
    if not names and not HELP.search(t): continue
    L = t.splitlines()
    fl = [i + 1 for i, l in enumerate(L) if FLOAT_D.search(l) or (names and FLOAT_POS.search(l) and re.search(r"delta_|csv", t))]
    ex = [i + 1 for i, l in enumerate(L) if EXACT_D.search(l)]
    out.append(dict(file=f, tables=" ".join(names), delta_tables=" ".join(n for n in names if n in DELTA_TABS), n_float_D=len(fl), float_lines=" ".join(map(str, fl[:12])),
                    n_exact_D=len(ex), exact_lines=" ".join(map(str, ex[:8])), helpers=" ".join(sorted({m.group(1) for m in HELP.finditer(t)}))))
w = csv.DictWriter(sys.stdout, fieldnames=list(out[0]))
w.writeheader(); w.writerows(out)
