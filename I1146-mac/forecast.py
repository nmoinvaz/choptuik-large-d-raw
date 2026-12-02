"""Forecast of the stop rule at the far points without a completed h17 (#1146): the h17 fall that the patch-error model
predicts against rule (b)'s threshold, and the cost of the stages a stop would drop, in units of the far point's h15
outer 0 target evaluation (measured at D 10000 and 20000, where h19-h23 ran with no step). A forecast, not a verdict.
Usage: python3 forecast.py ROOT far_shifts.csv   (ROOT as in stop_rule.py)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from node_model import load, choices  # noqa: E402
from stop_rule import stage_times, lsq_ratio, completed  # noqa: E402
from release_shifts import read_chain  # noqa: E402

CH = {10000: ["I1098-dh170/ladder/D10000/tail_a"], 20000: ["I1098-mm5/ladder/D20000/tail", "I1098-mm5/ladder/D20000/tail_nk"],
      32000: ["I1098-dh610/ladder/D32000/tail"], 50000: ["I1098-mm5/ladder/D50000/tail"],
      100000: ["I1098-win2/ladder/D100000/tail"]}


def h15_target(root, fs):
    import re
    T = re.compile(r"^    h15 outer 0: target \|F\| \S+, harmonic-\d+ step \S+ \((\d+) s\)")
    for f in fs:
        for line in open(os.path.join(root, f, "rls.log")):
            m = T.match(line)
            if m:
                return int(m.group(1))
    return None


def main(root, csvp):
    t = load(csvp)
    print("1. Cost of a no-step stage over the far point's h15 outer 0 target evaluation (measured)")
    ratio = {}
    for D in (10000, 20000):
        dur, tg = stage_times(root, CH[D])
        h = h15_target(root, CH[D])
        c = {n: dur.get(n, tg.get(n)) for n in (19, 21, 23)}
        ratio[D] = {n: c[n] / h for n in c}
        print(f"  D {D}: h15 outer 0 {h} s; " + ", ".join(f"h{n} {c[n]} s ({ratio[D][n]:.2f})" for n in c))
    span = {k: (sum(min(ratio[D][n] for D in ratio) for n in range(k, 24, 2)),
                sum(max(ratio[D][n] for D in ratio) for n in range(k, 24, 2))) for k in (19, 21)}
    print(f"  stages dropped by a stop after h17 (h19-h23): {span[19][0]:.2f} to {span[19][1]:.2f} h15 targets; "
          f"after h19 (h21-h23): {span[21][0]:.2f} to {span[21][1]:.2f}")
    refs = {D: completed(read_chain(root, D, 48, CH[D])) for D in (10000, 20000)}
    rho_ref = {D: lsq_ratio(refs[D], 15, 17) for D in refs}
    thr = max(rho_ref.values())
    print(f"\n2. Rule (b) at h17 with D 10000 and 20000 as references: the h17 fall must be <= {thr:.4e} "
          f"(h17/h15 at D 10000 {rho_ref[10000]:.4e}, D 20000 {rho_ref[20000]:.4e})")
    for D in (32000, 50000, 100000):
        p15 = choices(t, 48, 15, (10000, 20000), D)
        p17 = choices(t, 48, 17, (10000, 20000), D)
        falls = [p17[k] / p15[k] for k in p15]
        meas = ""
        if (D, 48, 15) in t and t[(D, 48, 15)]["outcome"] in ("released", "floor"):
            s15 = float(t[(D, 48, 15)]["shift"])
            mf = [p17[k] / s15 for k in p17]
            meas = f"; over the measured h15 shift {s15:+.3e}: {min(mf):.4e} to {max(mf):.4e}"
        h = h15_target(root, CH[D])
        hrs = (f"h15 outer 0 {h} s: stop after h17 saves {span[19][0] * h / 3600:.1f} to {span[19][1] * h / 3600:.1f} h, "
               f"after h19 {span[21][0] * h / 3600:.1f} to {span[21][1] * h / 3600:.1f} h") if h else "h15 not run yet"
        print(f"  D {D}: model fall h17/h15 {min(falls):.4e} to {max(falls):.4e}{meas}; {hrs}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
