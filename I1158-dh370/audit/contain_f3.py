#!/usr/bin/env python3
"""For stored logs, the step 5 logs of F3 whose lines (times masked) are contained in the stored log, and the share of
the stored log's lines they cover. usage: contain_f3.py REPO F3DIR file..."""
import os, re, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO, F3 = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(REPO, "solver", "proof"))
import audit_run as A, step5_compare as sc
def lines(p, skip_first=False):
    return [A.HDR.sub("fixed_point_M.py, sha256 H", A.TIM2.sub("Ts", x)) for x in sc.norm_text(p, skip_first) if not A.WRAP.match(x)]
steps = {os.path.basename(p)[:-4]: lines(p, True) for p in glob.glob(os.path.join(F3, "step_logs", "*.log"))}
for f in sys.argv[3:]:
    st = lines(os.path.join(REPO, "solver", "proof", f))
    ss = set(st)
    best = []
    for k, v in steps.items():
        if len(v) == 0: continue
        inn = sum(1 for x in v if x in ss)
        if inn == len(v):
            best.append((k, len(v)))
    covered = set()
    for k, n in best:
        covered |= set(steps[k])
    share = sum(1 for x in st if x in covered) / max(len(st), 1)
    print(f"{f}\t{len(st)} lines\tcontains F3 logs of: {', '.join(k for k, n in best if n > 1) or '-'}\tcovered {share:.2f}")
