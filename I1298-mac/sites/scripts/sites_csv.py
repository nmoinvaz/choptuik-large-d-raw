"""sites_csv.py <sites dir> <out.csv> <checkout>: one row per pair of site_run.sh runs (arm 0: gmpy2, arm 1:
MPMATH_NOGMPY=1) with each arm's exit status and user time (/usr/bin/time -l), whether compare_sites.py found the pair
identical (<tag>.cmp), and how the files arm 1 wrote compare with the committed ones, timings masked: "name=" equal,
"name!" different (a path in a log, or a committed output older than its inputs), "name+" not committed. A file the
run rewrote byte for byte is not listed."""
import csv
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from compare_sites import committed, files, mask, text  # noqa: E402

d, out, root = sys.argv[1:4]


def user(err):
    m = re.search(r"([\d.]+) real\s+([\d.]+) user", err or "")
    return m.group(2) if m else ""


rows = []
for cmp in sorted(glob.glob(os.path.join(d, "*.cmp"))):
    tag = os.path.basename(cmp)[:-4]
    b0, b1 = os.path.join(d, f"{tag}_0"), os.path.join(d, f"{tag}_1")
    if not os.path.exists(b0 + ".rc"):
        continue
    t = dict(line.split(" ", 1) for line in text(b0 + ".time").splitlines() if line.startswith(("cwd ", "cmd ")))
    last = text(cmp).strip().splitlines()[-1]
    written = []
    paths, status = files(d, f"{tag}_1")
    for rel in sorted(paths):
        name = os.path.basename(rel)
        if status[rel] == "new":
            written.append(name + "+")
            continue
        same = mask(text(paths[rel])).splitlines() == mask(committed(root, rel)).splitlines()
        written.append(name + ("=" if same else "!"))
    rows.append(dict(tag=tag, cwd=t.get("cwd", ""), command=t.get("cmd", ""), backend_0=text(b0 + ".backend").strip(),
                     backend_1=text(b1 + ".backend").strip(), exit_0=text(b0 + ".rc").strip(), exit_1=text(b1 + ".rc").strip(),
                     user_s_0=user(text(b0 + ".err")), user_s_1=user(text(b1 + ".err")),
                     identical="yes" if last.endswith("IDENTICAL") else "no", written_vs_committed=" ".join(written)))
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
for r in rows:
    print(f"{r['tag']:34s} exit {r['exit_0']:>2s} / {r['exit_1']:>2s}  user {r['user_s_0']:>8s} / {r['user_s_1']:>8s}  "
          f"identical {r['identical']:3s}  {r['written_vs_committed']}")
