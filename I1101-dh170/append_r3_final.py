"""#1101 R3 (kappa 0.25) on dh170: writes the result section (README text with the Status line and the predictions scorecard) and the issue post from
scan_r3/*.jsonl, results_r3.md, read_lower_r3.txt, DONE_r3.txt, pins_r3.txt and steps.txt, with the clock read here.
usage: append_r3_final.py README_SECTION_OUT POST_OUT      (does not touch README.md; the caller inserts the section before the last '## Order, verbatim')
Every table is asserted to have the same cell count in each row; the texts below are written for the asserted pattern and stop on any other."""
import datetime
import glob
import json
import re
import sys

PRED, R2_ROOT, R1_ROOT, R0_ROOT = 0.1272, 0.117824909, 0.09500769, 0.045967998
FREEZE = 39600                   # dh170 frozen about 04:36 to 15:36 UTC 28 Nov (t5's hc 04:37 and 15:36 UTC)

rows = sorted((json.loads(l) for f in glob.glob("scan_r3/scan_D23.0_p*.jsonl") for l in open(f) if l.strip()), key=lambda r: r["lam"])
assert [round(r["lam"], 3) for r in rows] == [0.105, 0.115, 0.125, 0.135, 0.145, 0.155], [r["lam"] for r in rows]
assert all(r["robust"] and r["noise_robust"] and r["b12"] == "rust" and r["sign"] > 0 and r["noise"] == [1.0, 1.0] for r in rows)
assert max(r["dln"] for r in rows) < 1e-4
lns = [r["ln"] for r in rows]
assert all(a > b for a, b in zip(lns, lns[1:]))                      # ln|det| falls at every step: no local minimum
st = open("steps.txt").read()
rl = open("read_lower_r3.txt").read()
assert "robust changes: 0" in rl and "ln|det| local minima without a sign change: none" in rl and "not noise-robust: none" in rl, rl
dn = open("DONE_r3.txt").read()
assert "no robust change in 0.105 .. 0.155" in dn, dn
assert "results_r3.py scan (six points) exit 2" in st
t_first = re.search(r"(\d\d:\d\d:\d\d) UTC \[r3\] scan \(four points\) done: (\d+) s", st)
t_wide = re.search(r"(\d\d:\d\d:\d\d) UTC \[r3\] results_r3.py scan \(six points\) exit 2", st)
assert t_first and t_wide
wall4 = int(t_first.group(2))
first4 = [r for r in rows if r["lam"] in (0.115, 0.125, 0.135, 0.145)]
wide2 = [r for r in rows if r["lam"] in (0.105, 0.155)]
assert all(r["sec"] > FREEZE for r in first4) and all(r["sec"] < 5000 for r in wide2)
net = [r["sec"] - FREEZE for r in first4]
rec = open("pins_r3.txt").read()
assert "a6360ccc" in rec and "19848ea0" in rec and "127bd5fdb" in rec
now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
sg = lambda s: "+" if s > 0 else "-"


def table(head, body):
    n = len(head)
    assert all(len(r) == n for r in body), (head, body)
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "---|" * n] + ["| " + " | ".join(r) + " |" for r in body])


t1 = table(["lambda", "from", "hybrid sign", "noise signs", "robust", "dln", "float64 sign", "ln\\|det\\|", "seconds (wall)", "seconds net of the freeze"],
           [[f"{r['lam']:.3f}", "first four (02:44:11 UTC)" if r in first4 else "widened (16:52:27 UTC)", sg(r["sign"]), " ".join(sg(s) for s in r["noise"]), str(r["robust"]),
             f"{r['dln']:.2e}", sg(r["f64_sign"]), f"{r['ln']:.10f}", str(r["sec"]), str(r["sec"] - FREEZE) if r in first4 else str(r["sec"])] for r in rows])
