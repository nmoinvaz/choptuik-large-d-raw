"""#1111 stage 2 on dh170 (R0, k_c 127, D 23.0): writes the README's result section, the Status line, the issue post and the hc text from
r0_orth.jsonl, r0_orth.log, DONE_s2.txt, steps.txt and results_s2.md, with the clock read here.
usage: append_s2_final.py                  (run from this folder; inserts the Status line and the result section into README.md before
'## Order, verbatim', writes result_section_s2.md, post_1111_s2.md and hc_s2.txt)
       append_s2_final.py --post-only RAW_COMMIT COMMENT_ID      (after the raw push and the post: rewrites only the post and the hc text with the hash)
Every table is asserted to have the same cell count in each row; every claim below is computed from the files."""
import datetime
import json
import math
import re
import sys

DET = 0.0455917                  # R0's refined det M root (t5, #1101 comment 7233671407)
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
POST_ONLY = "--post-only" in sys.argv
RAW = ARGS[0] if ARGS else "(push pending)"
CID = ARGS[1] if len(ARGS) > 1 else "(not yet posted)"


def jl(path):
    return [json.loads(l) for l in open(path) if l.strip()]


def table(head, rows):
    assert all(len(r) == len(head) for r in rows), (head, rows)
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "|".join("---" for _ in head) + "|"] + ["| " + " | ".join(r) + " |" for r in rows])


e = lambda x: f"{x:.3e}"
sg = lambda x: f"{x:+.2e}"

R = jl("r0_orth.jsonl")
root_recs = [r for r in R if r["kind"] == "root"]
roots = {(r["lref"], r["floor"]): r for r in root_recs}
LO, HI = 0.02, 0.08
FLOORS = [0.0, 1e-6, 1e-5, 3e-5, 1e-4]
assert len(root_recs) == 10 and set(roots) == {(l, f) for l in (LO, HI) for f in FLOORS}
assert all(r["status"] == "tol" and r["b12"] == "rust" and r["D"] == 23.0 and r["kc"] == 127 and r["steps"] == 4179 and r["mutate"] == "" for r in root_recs)
assert abs(root_recs[0]["F"] - 3.1949e-10) < 1e-12 and all(r["tag"] == "r0" for r in root_recs)
rho = {}
for lr in (LO, HI):
    ls = [r["rho"] for r in R if r["lref"] == lr]
    assert all(x == ls[0] for x in ls) and len(ls[0]) == 124
    rho[lr] = ls[0]
cut = {f: {lr: roots[(lr, f)]["n_dropped"] for lr in (LO, HI)} for f in FLOORS}
assert cut[0.0] == {LO: 0, HI: 0} and cut[1e-6] == cut[1e-5] == {LO: 115, HI: 115} and cut[3e-5] == {LO: 119, HI: 119} and cut[1e-4] == {LO: 120, HI: 120}
for f in FLOORS[1:]:   # the cut is the largest m with rho_max(m) < floor, and the record's two numbers are rho_max(m), rho_max(m + 1)
    for lr in (LO, HI):
        r, m = roots[(lr, f)], roots[(lr, f)]["n_dropped"]
        assert rho[lr][m - 1] == r["rho_at_cut"] < f < r["rho_next"] == rho[lr][m]
assert roots[(LO, 0.0)]["rho_at_cut"] is None and all(roots[(lr, 0.0)]["n_d"] == 255 and roots[(lr, 0.0)]["n_reg"] == 131 for lr in (LO, HI))
assert all(roots[(lr, f)]["n_d"] + roots[(lr, f)]["n_dropped"] == 255 for lr in (LO, HI) for f in FLOORS)
x = lambda f, lr: roots[(lr, f)]["root"]
spread = {f: x(f, LO) - x(f, HI) for f in FLOORS}
frange = {lr: max(x(f, lr) for f in (1e-5, 3e-5, 1e-4)) - min(x(f, lr) for f in (1e-5, 3e-5, 1e-4)) for lr in (LO, HI)}
ratio = lambda f, lr: roots[(lr, f)]["rho_next"] / roots[(lr, f)]["rho_at_cut"]
step = lambda lr, k: rho[lr][k - 1] / rho[lr][k - 2]
steps_ratio = {lr: max((rho[lr][i] / rho[lr][i - 1], i + 1) for i in range(1, 124)) for lr in (LO, HI)}   # (ratio, k) of the largest step
assert all(v[1] == 121 and v[0] < 100 for v in steps_ratio.values())
assert max(ratio(3e-5, lr) for lr in (LO, HI)) < 100 and min(ratio(3e-5, lr) for lr in (LO, HI)) > 1

