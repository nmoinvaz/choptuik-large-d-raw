"""#1104 second run on dh170: writes the result section (README text with the Status line and the predictions scorecard) and the issue post from
l1kc127k050dh170d23125.jsonl, DONE_resolve.txt, resolve.log, scan_050/*.jsonl, secant_050.jsonl, secant_070.jsonl, scan_070/*.jsonl,
results_1104_read.md and steps.txt, with the clock read here.
usage: append_1104_final.py README_SECTION_OUT POST_OUT      (does not touch README.md; the caller inserts the section before '## Order, verbatim')
Every table is asserted to have the same cell count in each row; the texts below are written for the asserted pattern and stop on any other."""
import datetime
import glob
import json
import re
import sys

D0 = 0.04904                     # delta(23.0) = R1 root - R0 root (#1101): 0.09500769 - 0.045967998
FREEZE = 39600                   # dh170 frozen by t5's order, about 04:36 to 15:36 UTC 28 Nov (hc 04:37 and 15:36 UTC)
T_SCAN = 3143                    # placeholder overwritten below from the records


def jl(path):
    return [json.loads(l) for l in open(path) if l.strip()]


rec = jl("l1kc127k050dh170d23125.jsonl")[-1]
assert rec["kappa"] == 0.5 and rec["steps"] == 5853 and rec["F"] <= 5e-10 and abs(rec["steps"] - 5855) <= 0.02 * 5855
rs = open("DONE_resolve.txt").read()
assert rs.startswith("PASS")
st = open("steps.txt").read()
m = re.search(r"\[resolve\] re-solve exit 0, wall (\d+) s .*?Maximum resident set size \(kbytes\): (\d+)", st)
assert m
rs_wall, rs_rss = int(m.group(1)), int(m.group(2))
assert 3 * 3600 <= rs_wall <= 10 * 3600

sc5 = sorted((r for f in glob.glob("scan_050/scan_D23.125_p*.jsonl") for r in jl(f)), key=lambda r: r["lam"])
assert [r["lam"] for r in sc5] == [-0.02, -0.005, 0.01, 0.025]
assert "".join("+" if r["sign"] > 0 else "-" for r in sc5) == "+++-" and all(r["robust"] and r["noise_robust"] and r["b12"] == "rust" for r in sc5)
sc7 = sorted((r for f in glob.glob("scan_070/scan_D23.125_p*.jsonl") for r in jl(f)), key=lambda r: r["lam"])
assert [r["lam"] for r in sc7] == [-0.045, -0.04] and [r["sign"] for r in sc7] == [1.0, -1.0] and all(r["robust"] for r in sc7)


def secant(path, n_eval, lo, hi):
    recs = jl(path)
    root = [r for r in recs if r.get("kind") == "root"]
    ev = [r for r in recs if r.get("kind") == "eval"]
    assert len(root) == 1 and root[0]["status"] == "tol" and root[0]["robust"] == [True, True] and root[0]["signs"] == [1.0, -1.0], root
    root = root[0]
    a, b = root["bracket"]
    assert root["n_eval"] == n_eval == len(ev) and lo < a < root["lam_lin"] < b < hi and root["width"] < 5e-5
    assert all(r["robust"] and r["noise_robust"] and r["b12"] == "rust" for r in ev)
    assert ev[-1]["sign"] != ev[-2]["sign"] and {ev[-1]["lam"], ev[-2]["lam"]} == {a, b}
    return ev, root, a, b


ev7, root7, a7, b7 = secant("secant_070.jsonl", 6, -0.045, -0.04)
ev5, root5, a5, b5 = secant("secant_050.jsonl", 5, 0.01, 0.025)
lin7, lin5 = root7["lam_lin"], root5["lam_lin"]
wall7 = int(re.search(r"\[reroot\] secant exit 0 .*?, (\d+) s; ", st).group(1))
wall5 = int(re.search(r"\[scan050\] secant exit 0 .*?, (\d+) s; ", st).group(1))
t_end5 = re.search(r"(\d\d:\d\d:\d\d) UTC \[scan050\] secant exit 0", st).group(1)
assert sum(r["sec"] for r in ev5[2:]) in range(wall5 - 20, wall5 + 1) and sum(r["sec"] for r in ev7[2:]) in range(wall7 - 20, wall7 + 1)
long5 = max(ev5, key=lambda r: r["sec"])
assert long5["sec"] > FREEZE and long5["lam"] == b5 and long5 is ev5[3], (long5["lam"], long5["sec"])
net5 = wall5 - FREEZE
net_ev4 = long5["sec"] - FREEZE

