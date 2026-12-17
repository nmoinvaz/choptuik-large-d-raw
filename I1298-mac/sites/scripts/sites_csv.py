"""sites_csv.py <sites dir> <out.csv>: one row per pair of site_run.sh runs (arm 0: gmpy2, arm 1: MPMATH_NOGMPY=1) with
each arm's exit status and user time (/usr/bin/time -l), whether compare_sites.py found the pair identical, and the files
the runs wrote that differ from the committed ones (a log with a path or a timing in it, for example)."""
import csv
import glob
import os
import re
import sys

d, out = sys.argv[1:3]


def read(p):
    return open(p, encoding="utf-8", errors="replace").read() if os.path.exists(p) else ""


def user(err):
    m = re.search(r"([\d.]+) real\s+([\d.]+) user", err)
    return m.group(2) if m else ""


rows = []
for cmp in sorted(glob.glob(os.path.join(d, "*.cmp"))):
    tag = os.path.basename(cmp)[:-4]
    b0, b1 = os.path.join(d, f"{tag}_0"), os.path.join(d, f"{tag}_1")
    if not os.path.exists(b0 + ".rc"):
        continue
    t = dict(line.split(" ", 1) for line in read(b0 + ".time").splitlines() if line.startswith(("cwd ", "cmd ")))
    last = read(cmp).strip().splitlines()[-1]
    differs = sorted({line.split(" ", 1)[1] for b in (b0, b1) for line in read(b + ".files.txt").splitlines()
                      if line.startswith(("differs ", "new "))})
    rows.append(dict(tag=tag, cwd=t.get("cwd", ""), command=t.get("cmd", ""), backend_0=read(b0 + ".backend").strip(),
                     backend_1=read(b1 + ".backend").strip(), exit_0=read(b0 + ".rc").strip(), exit_1=read(b1 + ".rc").strip(),
                     user_s_0=user(read(b0 + ".err")), user_s_1=user(read(b1 + ".err")),
                     identical="yes" if last.endswith("IDENTICAL") else "no",
                     written_not_as_committed=";".join(os.path.basename(x) for x in differs)))
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
for r in rows:
    print(f"{r['tag']:34s} exit {r['exit_0']:>2s} / {r['exit_1']:>2s}  user {r['user_s_0']:>8s} / {r['user_s_1']:>8s}  "
          f"identical {r['identical']}")