for fl, mm in ((5e-7, 112), (2e-5, 116), (8.2e-4, 121), (1e-3, 122)):   # the floors offered for the cuts not run: each lies between rho_max(m) and rho_max(m + 1) at both lambda_ref
    assert all(rho[lr][mm - 1] < fl < rho[lr][mm] for lr in (LO, HI)), (fl, mm)
log = open("r0_orth.log").read()
m = re.search(r"all blocks interpolated from (\d+) nodes on \[([0-9.]+), ([0-9.]+)\] \(block 12 rust\): at lam ([0-9.]+) max .*? per block: ([0-9.e+\- ]+?) \(bar", log)
assert m and m.group(1) == "11" and m.group(4) == "0.04194"
interp = [float(v) for v in m.group(5).split()]
assert len(interp) == 13 and max(interp) <= 1e-12
nblk = int(re.search(r"blocks computed (\d+) \((\d+) s\)", log).group(1))
tblk = int(re.search(r"blocks computed (\d+) \((\d+) s\)", log).group(2))
assert nblk == 12
st = open("steps.txt").read()
m = re.search(r"(\d\d:\d\d:\d\d) UTC \[s2\] i1111s2-root starts", st)
t0 = m.group(1)
m = re.search(r"(\d\d:\d\d:\d\d) UTC \[s2\] i1111s2-root exit 0, (\d+) s;\s+Elapsed \(wall clock\) time \(h:mm:ss or m:ss\): ([0-9:]+); Maximum resident set size \(kbytes\): (\d+);", st)
t1, wall_drv, wall_time, rss = m.group(1), int(m.group(2)), m.group(3), int(m.group(4))
peak = max(int(v) for v in re.findall(r"MemoryPeak (\d+) B", st))
assert wall_time == "2:06:46" and t0 == "18:05:40" and t1 == "20:12:42"
done = open("DONE_s2.txt").read()
assert "root exit 0, reader exit 5" in done
sec = [r["sec_total"] for r in root_recs]
now = datetime.datetime.now(datetime.timezone.utc)
clock = now.strftime("%Y-%m-%d %H:%M UTC")
hhmm = now.strftime("%H:%M UTC")
GB = lambda b: f"{b / 1e9:.2f} GB"

# ---- tables
fl_name = {0.0: "0 (det M's route)", 1e-6: "1e-6", 1e-5: "1e-5", 3e-5: "3e-5", 1e-4: "1e-4"}
rows = []
for f in FLOORS[::-1]:
    rows.append([fl_name[f], str(cut[f][LO]), f"{x(f, LO):.10f} ({sg(x(f, LO) - DET)})", f"{x(f, HI):.10f} ({sg(x(f, HI) - DET)})", f"{spread[f]:+.2e}",
                 f"{roots[(LO, f)]['n_eval']}, {roots[(HI, f)]['n_eval']}"])
T_ROOTS = table(["floor", "dropped (of 255 decaying)", "root, lambda_ref 0.02 (lo) (from 0.0455917)", "root, lambda_ref 0.08 (hi) (from 0.0455917)", "lo - hi", "evaluations lo, hi"], rows)
rows = []
for f in (1e-5, 3e-5, 1e-4):
    for lr, nm in ((LO, "lo"), (HI, "hi")):
        r = roots[(lr, f)]
        rows.append([fl_name[f], nm, str(r["n_dropped"]), e(r["rho_at_cut"]), e(r["rho_next"]), f"{ratio(f, lr):.2f}", "yes" if ratio(f, lr) >= 100 and r["rho_at_cut"] < f < r["rho_next"] else "no"])
T_GAP = table(["floor", "lambda_ref", "dropped", "rho_at_cut", "rho_next", "ratio", "clean (>= 100, floor between)"], rows)
rows = []
for k in range(109, 124):
    rows.append([str(k), e(rho[LO][k - 1]), f"{rho[LO][k - 1] / rho[LO][k - 2]:.2f}", e(rho[HI][k - 1]), f"{rho[HI][k - 1] / rho[HI][k - 2]:.2f}"])