delta = lin5 - lin7
lo_d, hi_d = a5 - b7, b5 - a7
ratio = delta / D0
r_lo, r_hi = lo_d / D0, hi_d / D0
bar_lo, bar_hi = 0.9 * D0, 1.1 * D0
assert bar_lo <= lo_d and hi_d <= bar_hi
rd = open("results_1104_read.md").read()
assert f"{lin5:.9f}" in rd and "equal to delta(23.0) = +0.04904 within 10%" in rd and f"{delta:+.6e}" in rd, rd
diff_d = delta - D0
now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
sg = lambda s: "+" if s > 0 else "-"


def table(head, body):
    n = len(head)
    assert all(len(r) == n for r in body), (head, body)
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "---|" * n] + ["| " + " | ".join(r) + " |" for r in body])


def evrow(i, r, role):
    dln = "-" if r["dln"] is None else f"{r['dln']:.2e}"
    return [str(i), f"{r['lam']:.10f}", role, sg(r["sign"]), " ".join(sg(s) for s in r["noise"]), dln, f"{r['ln']:.10f}", str(r["sec"])]


H_EV = ["#", "lambda", "role", "hybrid sign", "noise signs", "dln", "ln\\|det\\|", "seconds (wall)"]
t_ev7 = table(H_EV, [evrow(i + 1, r, "end (scan)" if i < 2 else "interior") for i, r in enumerate(ev7)])
t_ev5 = table(H_EV, [evrow(i + 1, r, "end (scan)" if i < 2 else "interior") for i, r in enumerate(ev5)])
t_sc5 = table(["lambda", "hybrid sign", "noise signs", "robust", "dln", "float64 sign", "ln\\|det\\|", "seconds"],
              [[f"{r['lam']:+.3f}", sg(r["sign"]), " ".join(sg(s) for s in r["noise"]), str(r["robust"]), "-" if r["dln"] is None else f"{r['dln']:.2e}", sg(r["f64_sign"]),
                f"{r['ln']:.10f}", str(r["sec"])] for r in sc5])
