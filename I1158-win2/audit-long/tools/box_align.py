#!/usr/bin/env python3
"""box_align.py: the progress lines of the box logs (`  ray t .. h .. steps N  state radius .. [derivative radius ..|V0 radius .. W radius .. V(X) radius ..]`)
matched by (leg, step count) instead of by line number, stored file against each run's: how many lines match, and for each printed
quantity how many are equal to the printed digits and the largest relative difference. Writes checks/box_align.txt."""
import os
import re
import sys

L = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = "D:/choptuik-i1158w/solver/proof/logs/"
LINE = re.compile(r"^\s+(ray|arc|real) t ([\d.]+) h ([\d.e+-]+) steps (\d+)\s+(.*?)(?:\s+\[\d+ s\])?\s*$")
KV = re.compile(r"([A-Za-z0-9()]+(?: \(box\))?(?: radius)?) ?radius ([\d.e+-]+)|([A-Za-z0-9()]+ radius) ([\d.e+-]+)")
NUMS = re.compile(r"([A-Za-z][A-Za-z0-9() ]*?) ([\d.]+e[+-]\d+|[\d.]+)(?=\s|$)")
RUNS = [("main flint", L + "/new/"), ("old 4d24b2c6", L + "/old_4d24b2c6/new/"), ("main la=numpy", L + "/la_numpy_main/new/")]
FILES = [("A_M_box_M5_1e-12a", "w_A_M_box_M5_1e-12a"), ("A_M_box_M5_1e-12b", "w_A_M_box_M5_1e-12b"), ("A_M_box_M5_3e-11", "w_A_M_box_M5_3e-11"),
         ("A_M2_box_M5_1e-10_mut_w0", "w_A_M2_box_M5_1e-10_mut_w0"), ("A_M2_box_M5_1e-10_mut_chart", "w_A_M2_box_M5_1e-10_mut_chart")]


def parse(path):
    d = {}
    for l in open(path, encoding="utf-8").read().splitlines():
        m = LINE.match(l)
        if not m:
            continue
        rest = m.group(5)
        vals = {"t": float(m.group(2)), "h": float(m.group(3))}
        for nm in re.finditer(r"([A-Za-z0-9()]+(?: \(box\))?) radius ([\d.e+-]+)", rest):
            vals[nm.group(1) + " radius"] = float(nm.group(2))
        d[(m.group(1), int(m.group(4)))] = vals
    return d


def rel(a, b):
    return 0.0 if a == b else abs(a - b) / max(abs(a), abs(b))


out = []
for f, u in FILES:
    st = parse(S + f + ".log")
    out.append(f"{f}: stored has {len(st)} progress lines (legs {sorted({k[0] for k in st})})")
    for lab, root in RUNS:
        nw = parse(root + u + "/logs__" + f + ".log")
        common = [k for k in st if k in nw]
        line = f"   {lab:14s} {len(common)}/{len(st)} matched (new log {len(nw)} lines);"
        for q in sorted({q for k in common for q in st[k]}):
            r = [rel(st[k][q], nw[k][q]) for k in common if q in st[k] and q in nw[k]]
            if r:
                line += f" {q}: {sum(1 for v in r if v == 0)}/{len(r)} equal, max {max(r):.2g};"
        out.append(line)
txt = "\n".join(out)
os.makedirs(L + "/checks", exist_ok=True)
open(L + "/checks/box_align.txt", "w", encoding="utf-8", newline="\n").write(txt + "\n")
print(txt)

# la=numpy at main against the old code on the matched progress lines (every printed quantity)
out2 = ["", "main la=numpy against 4d24b2c6 (progress lines matched by leg and step; every printed quantity):"]
for f, u in FILES:
    a = parse(RUNS[2][1] + u + "/logs__" + f + ".log")
    b = parse(RUNS[1][1] + u + "/logs__" + f + ".log")
    common = [k for k in a if k in b]
    bad = [(k, q) for k in common for q in a[k] if q in b[k] and a[k][q] != b[k][q]]
    out2.append(f"   {f}: {len(common)} matched lines (la=numpy {len(a)}, old {len(b)}), quantities that differ: {len(bad)}"
                + (f", first {bad[0]}" if bad else ""))
t2 = "\n".join(out2)
open(L + "/checks/box_align.txt", "a", encoding="utf-8", newline="\n").write(t2 + "\n")
print(t2)