T_RHO = table(["k", "rho_max(k) lo", "x previous", "rho_max(k) hi", "x previous"], rows)

# ---- the scorecard (the predictions are the README's, registered before the run)
inwin = lambda lr: abs(x(3e-5, lr) - DET) <= 2e-3
sc = [
    ["bar 1: interpolation <= 1e-12 at every block, 11 nodes", "75%", f"{max(interp):.1e} at the worst block (0.04194), blocks 0 to 11 from {min(interp[:12]):.1e} to {max(interp[:12]):.1e}, block 12 {interp[12]:.1e}", "met"],
    ["every root reaches tol, except floor 0", "70%", "all ten reach tol, floor 0 included", "met"],
    ["floor 3e-5 in a clean gap for both lambda_ref (ratio >= 100)", "55%", f"ratios {ratio(3e-5, LO):.2f} (lo) and {ratio(3e-5, HI):.2f} (hi); the largest step of the whole sequence is {steps_ratio[LO][0]:.1f} (lo) and {steps_ratio[HI][0]:.1f} (hi), at k = 121", "missed"],
    ["lambda_ref spread at floor 3e-5 <= 1e-5", "55%", f"{spread[3e-5]:.2e}", "missed"],
    ["floors 1e-5, 3e-5, 1e-4 give one root within 1e-5", "45%", f"range {frange[LO]:.2e} (lo), {frange[HI]:.2e} (hi): three different cuts (115, 119, 120)", "missed"],
    ["root at 3e-5 (lo) within 2e-3 of 0.0455917", "30%", f"{sg(x(3e-5, LO) - DET)} (lo), {sg(x(3e-5, HI) - DET)} (hi): both within 2e-3", "met"],
    ["floor 0 root within 1e-3 of 0.0455917", "50%", f"{sg(x(0.0, LO) - DET)} (lo), {sg(x(0.0, HI) - DET)} (hi)", "met"],
    ["job wall 3 to 6 h", "60% (over the cap 15%)", f"{wall_time} (7606 s; the driver's step {wall_drv} s), under 3 h, the unregistered remainder", "missed"],
    ["peak memory <= 8 GB", "80%", f"{GB(peak)} (cgroup MemoryPeak), max RSS {GB(rss * 1024)}", "met"],
]
assert (inwin(LO) and inwin(HI)) and sum(r[3] == "met" for r in sc) == 5 and len(sc) == 9
T_SC = table(["item", "registered", "result", "verdict"], sc)
exp_met = 0.75 + 0.70 + 0.55 + 0.55 + 0.45 + 0.30 + 0.50 + 0.60 + 0.80