t_res = table(["item", "value"], [
    ["state (macm3's k_c 127 D 23.125 at kappa 0.5)", f"pins 4a0bd00a (state), 91849104 (record)"],
    ["\\|F\\| (bar <= 5e-10)", f"{rec['F']:.4e}"],
    ["steps (bar 5855 +- 2%: 5738 to 5972)", str(rec["steps"])],
    ["wall (3 threads, nice 10, beside R2's secant and the re-root)", f"{rs_wall} s = {rs_wall / 3600:.2f} h"],
    ["peak RSS", f"{rs_rss / 1e6:.2f} GB"],
    ["Delta (record)", f"{rec['Delta']:.12f} (source state {rec['Delta_src']:.12f})"],
])
t_root = table(["", "root (det-linear, `lam_lin`)", "final bracket", "evaluations", "secant wall"], [
    ["kappa 0.7 (macm3's state, re-measured here)", f"{lin7:.9f}", f"({a7:.9f}, {b7:.9f})", str(len(ev7)), f"{wall7} s = {wall7 / 3600:.2f} h"],
    ["kappa 0.5 (the re-solve)", f"{lin5:.9f}", f"({a5:.9f}, {b5:.9f})", str(len(ev5)), f"{wall5} s = {wall5 / 3600:.1f} h ({net5} s = {net5 / 3600:.2f} h net of the freeze)"],
])
t_delta = table(["", "value"], [
    ["delta(23.125) = root(kappa 0.5) - root(kappa 0.7)", f"**{delta:+.6f}** (range of the two brackets {lo_d:+.6f} to {hi_d:+.6f})"],
    ["delta(23.0) (R1 - R0, #1101)", f"{D0:+.5f}"],
    ["ratio delta(23.125) / delta(23.0)", f"**{ratio:.4f}** (range {r_lo:.4f} to {r_hi:.4f})"],
    ["bar: equal within 10%", f"delta in {bar_lo:.5f} to {bar_hi:.5f}: **met**, the whole range is inside"],
    ["difference delta(23.125) - delta(23.0)", f"{diff_d:+.5f}"],
])
scan5_wall = [r["sec"] for r in sc5]
pred = table(["prediction", "result"], [
    ["re-solve \\|F\\| <= 5e-10: 90%", f"right: {rec['F']:.4e}"],
    ["re-solve steps within 2% of 5855: 90%", f"right: {rec['steps']} (ratio to the kappa 0.7 state's 4182: {rec['steps'] / 4182:.3f}; R1 at D 23.0 gave 1.399)"],
    ["re-solve wall 3 to 10 h: 60%", f"right: {rs_wall / 3600:.2f} h"],
    ["kappa 0.7 re-root has a robust change in (-0.045, -0.040): 80%", f"right: + at -0.045, - at -0.040, both robust, {sc7[0]['sec']} and {sc7[1]['sec']} s"],
    ["root(kappa 0.7) within 2e-3 of macm3's -0.0419: 75%", f"right: {lin7:.6f} (difference {lin7 + 0.0419:+.1e})"],
    ["kappa 0.5 scan has a robust change in the first four points: 80%", "right: (0.010, 0.025), + to -; the three lower points + (no widening needed)"],
    ["root(kappa 0.5) > 0: 70% (t5's near +0.007)", f"right: {lin5:+.6f}, {lin5 - 0.007:+.4f} above t5's 0.007"],
    ["delta(23.125) equal to 0.04904 within 10%: 45%; 10 to 25% off: 35%; over 25% off: 20%", f"the 45% case: ratio {ratio:.4f} ({(ratio - 1) * 100:+.1f}%), the whole bracket range inside the bar"],
    ["scan wall 4400 to 6200 s per point: 60%", f"WRONG: {min(scan5_wall)} to {max(scan5_wall)} s per point (4 processes, 01:24:39 to 02:17:28 UTC, before R3's scans); I did not look for the cause"],
    ["each secant wall 4 to 8 h: 60%", f"WRONG twice: the kappa 0.7 secant took {wall7 / 3600:.2f} h; the kappa 0.5 secant {wall5 / 3600:.1f} h with the freeze, {net5 / 3600:.2f} h without it (3 interior evaluations of {ev5[2]['sec']}, {net_ev4} net of the freeze, and {ev5[4]['sec']} s)"],
])
frz = (f"dh170 was frozen by systemd by t5's order from about 04:36 to 15:36 UTC on 28 Nov ({FREEZE} s = {FREEZE / 3600:.1f} h; I saw `FreezerState=frozen` at 04:38 UTC and the units running at 15:36:26 UTC). "
       f"The kappa 0.5 secant's fourth evaluation (lambda {long5['lam']:.10f}) started at 02:55:56 UTC and spans it: {long5['sec']} s of wall, {net_ev4} s net of the freeze. "
       f"The evaluation before it took {ev5[2]['sec']} s and the one after it {ev5[4]['sec']} s. The net {net_ev4} s is {net_ev4 / ev5[2]['sec']:.1f} times the third evaluation's; it ran beside R3's four scans (from 02:44:11 UTC) "
       f"and #1110's jac and svd (2 threads, from 02:33:48 UTC) until the freeze, that is 5 scanner processes and 2 more threads on 4 physical cores, while the third ran alone for its first 16 minutes, beside the jac for the last 22 and beside R3 for the last 12. "
       f"The net figure is wall clock, not CPU, and its end is bounded by the freeze's edges as t5 gave them, to the minute.")
scatter = (f"t5's reading of 10:53 UTC (#1104 comment 7238194210) is that converged states at k_c 127, D 23 fix lambda_1 only to about 1e-2 (#1110: a chord state's root 9.8e-3 above R2's). "
           f"The difference delta(23.125) - delta(23.0) = {diff_d:+.5f} is inside that scatter, and so is the bar's width (10% of delta = {0.1 * D0:.5f}). The registered bar is met and scored as registered; "
           f"I read no kappa order from it (t5: none, no further kappa points until #1111 stage 2).")
