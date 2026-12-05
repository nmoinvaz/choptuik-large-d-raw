#!/usr/bin/env python3
"""Time per point of the below250 pilots at 4 threads on mm5, from the jobs' own logs (stage_watch.py's scan), and the
power-law prediction of the next pilots' times.

    python3 -I timing_below250.py RAW OUT.txt

RAW holds I1177-mm5/D259.89943950473935 (the pilot recipe's reference) and I1177-mm5/below250/D245.6366177558899 (P1).
The prediction is total ~ D^p with p from those two totals: an extrapolation of two points, not a fit. The stage ratios of
P1 to the reference spread over 0.75 to 0.84, which is the spread to expect in a stage's time at another D."""
import datetime as dt
import importlib.util
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("stage_watch", f"{HERE}/stage_watch.py")
sw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sw)
RAW, OUT = sys.argv[1], sys.argv[2]
JOBS = [(259.89943950473935, "I1177-mm5/D259.89943950473935"), (245.6366177558899, "I1177-mm5/below250/D245.6366177558899")]
lines, tot = [], {}
st = {}
for D, j in JOBS:
    for key, text, _ in sw.scan(f"{RAW}/{j}", dt.datetime.now(dt.timezone.utc), 1e9, False):
        m = re.match(r"(\w+) rc 0 after (\d+) s", text)
        if key.startswith("END ") and m:
            st.setdefault(D, {})[m.group(1)] = int(m.group(2))
    tot[D] = sum(st[D].values())
names = list(st[JOBS[0][0]])
lines.append("| stage | D 259.8994 (s) | D 245.6366 (s) | ratio |")
lines.append("|---|---|---|---|")
for n in names:
    a, b = st[JOBS[0][0]][n], st[JOBS[1][0]][n]
    lines.append(f"| {n} | {a} | {b} | {b / a:.2f} |")
a, b = tot[JOBS[0][0]], tot[JOBS[1][0]]
lines.append(f"| total | {a} ({a / 60:.1f} min) | {b} ({b / 60:.1f} min) | {b / a:.2f} |")
p = math.log(b / a) / math.log(JOBS[1][0] / JOBS[0][0])
lines.append(f"\ntotal ~ D^p, p = {p:.2f} from the two totals")
for D in (228.13125, 216.13125):
    t = b * (D / JOBS[1][0]) ** p
    lines.append(f"predicted total at D {D}, 4 threads, alone on the machine: {t:.0f} s = {t / 60:.0f} min")
open(OUT, "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