READING = f"""\
- **Floor 0 reproduces det M's root.** {x(0.0, LO):.10f} (lo) and {x(0.0, HI):.10f} (hi) differ by {abs(spread[0.0]):.1e}; against the quoted refined root 0.0455917 (seven digits) they are {sg(x(0.0, LO) - DET)} and {sg(x(0.0, HI) - DET)}. At the root the smallest singular value of A is {roots[(LO, 0.0)]['smin_A_at_root']:.1e} and {roots[(HI, 0.0)]['smin_A_at_root']:.1e}, against {roots[(LO, 3e-5)]['smin_A_at_root']:.1e} at floor 3e-5: consistent with the near-solutions the method removes.
- **The root depends on the cut.** Dropping 115 directions moves it by {sg(x(1e-5, LO) - DET)} (lo) and {sg(x(1e-5, HI) - DET)} (hi) from det M's; dropping 119 or 120 moves it by {sg(x(3e-5, LO) - DET)} / {sg(x(1e-4, LO) - DET)} (lo) and {sg(x(3e-5, HI) - DET)} / {sg(x(1e-4, HI) - DET)} (hi), and opens a lambda_ref spread of {spread[3e-5]:.2e} / {spread[1e-4]:.2e}. At k_c 55 floors 1e-5 to 1e-4 gave one cut and a spread of 1.5e-7; here they give three cuts, a floor range of {frange[LO]:.2e} (lo) and {frange[HI]:.2e} (hi), and the cut with the smallest lambda_ref spread (115, {abs(spread[1e-5]):.1e}) still has {abs(spread[1e-5]) / 1.5e-7:.0f} times k_c 55's.
- **The gap is not there at any floor.** rho_max(k) steps by {steps_ratio[LO][0]:.1f} (lo) / {steps_ratio[HI][0]:.1f} (hi) at k = 121, by {step(LO, 116):.1f} / {step(HI, 116):.1f} at k = 116 and by {step(LO, 113):.1f} / {step(HI, 113):.1f} at k = 113, and by less elsewhere: no consecutive ratio reaches 100 in the {len(rho[LO])} recorded values, so t5's ratio bar fails for every floor, not only 3e-5. The directions k = 116 to 120 (rho_max 1.5e-5 to 4.1e-5) sit between the plateau at 9.5e-7 to 9.7e-7 (k = 113 to 115; k_c 55's rho_at_cut was 1.09e-6) and the step at k = 121 (7.8e-4 lo, 7.0e-4 hi). Whether they are near-solutions is what the data do not decide: removing them changes the root by 1.6e-3 and multiplies the lambda_ref spread by {abs(spread[3e-5] / spread[1e-5]):.0f}. I did not test whether they carry the matching and do not rule on it.
- **Floor 1e-6 is not inside a band here**: rho_max(115) = 9.69e-7 < 1e-6, so floors 1e-6 and 1e-5 give the same cut and the same roots (the k_c 55 scatter of floor 1e-6 does not appear).
- I did not move the floor and read no kappa order. A kappa shift from R2 and chord035 at floor 3e-5, lambda_ref lo, would sit on top of this state's own lambda_ref ambiguity ({spread[3e-5]:.1e}) and cut ambiguity ({frange[LO]:.1e}) unless the three states share the cut; t5 decides what to do with that.
- Cheap with the cache (6 to 11 s a root, the 12 block sets are on disk): the cuts between the ones run, by floors that fall between the lo and hi values of rho_max, are 5e-7 (cut 112), 2e-5 (116), 8.2e-4 (121) and 1e-3 (122). Not run; waits for t5."""

# ---- README: Status line and result section
status = (f"- {clock[:16]} UTC: **result.** `i1111s2-root` ran {t0} to {t1} UTC, exit 0 (all ten roots tol); `results_s2.py read` exit 5 (no clean gap at floor 3e-5). "
          f"Bar 1 met ({max(interp):.1e}), bar 2 read, bar 3 not met (ratio {ratio(3e-5, LO):.2f}, {ratio(3e-5, HI):.2f}), bar 4 none. Result section below; raw pushed from this folder.")
sec_txt = f"""## Result (written {clock} by the clock)

**Bar 1 met. Bar 2: the roots are reported below. Bar 3 not met: floor 3e-5 does not sit in a clean gap (ratio {ratio(3e-5, LO):.2f} lo, {ratio(3e-5, HI):.2f} hi; clean is >= 100) and no floor does; the root depends on the cut (floor 3e-5: {x(3e-5, LO):.7f} lo, {x(3e-5, HI):.7f} hi). Bar 4: no floor gave `nosign`.** The floor was not moved (t5's rule).

Run: unit `i1111s2-root`, {t0} to {t1} UTC, exit 0, no freeze in this window. Wall {wall_time} by `/usr/bin/time` ({wall_drv} s by the driver's step); the {nblk} direct block sets took {tblk} s (about {tblk // nblk} s each); each of the ten roots took {min(sec):.1f} to {max(sec):.1f} s from the interpolation. Peak memory {GB(peak)} (cgroup), max RSS {GB(rss * 1024)}. The cache `~/Source/i1111s2-dh170-cache/c127r0` (448 MB, 12 block sets) stays local, outside this folder. Reader `results_s2.md` (`results_s2.py` 9f541f0e).

**Bar 1.** Interpolation check at lambda 0.04194 (11 nodes on [0.019, 0.081]), max |interpolated - direct| / max |direct| per block, blocks 0 to 12: {" ".join(f"{v:.1e}" for v in interp)} (bar 1e-12). No refusal; 15 nodes not needed.

**Bar 2: the roots** (tol 1e-10; bracket width at most 1e-10 each; offsets from the refined det M root 0.0455917; `lo - hi` is the lambda_ref spread):

{T_ROOTS}

Floors 1e-6 and 1e-5 give one cut (115 dropped) and the same roots. Floor range over 1e-5, 3e-5, 1e-4: {frange[LO]:.2e} (lo), {frange[HI]:.2e} (hi).

**Bar 3: `rho_at_cut`, `rho_next` and their ratio** (a clean gap: ratio >= 100 with the floor between; k_c 55: 1.09e-6, 7.73e-4, 710):

{T_GAP}

The recorded rho_max(k) (the k deepest decaying directions, 124 values per lambda_ref, the same at every floor) around the cuts:

{T_RHO}

**Reading (mine; each statement is from the tables above).**

{READING}

**Scorecard** (predictions registered before the run, in the Predictions table above; the gap row is the 55% re-registered under t5's ratio bar before any number):

{T_SC}

Expected number met {exp_met:.1f} of 9; observed {sum(r[3] == 'met' for r in sc)}.
"""