sec_txt = f"""
## Result: the kappa 0.5 scan and secant, and delta(23.125) (re-solve 19:37:51 UTC 27 Nov to 01:24:05 UTC 28 Nov; scan 01:24:39 to 02:17:28 UTC; secant 02:17:28 to {t_end5} UTC 28 Nov; units `i1104resolve`, `i1104reroot`, `i1104scan050`; `append_1104_final.py` made this section and `post_1104_result.md`, with the clock read at {now})
Every scan and secant process printed its pin check, the record system and `block 12 by ellrs`, and exited 0. The scanner is `d18_secant.py` 2f3ee874 (worktree f56f91d2), Rust block 12, 1 thread per process, nice 10 (the kappa 0.7 re-root at nice 19).

**The re-solve** (macm3's k_c 127 D 23.125 state at kappa 0.5, `ell_refine.py` as ordered): bars \\|F\\| <= 5e-10 and steps 5855 +- 2% **PASS** (`DONE_resolve.txt`).

{t_res}

**The kappa 0.7 root, re-measured** (macm3's state, blobs e1dccb3c / 58d3b080; scan at -0.045 and -0.040, then `run`, tol 5e-5, `--ends=scan_070_all.jsonl`; 6 evaluations):

{t_ev7}

**The kappa 0.5 scan** (`read_lower.py`: 1 robust change, (0.010, 0.025), + to -, det-linear 0.010340; no non-robust point, no ln|det| local minimum):

{t_sc5}

**The kappa 0.5 secant** (`d18_secant.py run` 0.01 0.025, tol 5e-5, maxev 20, `--ends=scan_050_all.jsonl`, `--pin=4a0bd00a,91849104`; status `tol`, exit 0, 5 evaluations, {wall5} s):

{t_ev5}

{t_root}

**Reading** (`results_1104.py read`, `results_1104_read.md`; rule: roots from `run` ending `tol` with both ends robust and opposite hybrid signs, inside the scan's pair, ratio on the ranges of the final brackets):

{t_delta}

**Verdict (registered): delta(23.125) is equal to delta(23.0) within 10%: the correction is D-independent near the zero** by the bar. The ratio is {ratio:.3f}; the brackets are 0.1% of delta wide, so the 6% above 1 is not bracket width. {scatter}

**The freeze.** {frz}

{pred}

## Status after the scan and secants
- {t_end5} UTC 28 Nov: the kappa 0.5 secant ended (status `tol`, exit 0, 5 evaluations, {wall5} s, {net5} s net of the freeze): root {lin5:.9f}; with the kappa 0.7 root {lin7:.9f}, delta(23.125) = {delta:+.6f}, ratio {ratio:.4f} to delta(23.0): equal within 10% (the bar), inside t5's lambda_1 scatter of about 1e-2. `DONE_scan050.txt`. Reported to t5 by hc and posted on #1104 ({now}).
"""
open(sys.argv[1], "w").write(sec_txt)
post = f"""**dh170: #1104's second run: delta(23.125) = {delta:+.5f}, {ratio:.3f} times delta(23.0): equal within 10%** (k_c 127, D 23.125; {now} by the clock)

Re-solve of macm3's kappa 0.7 state (blobs e1dccb3c / 58d3b080) at kappa 0.5 with `ell_refine.py` (t5's command), then both roots on one scanner (`d18_secant.py` 2f3ee874, Rust block 12, 1 thread per process, nice 10; the kappa 0.7 re-root at nice 19), each by a scan and a secant at tol 5e-5.

{t_res}

Bars PASS: \\|F\\| {rec['F']:.3e} <= 5e-10, steps {rec['steps']} in 5738 to 5972.

**Roots** (det-linear root of the final bracket, both ends robust with opposite hybrid signs, inside the scan's pair):

{t_root}

Scans: kappa 0.7 + at -0.045, - at -0.040 (robust, {sc7[0]['sec']} and {sc7[1]['sec']} s); kappa 0.5 + + + - at -0.020, -0.005, +0.010, +0.025 (all robust, {min(scan5_wall)} to {max(scan5_wall)} s per point), one change (0.010, 0.025). The kappa 0.5 secant's evaluations ({len(ev5)}):

{t_ev5}

**Reading.**

{t_delta}

- **Verdict by the registered bar: delta(23.125) equals delta(23.0) = +0.04904 within 10%, a D-independent correction near the zero.** The ratio {ratio:.3f} is 6% above 1; the brackets are 0.1% of delta wide.
- {scatter}
- By t5's 10:53 reading no further kappa points are run until #1111 stage 2: the order's "one more D" step is not taken here.
- **Freeze.** {frz}

Predictions scorecard (README): re-solve \\|F\\|, steps and wall, the kappa 0.7 re-root change and root, the kappa 0.5 change, root(kappa 0.5) > 0 and the 10% bar right; the scan wall ({min(scan5_wall)} to {max(scan5_wall)} s against 4400 to 6200) and both secant walls (kappa 0.7 {wall7 / 3600:.2f} h, kappa 0.5 {net5 / 3600:.2f} h net of the freeze against 4 to 8 h) wrong.

Raw: `I1104-dh170/` of the raw repository (states, scans, secants, logs, `append_1104_final.py`). I did not close #1104 or change its labels.
"""
open(sys.argv[2], "w").write(post)
print(f"delta {delta:+.9f} ratio {ratio:.5f} range {r_lo:.5f}..{r_hi:.5f} walls {wall7} {wall5} net {net5} ev4net {net_ev4}")
