#!/usr/bin/env python3
"""The readings of #1040's hypotheses from step_timing_check.py logs (the check of 733c7da8 or the revised one).

    python3 analyze_1040.py LOG [LOG ...]

Per log: each timed call (kind, the storage of the call before it, wall, process CPU where the log has it, the four
entries, wall less entries); then
  H1: the dense calls' second entry C_d in wall seconds and in CPU seconds (C_d cpu / wall), and their spread
      (largest over smallest, less 1);
  H2: each call's mean parallelism P = cpu / wall, the ratio of the dense and block calls' medians, which biases the
      old check's carry C_b = C_cpu / P_b at a fixed speed, and the old check's block closure per call (old logs only);
  H3: wall less entries of the dense calls after a dense call and after a block call (old logs), and the release lines
      and check 7 (revised logs);
  the pairs' R_b / C_d (R_b the block call's wall less its entries, C_d the dense call of the same rep).
"""
import re
import sys

import numpy as np

CALL = re.compile(r"^\s+(rep (\d+) (block|dense)|warm-up (block|dense)|release dense (\d)): wall\s+([\d.]+) s"
                  r"(?:, cpu\s+([\d.]+) s)?; entries \(residual, Jacobian, factorization, solve\) ([\d.]+) ([\d.]+) "
                  r"([\d.]+) ([\d.]+); wall - entries ([-\d.]+) s(?:; (\w+) LU freed before in ([\d.]+) (m?s))?", re.M)


def spread(v):
    return max(v) / min(v) - 1


def main():
    for path in sys.argv[1:]:
        text = open(path).read()
        calls = []
        prev = None
        for m in CALL.finditer(text):
            label = m[1]
            kind = m[3] or m[4] or "dense"
            e = [float(m[i]) for i in range(8, 12)]
            q = dict(label=label, rep=int(m[2]) if m[2] else None, kind=kind, prev=m[13] or prev, wall=float(m[6]),
                     cpu=float(m[7]) if m[7] else None, e=e, R=float(m[12]), rel=(float(m[14]) * (1e-3 if m[15] == "ms" else 1)) if m[14] else None)
            calls.append(q)
            prev = kind
        print(f"== {path}: {len(calls)} calls")
        print(f"{'call':18s} {'after':6s} {'wall s':>8s} {'cpu s':>7s} {'P':>5s} {'res':>7s} {'jac':>7s} {'fact':>7s} "
              f"{'solve':>7s} {'wall-e':>7s} {'freed s':>7s}")
        for q in calls:
            P = q["cpu"] / q["wall"] if q["cpu"] else None
            print(f"{q['label']:18s} {str(q['prev']):6s} {q['wall']:8.3f} "
                  + (f"{q['cpu']:7.2f} {P:5.2f} " if P else f"{'':7s} {'':5s} ")
                  + " ".join(f"{v:7.4f}" for v in q["e"]) + f" {q['R']:7.4f}"
                  + (f" {q['rel']:7.4f}" if q["rel"] is not None else ""))
        den = [q for q in calls if q["rep"] is not None and q["kind"] == "dense"]
        blk = [q for q in calls if q["rep"] is not None and q["kind"] == "block"]
        cd = [q["e"][1] for q in den]
        print(f"H1: dense C_d wall s {', '.join(f'{v:.3f}' for v in cd)}; spread {spread(cd):+.1%}")
        if all(q["cpu"] for q in den):
            cc = [q["e"][1] * q["cpu"] / q["wall"] for q in den]
            print(f"H1: dense C_d CPU s {', '.join(f'{v:.3f}' for v in cc)}; spread {spread(cc):+.1%}")
            pb = [q["cpu"] / q["wall"] for q in blk]
            pd = [q["cpu"] / q["wall"] for q in den]
            print(f"H2: P block {', '.join(f'{v:.2f}' for v in pb)} (median {np.median(pb):.2f}); P dense "
                  f"{', '.join(f'{v:.2f}' for v in pd)} (median {np.median(pd):.2f})")
            print(f"H2: the carry's bias at a fixed speed, median P_d / median P_b - 1: "
                  f"{np.median(pd) / np.median(pb) - 1:+.1%}")
            c_cpu = float(np.median(cc))
            for b in blk:
                clo = (sum(b["e"]) + c_cpu * b["wall"] / b["cpu"] - b["wall"]) / b["wall"]
                print(f"old check 2, rep {b['rep']}: block closure {clo:+.1%}")
        after = {k: [q["R"] for q in den if q["prev"] == k] for k in ("dense", "block")}
        for k, v in after.items():
            if v:
                print(f"H3: dense calls after a {k} call: wall - entries {', '.join(f'{x:.4f}' for x in v)} s "
                      f"(median {np.median(v):.4f})")
        rels = {k: [q["rel"] for q in calls if q["rel"] is not None and q["prev"] == k] for k in ("dense", "block")}
        for k, v in rels.items():
            if v:
                print(f"H3: release of a {k} LU before a timed call: {', '.join(f'{x * 1e3:.3f}' for x in v)} ms")
        pr = [b["R"] / next(q for q in den if q["rep"] == b["rep"])["e"][1] - 1 for b in blk]
        print(f"pairs: R_b / C_d - 1 per rep {', '.join(f'{v:+.1%}' for v in pr)}; median {np.median(pr):+.1%}; "
              f"sums {sum(b['R'] for b in blk) / sum(cd) - 1:+.1%}")
        for line in re.findall(r"^(?:\d\. .*|repeatability:.*|information:.*|step_timing_check:.*)$", text, re.M):
            print("  " + line[:200])


if __name__ == "__main__":
    main()
