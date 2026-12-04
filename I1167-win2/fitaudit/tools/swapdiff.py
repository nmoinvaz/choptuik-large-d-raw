"""swapdiff.py OUTDIR: for each job with a __swap twin, how the script's own printed numbers move when its float64 fits are replaced by the
double-double solutions (rounded to float64): the lines that differ, the number pairs, the largest relative change, an example."""
import math, os, re, sys

out = sys.argv[1]
num = re.compile(r"[-+]?\d+\.?\d*(?:[eE][-+]?\d+)?")
skip = re.compile(r"\d+(?:\.\d+)? ?s\]|\(\d+(?:\.\d+)? s\)|\bin \d+(?:\.\d+)? s|seconds|elapsed|\bsec\b|wall|time[: ]", re.I)
rows = []
for fn in sorted(os.listdir(out)):
    if not fn.endswith("__swap.out"):
        continue
    base = fn[:-len("__swap.out")]
    pa, pb = os.path.join(out, base + ".out"), os.path.join(out, fn)
    if not os.path.exists(pa):
        continue
    A = open(pa, encoding="utf-8", errors="replace").read().splitlines()
    B = open(pb, encoding="utf-8", errors="replace").read().splitlines()
    n = min(len(A), len(B))
    diffl = 0
    worst = 0.0
    ex = ""
    structural = abs(len(A) - len(B))
    npairs = 0
    for a, b in zip(A[:n], B[:n]):
        if a == b:
            continue
        ta, tb = num.findall(a), num.findall(b)
        if len(ta) != len(tb):
            structural += 1
            continue
        stripped_a, stripped_b = num.sub("#", a), num.sub("#", b)
        if stripped_a != stripped_b:
            structural += 1
            continue
        line_worst = 0.0
        for x, y in zip(ta, tb):
            if x == y:
                continue
            try:
                fx, fy = float(x), float(y)
            except ValueError:
                continue
            npairs += 1
            r = abs(fx - fy) / max(abs(fx), abs(fy), 1e-300)
            if skip.search(a):
                continue
            line_worst = max(line_worst, r)
        if line_worst > 0:
            diffl += 1
            if line_worst > worst:
                worst, ex = line_worst, a.strip()[:110] + "  =>  " + b.strip()[:110]
    rows.append((base, len(A), diffl, npairs, worst, structural, ex))
print(f"{'job':26s} lines  differ  structural  largest relative change in a printed number")
for r in sorted(rows, key=lambda r: -r[4]):
    print(f"{r[0]:26s} {r[1]:5d}  {r[2]:5d}  {r[5]:5d}       {r[4]:9.2e}   {r[6]}")