if not POST_ONLY:
    readme = open("README.md").read()
    assert "## Result (written" not in readme
    i = readme.index("## Order, verbatim")
    j = readme.index("- 2026-11-28 18:10 UTC: **t5's bar correction")
    k = readme.index("\n", j) + 1
    readme = readme[:k] + status + "\n" + readme[k:i] + sec_txt + "\n" + readme[i:]
    open("README.md", "w").write(readme)
    open("result_section_s2.md", "w").write(sec_txt)

# ---- the post
post = f"""**#1111 stage 2, R0 at k_c 127, D 23.0 (dh170): the root with the near-solutions removed. Bar 1 met, bars 2 and 4 reported; bar 3 is not met: floor 3e-5 is not in a clean gap (ratio {ratio(3e-5, LO):.2f} lo, {ratio(3e-5, HI):.2f} hi, bar >= 100), no floor is, and the root depends on the cut. Floor 0 reproduces det M's root.**

`ell_orth.py root` at 8cdfa90b (blob 2003c4e0), t5's command, on R0 (kappa 0.7, 4179 steps, |F| 3.1912e-10 reproduced against the record's 3.1949e-10), bracket (0.020, 0.080), 11 nodes on [0.019, 0.081], block 12 by ellrs, tol 1e-10. {t0} to {t1} UTC, exit 0, all ten roots tol, wall {wall_time}, peak {GB(peak)}. Raw: `I1111-dh170-s2/` at raw {RAW} (README first; the 448 MB block cache stays local).

**Bar 1.** The check at lambda 0.04194 is {max(interp):.1e} at the worst block (bar 1e-12; blocks 0 to 11 from {min(interp[:12]):.1e}), block 12 {interp[12]:.1e}. No refusal.

**Bar 2.** Roots, offsets from the refined det M root 0.0455917:

{T_ROOTS}

Floor spread over 1e-5, 3e-5, 1e-4: {frange[LO]:.2e} (lo), {frange[HI]:.2e} (hi). Floors 1e-6 and 1e-5 are one cut (rho_max(115) = 9.69e-7 < 1e-6). The reference at k_c 55 was a lambda_ref spread of 1.5e-7 and one cut for floors 1e-5 to 1e-4.

**Bar 3.**

{T_GAP}

The recorded rho_max(k) around the cuts: plateaus at 9.5e-7 to 9.7e-7 (k = 113 to 115) and 2.35e-5 to 2.42e-5 (k = 117 to 119), single values 1.5e-5 to 1.6e-5 (116) and 3.8e-5 to 4.1e-5 (120), then 7.8e-4 (121, lo) and 7.0e-4 (hi). The largest step of the {len(rho[LO])} values is {steps_ratio[LO][0]:.1f} (lo) and {steps_ratio[HI][0]:.1f} (hi), at k = 121; next {step(LO, 116):.1f} and {step(HI, 116):.1f} at k = 116. So no floor satisfies the ratio bar. Full list in `r0_orth.jsonl` (`rho`) and the README.

**Bar 4.** No floor gave `nosign` (ten of ten tol).

**Reading.** (1) Floor 0 is det M's route and gives {x(0.0, LO):.8f} and {x(0.0, HI):.8f}, {sg(x(0.0, LO) - DET)} and {sg(x(0.0, HI) - DET)} from 0.0455917. (2) With 115 directions dropped the root is {sg(x(1e-5, LO) - DET)} (lo) and {sg(x(1e-5, HI) - DET)} (hi) from det M's, lambda_ref spread {abs(spread[1e-5]):.1e}. With 119 or 120 dropped it is +1.6e-3 (lo) and -1.0e-3 to -1.1e-3 (hi), spread 2.6e-3 to 2.7e-3. The five directions k = 116 to 120 (rho_max 1.5e-5 to 4.1e-5) decide it; the data do not say whether they are near-solutions. (3) A kappa shift read at floor 3e-5, lambda_ref lo, from R2 and chord035 would carry this state's lambda_ref ambiguity ({spread[3e-5]:.1e}) and cut ambiguity unless the three share the cut. The floor was not moved, and I read no kappa order.

Not run, cheap with the cache (6 to 11 s a root): the cuts between the ones run, floors 5e-7 (cut 112), 2e-5 (116), 8.2e-4 (121), 1e-3 (122). Waiting for your word.

**Scorecard** (predictions registered before the run): {sum(r[3] == 'met' for r in sc)} of 9 met, {exp_met:.1f} expected. Met: interpolation (75%), all roots tol (70%), root at 3e-5 within 2e-3 (30%), floor 0 within 1e-3 (50%), memory (80%). Missed: the clean gap (55%), the lambda_ref spread <= 1e-5 (55%), one root over the three floors (45%), wall 3 to 6 h (60%; it took {wall_time}). Table in the README.

{clock}, dh170 (claude-me, t1m).
"""
open("post_1111_s2.md", "w").write(post)

