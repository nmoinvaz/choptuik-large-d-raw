#!/usr/bin/env python3
"""Time per point of the below250 pilots at 4 threads on mm5, from the jobs' own logs (stage_watch.py's scan), and the
power-law prediction made from the first two for the later pilots.

    python3 -I timing_below250.py RAW OUT.txt

RAW holds I1177-mm5/D259.89943950473935 (the pilot recipe's reference), P1 (I1177-mm5/below250/D245.6366177558899) and the
later pilots' folders that have finished (a job with no "kstar rc 0" is left out). The prediction is total ~ D^p with p from
the reference and P1 totals: an extrapolation of two points, not a fit, written before P2 ran. The stage ratios of P1 to the
reference spread over 0.75 to 0.84, which is the spread to expect in a stage's time at another D. P1 and the reference ran
alone on the machine; P2 and P3 ran beside each other from P3's start (P2's jump, gate and h13 stages ran before it), so
their times carry contention that the reference and P1 do not."""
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
JOBS = [(259.89943950473935, "I1177-mm5/D259.89943950473935", "ref"), (245.6366177558899, "I1177-mm5/below250/D245.6366177558899", "P1"),
        (228.13125, "I1177-mm5/below250/D228.13125", "P2"), (216.13125, "I1177-mm5/below250/D216.13125", "P3")]
lines, tot, st = [], {}, {}
done = []
for D, j, tag in JOBS:
    for key, text, _ in sw.scan(f"{RAW}/{j}", dt.datetime.now(dt.timezone.utc), 1e9, False):
        m = re.match(r"(\w+) rc 0 after (\d+) s", text)
        if key.startswith("END ") and m:
            st.setdefault(D, {})[m.group(1)] = int(m.group(2))
    if len(st.get(D, {})) == 5:  # jump, gate_rls, rls13, tail, kstar
        done.append((D, tag))
        tot[D] = sum(st[D].values())
names = list(st[JOBS[0][0]])
lines.append("| stage | " + " | ".join(f"{t} D {D:.4f} (s)" for D, t in done) + " |")
lines.append("|---|" + "---|" * len(done))
for n in names:
    lines.append(f"| {n} | " + " | ".join(str(st[D][n]) for D, _ in done) + " |")
lines.append("| total | " + " | ".join(f"{tot[D]} ({tot[D] / 60:.1f} min)" for D, _ in done) + " |")
lines.append("| total / previous column | | " + " | ".join(f"{tot[done[i][0]] / tot[done[i - 1][0]]:.2f}" for i in range(1, len(done))) + " |")
(D0, _), (D1, _) = done[0], done[1]
p = math.log(tot[D1] / tot[D0]) / math.log(D1 / D0)
lines.append(f"\ntotal ~ D^p, p = {p:.2f} from the reference and P1 totals")
for D, tag in done[2:]:
    t = tot[D1] * (D / D1) ** p
    lines.append(f"{tag} D {D}: predicted total {t:.0f} s = {t / 60:.0f} min (4 threads, alone); measured {tot[D]} s = {tot[D] / 60:.0f} min, "
                 f"{tot[D] / t:.2f} x the prediction")
for D, tag in [(d, t) for d, _, t in JOBS if d not in tot and d < D1]:
    t = tot[D1] * (D / D1) ** p
    lines.append(f"{tag} D {D}: predicted total {t:.0f} s = {t / 60:.0f} min (4 threads, alone); not finished")
open(OUT, "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
