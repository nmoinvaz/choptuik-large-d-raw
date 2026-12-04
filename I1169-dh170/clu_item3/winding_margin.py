"""How far the stored winding counts are from changing, against the size of a change of arg det.

    python3 -I winding_margin.py RAW_DIR [--eps=E] [--json=OUT]

Scans every modecount_results.jsonl (boxes: winding_g, winding_g_int, max_step, points, resolved) and
modecount_circles.jsonl (circles: winding, max_step, points) under RAW_DIR. A count is the sum of the wrapped phase steps
of g over a closed contour divided by 2 pi, every step at most tol = pi/4 for a resolved contour. A change e of arg det at
each sample moves a step by at most 2e, so a step reaches the wrap at +-pi only if 2e >= pi - max_step, and the sum moves by
at most N 2e / (2 pi) for N samples. Printed: how many records, the largest max_step and the least pi - max_step, the
largest |winding - round(winding)| and N, then for e (default: 5e-10, a rounding bound written in the README) the largest
N 2e / (2 pi), which must stay below the least distance of a stored winding from the half-integer where a count would
read differently, 0.5 - max |winding - round(winding)|.
"""
import json
import math
import os
import sys


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opts = dict(a[2:].split("=", 1) if "=" in a else (a[2:], "1") for a in sys.argv[1:] if a.startswith("--"))
    eps = float(opts.get("eps", 5e-10))
    rows = []
    for d, _, fs in os.walk(args[0]):
        for f in fs:
            if not f.startswith(("modecount_results", "modecount_circles")) or not f.endswith(".jsonl"):
                continue
            p = os.path.join(d, f)
            for line in open(p):
                try:
                    r = json.loads(line)
                except ValueError:
                    continue
                if "boxes" in r:
                    for name, b in r["boxes"].items():
                        if "winding_g" in b and b.get("resolved"):
                            rows.append(dict(file=p, what=f"box {name}", w=b["winding_g"], n=b["points"], step=b["max_step"]))
                elif "winding" in r and "max_step" in r:
                    rows.append(dict(file=p, what="circle", w=r["winding"], n=r["points"], step=r["max_step"]))
    if not rows:
        sys.exit("no records")
    dist = [abs(r["w"] - round(r["w"])) for r in rows]
    worst = max(range(len(rows)), key=lambda i: dist[i])
    nmax = max(r["n"] for r in rows)
    smax = max(r["step"] for r in rows)
    out = dict(records=len(rows), files=len({r["file"] for r in rows}), max_step=smax, least_margin_to_wrap=math.pi - smax,
               max_dist_from_integer=dist[worst], at=dict(rows[worst], dist=dist[worst]), max_points=nmax, eps=eps,
               max_shift_of_sum=nmax * 2 * eps / (2 * math.pi), room=0.5 - dist[worst])
    print(f"{out['records']} resolved boxes and circles in {out['files']} files; largest g step {smax:.4f} rad "
          f"(pi - that: {out['least_margin_to_wrap']:.4f}); largest |winding - integer| {dist[worst]:.3e} "
          f"({rows[worst]['what']} of {rows[worst]['file']}); most samples {nmax}")
    print(f"for e = {eps:.1e}: a step moves by at most {2 * eps:.1e} (wrap needs {out['least_margin_to_wrap']:.3f}), the sum "
          f"by at most {out['max_shift_of_sum']:.1e} of a turn (room {out['room']:.3f})")
    if "json" in opts:
        json.dump(out, open(opts["json"], "w"), indent=1)
    sys.exit(0 if 2 * eps < out["least_margin_to_wrap"] and out["max_shift_of_sum"] < out["room"] else 1)


main()