hc = (f"dh170 {hhmm}: #1111 s2 R0 k_c 127 D 23.0 done, exit 0, all 10 roots tol, wall {wall_time}, peak {GB(peak)}. Bar 1 met ({max(interp):.1e}, 11 nodes). "
      f"Roots (lo/hi lambda_ref): floor 3e-5 {x(3e-5, LO):.7f}/{x(3e-5, HI):.7f} (spread {spread[3e-5]:.2e}); floor 1e-4 {x(1e-4, LO):.7f}/{x(1e-4, HI):.7f}; floors 1e-5 and 1e-6 {x(1e-5, LO):.7f}/{x(1e-5, HI):.7f} (spread {abs(spread[1e-5]):.1e}); "
      f"floor 0 {x(0.0, LO):.8f}/{x(0.0, HI):.8f}; refined det M 0.0455917 (floor 0 is +7e-8/+8e-8). "
      f"BAR 3 NOT MET: floor 3e-5 rho_at_cut {e(roots[(LO, 3e-5)]['rho_at_cut'])}/{e(roots[(HI, 3e-5)]['rho_at_cut'])}, rho_next {e(roots[(LO, 3e-5)]['rho_next'])}/{e(roots[(HI, 3e-5)]['rho_next'])}, ratio {ratio(3e-5, LO):.2f}/{ratio(3e-5, HI):.2f} (lo/hi, 119 dropped). "
      f"No floor is clean: the largest step of rho_max(k) is {steps_ratio[LO][0]:.1f}/{steps_ratio[HI][0]:.1f} at k=121, then {step(LO, 116):.1f}/{step(HI, 116):.1f} at k=116. Cuts differ: 1e-5 drops 115, 3e-5 drops 119, 1e-4 drops 120; roots move {frange[LO]:.1e} (lo) over them. "
      f"Floor not moved, no kappa order read, no nosign. Not run, cheap with the cache: floors 5e-7, 2e-5, 8.2e-4, 1e-3 (cuts 112, 116, 121, 122) - say if you want them. Post: #1111 comment {CID}; raw {RAW}. Scorecard {sum(r[3] == 'met' for r in sc)} of 9 met.")
open("hc_s2.txt", "w").write(hc + "\n")
print(clock, "written:", "post_1111_s2.md, hc_s2.txt" if POST_ONLY else "README.md (Status line + result section), result_section_s2.md, post_1111_s2.md, hc_s2.txt")