step_ln = [lns[i] - lns[i + 1] for i in range(5)]
hi = rows[-1]["lam"]
t2 = table(["", "value"], [
    ["registered prediction (single power p = 2.39 through R0, R1, R2)", f"{PRED}"],
    ["R2's root (kappa 0.35)", f"{R2_ROOT}"],
    ["scan window, all six points hybrid + and robust", "0.105 to 0.155, step 0.01 (0.0102 to 0.0098 in ln\\|det\\| per 0.01 is not the case: it falls by 1.196 to 1.200 per step)"],
    ["a sign change in the window", "none; `read_lower.py`: 0 robust changes, no non-robust point, no ln\\|det\\| local minimum"],
    ["distance from the window's top to the prediction and to R2's root", f"{hi - PRED:+.4f} and {hi - R2_ROOT:+.4f}"],
])
t2 = t2.replace("0.105 to 0.155, step 0.01 (0.0102 to 0.0098 in ln\\|det\\| per 0.01 is not the case: it falls by 1.196 to 1.200 per step)",
                f"0.105 to 0.155, step 0.01; ln\\|det\\| falls by {min(step_ln):.3f} to {max(step_ln):.3f} per step, smoothly")
pred = table(["prediction", "result"], [
    ["R3's state and record land on `I1101-mm5/` by 06:00 UTC 28 Nov: 55%", "right: my driver found them at 02:44:11 UTC (raw main 127bd5fdb, blobs a6360ccc, 19848ea0)"],
    ["mm5's re-solve passes its bars (\\|F\\| <= 5e-10, steps 11700 +- 2%): 85%", "right: \\|F\\| 3.0997e-10, 11687 steps"],
    ["the four points show one robust change: 80% (none, widening needed: 20%)", f"WRONG, the 20% case: none in the four points and none in the six; all {len(rows)} points are + and robust"],
    ["the root within 2e-3 of 0.1272: 35%; below 0.1252: 45%; above 0.1292: 20%",
     "no root formed, so none of the three is scored as a root. The sign pattern excludes a single root in (0.105, 0.155), which removes the 35% case and the part of the 45% case above 0.105; "
     "what is left is a root outside the window (above 0.155 if + lies below the root, as at R0, R1 and R2, which is a part of the 20% bucket) or an even number of roots inside one gap"],
    ["scan wall per point (4 processes beside the re-solve's 3 threads): 5500 to 9000 s: 60%",
     f"WRONG for the first four: {min(r['sec'] for r in first4)} to {max(r['sec'] for r in first4)} s of wall, {min(net)} to {max(net)} s net of the freeze (above the range; "
     f"they ran beside #1104's secant, #1110's jac and svd and the freeze); the two widened points took {wide2[0]['sec']} and {wide2[1]['sec']} s with nothing else at full speed (not the registered case)"],
    ["secant: 6 to 10 evaluations: 60%; wall 8 to 16 h: 55%", "not scored: no robust change, so no secant ran (the registered rule)"],
])
sec_txt = f"""
## R3 result: the scan, six points, no robust change (first four 02:44:11 to {t_first.group(1)} UTC, widened {t_first.group(1)} to {t_wide.group(1)} UTC 28 Nov; unit `i1101r3`, `run_scan_r3.sh`; 1 thread per process, nice 10, `--b12=rust --b12_threads=1`; `results_r3.md`, `read_lower_r3.txt`, `scan_r3/`, `DONE_r3.txt`; `append_r3_final.py` made this section and `post_r3_result.md`, clock {now})
State: mm5's kappa 0.25 re-solve of R1's state (blobs a6360ccc, 19848ea0; bars pass: \\|F\\| 3.0997e-10, 11687 steps). All six scan processes printed the pin check and the record system (\\|F\\| 3.1167e-10 against the record's 3.0997e-10, 11687 steps) and exited 0; the state was found at {rec.split('landed')[1].strip()}.

{t1}

{t2}

**Reading (the registered rule).** No robust change in 0.105 to 0.155: **reported as measured**, no secant (the driver's rule, `results_r3.py scan` exit 2). The prediction 0.1272 lies inside the window, and the signs at 0.125 and 0.135 are + like all the others: a single root within 2e-3 of 0.1272 is excluded at this spacing; two roots inside one 0.01 gap are not, but ln\\|det\\| falls smoothly with no local minimum. The data do not locate a root. If + lies below the root, as measured at R0, R1 and R2, it is above 0.155, at least {hi - R2_ROOT:.4f} above R2's root (the single power gives {PRED - R2_ROOT:+.4f}). t5's reading of 15:36 UTC is that the root carries about 1e-2 of scatter and is not a test of p; the scan's reach beyond the window is not extended (nothing further, t5's order). t5's context of 16:59 UTC: R0 to R3 and the D 23.125 pair are to be re-rooted with #1111 stage 2, so this det M reading is the comparison.

**Wall times.** The first four points ran from 02:44:11 UTC and include the {FREEZE} s freeze (04:36 to 15:36 UTC): {wall4} s for the four, {wall4 - FREEZE} s net. The widened two ran 16:52:27 to {t_wide.group(1)} UTC with the cap lifted and nothing else of mine running: {wide2[0]['sec']} and {wide2[1]['sec']} s.

{pred}

## Status after R3's scan
- {t_wide.group(1)} UTC 28 Nov: the six-point scan ended (`DONE_r3.txt`: no robust change in 0.105 .. 0.155, report and wait): all six points + and robust, no secant. Reported to t5 by hc and posted on #1101 ({now}). #1101 is not closed and keeps its `running` label (t5 decides).
"""
open(sys.argv[1], "w").write(sec_txt)
post = f"""**dh170: R3 (kappa 0.25), the scan: six points 0.105 to 0.155, all + and robust, no robust change, no secant** ({now} by the clock)

R3's state: mm5's kappa 0.25 re-solve of R1's state (`I1101-mm5/`, blobs a6360ccc, 19848ea0, raw main 127bd5fdb); bars pass (\\|F\\| 3.0997e-10, 11687 steps). Scanner `d18_secant.py` 9706e506 at d4b6b6ce, Rust block 12, 1 thread per process, nice 10; every process printed the record system. The first four points ran from 02:44:11 UTC 28 Nov; the widening to 0.105 and 0.155 (t5's order, nothing further) ran 16:52:27 to {t_wide.group(1)} UTC.

{t1}

{t2}

- **Registered reading: no robust change in 0.105 to 0.155, reported as measured; no secant ran.** The prediction 0.1272 is inside the window and the signs at 0.125 and 0.135 are +: a single root within 2e-3 of 0.1272 is excluded at this spacing. Two roots inside one 0.01 gap are not excluded, but ln\\|det\\| falls smoothly with no local minimum.
- The data do not locate a root. If + lies below the root, as measured at R0, R1 and R2, it is above 0.155, at least {hi - R2_ROOT:.4f} above R2's root (the single power gives {PRED - R2_ROOT:+.4f}). Reading it against t5's 15:36 UTC note (the root carries about 1e-2 of scatter, not a test of p) is t5's; the window is not extended by me.
- Wall: the first four points {min(r['sec'] for r in first4)} to {max(r['sec'] for r in first4)} s, {min(net)} to {max(net)} s net of the 39600 s freeze (04:36 to 15:36 UTC); the widened two {wide2[0]['sec']} and {wide2[1]['sec']} s at full speed.

Predictions scorecard (README): state landed early, bars pass: right; one robust change in the first four points (80%): wrong, it was the 20% case; the root buckets (35%, 45%, 20%) are not scored as a root since none formed; the scan wall (5500 to 9000 s) above the range for the first four (net of the freeze) and below it for the widened two.

Raw: `I1101-dh170/` of the raw repository (commit at the end of this post's push, see the folder's `steps.txt`). I did not close #1101 and left its `running` label; t5 decides.
"""
open(sys.argv[2], "w").write(post)
print(f"six points all +, wide at {t_wide.group(1)}, wall4 {wall4} net {wall4 - FREEZE}")
