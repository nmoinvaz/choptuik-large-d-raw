import json, glob, os
for d in ("boxNW4", "boxS0", "boxS1"):
    for f in sorted(glob.glob(d + "/*.acc")):
        acc = [json.loads(l) for l in open(f) if l.strip()]
        h = [r for r in acc if r["jump"] > 0]
        new = [r for r in h if r["dist"] > 0.5 * r["jump"] + 1e-3]
        print(d, os.path.basename(f), "accepted", len(acc), "hinted", len(h),
              "max_dist %.4f" % max((r["dist"] for r in acc), default=0),
              "max_jump %.4f" % max((r["jump"] for r in acc), default=0), "only_new_rule", len(new),
              [(r["A"], r["wf"], round(r["dist"], 4), round(0.5 * r["jump"] + 1e-3, 4)) for r in new])
