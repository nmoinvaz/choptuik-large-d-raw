# mkrtcsv.py OUT.csv : rtshoot's logs listed in rt/rows.txt (D, log, grade) as the RT table that fourth_solution_low.py reads.
# Each row is the log's last stage line; kc and ks are rtshoot's defaults (80).
import csv
import re
import sys

out = []
for line in open("rt/rows.txt"):
    D, log, grade = line.rstrip("\n").split(" ", 2)
    text = open(log).read().splitlines()
    stage = [t for t in text if t.startswith("stage ")][-1]
    m = re.match(r"stage (\S+) (done|NOT done): D (\S+) M (\d+), (\d+) left out, \|F\| (\S+); Delta (\S+); constraint (\S+),", stage)
    cut, done, d, M, left, F, Delta, constraint = m.groups()
    assert float(d) == float(D), (log, d, D)
    seconds = [t for t in text[:text.index(stage)] if " weak of " in t][-1].rsplit("; ", 1)[1].split()[0]
    out.append(dict(D=D, M=M, Delta=Delta, constraint=constraint, seconds=seconds, kc=80, ks=80, grade=grade, cut=cut,
                    stage=done, left=left, F=F.rstrip(";")))
with open(sys.argv[1], "w") as f:
    w = csv.DictWriter(f, list(out[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(out)
print(f"{len(out)} rows to {sys.argv[1]}")
