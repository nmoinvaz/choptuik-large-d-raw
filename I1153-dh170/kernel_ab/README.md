# I1153-dh170/kernel_ab: x86 speed bisect of the f64 Jacobian, X (7.x crates) against Y (c898bc3ba) against Z (b9064340b)

Machine: dh170 (Fedora, Intel i7-7700, 4 cores / 8 threads, AVX2, no efficiency cores). Issue: #1153 (t5's orders of
12:09 and 17:00 UTC, 13 Dec 2026), run by the #1274 task agent. Nothing else ran beside any build or timing; job 1 of
#1274 had ended at 17:17.

| build | code | crates (hp/Cargo.toml) | worktree, venv |
|---|---|---|---|
| X | 8259d1c46 (feat/tilt-inward, built 12 Dec 06:40) | multidouble 7.3.0, multisolver 0.6.0, multishoot 7.2.0 with a git patch to facbf80 | ~/Source/choptuik-1274, venv-1274 |
| Y | c898bc3ba | multidouble 8.0.0, multisolver 0.7.0, multishoot 8.0.0 | choptuik-kab-y, venv-kab-y |
| Z | b9064340b | multidouble 8.0.0, multisolver 0.7.0, multishoot 8.1.0 | choptuik-kab-z, venv-kab-z |

X is not t5's 0aa61ad79 build: it is the 7.x crates plus the multishoot patch. Builds Y and Z: new uv venvs (Python
3.14, requirements.txt, no multidouble to uninstall), `CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
CARGO_BUILD_JOBS=8 nice -n 10 bash hp/build.sh` (native, via `~/Source/build_kab.sh`). X was built with the same recipe
(6 jobs). The fat-LTO recipe was not timed on X.

| build | wall | peak RSS | log |
|---|---|---|---|
| Z | 15:17.7 | 9.05 GB | build_z.log, build_z.err |
| Y | 15:31.6 | 9.81 GB | build_y.log, build_y.err |

Timing: `python step_timing_check.py --driver=installed --threads 4 --reps 6` in each worktree's hp/ with its own venv, at
the default state (highm15_D3.7000_M80.npz, 97 plan steps), alone, 12 calls per build per set (6 reps x 2 runs).
`time_<n>_<build>.log` are the raw outputs; `summarize.py` makes the tables. Runs 1-4 are X Z X Z (t5's 17:00 first
step); runs 5-10 are X Y Z X Y Z (the ordered set). `step_timing_check.py` exits 1 (its closure checks 1, 2 and 4 fail,
on X, Y and Z alike); the entries it prints are what is used here.

Ordered set X Y Z X Y Z (runs 5-10), median (min-max) in seconds:

| quantity | X | Y | Z | Y/X | Z/X | Z/Y |
|---|---|---|---|---|---|---|
| block call wall | 2.342 (2.185-2.457) | 2.383 (2.224-2.508) | 2.740 (2.599-2.992) | 1.018 | 1.170 | 1.150 |
| dense call, Jacobian entry | 2.201 (2.081-2.270) | 2.159 (2.068-2.336) | 2.597 (2.519-2.774) | 0.981 | 1.180 | 1.203 |
| dense call, LU entry | 0.3216 (0.3135-0.3296) | 0.3226 (0.3145-0.3297) | 0.3267 (0.3196-0.3302) | 1.003 | 1.016 | 1.013 |

First step, X Z X Z (runs 1-4): block wall Z/X 1.154, Jacobian Z/X 1.183, LU Z/X 0.979. All ten runs pooled: block wall
Y/X 1.029, Z/X 1.164. The runs drift within a build by 4-7% from the first to the second set (block medians X 2.236 and
2.394, Y 2.238 and 2.394, Z 2.678 and 2.782), so the ratios are taken over interleaved pairs: Y/X per pair is 1.001 and
1.000.

Verdict by the rule written before the runs: Y is within 3% of X on all three quantities (1.018, 0.981, 1.003), and Z is
15-20% slower than Y on the block wall and the Jacobian. So the loss sits in the commits after c898bc3ba (the hp series
cuts, 37da22587 ... 94a9303f0, and multishoot 8.0.0 -> 8.1.0, which Z pins and Y does not), not in the crate bump
(multidouble 8.0.0, multisolver 0.7.0, multishoot 8.0.0). It shows on this CPU, which has no efficiency cores. Not
separated: the multishoot 8.1.0 change from the hp commits (Z changes both). The dense LU entry does not move.

## W = 37da22587 (t5's 17:58 UTC order): Y W Z Y W Z beside job 2

W: worktree choptuik-kab-w, venv venv-kab-w, crates as Y (multidouble 8.0.0, multisolver 0.7.0, multishoot 8.0.0), so
W against Y differs only in hp's own code. Built beside #1274's job 2 (8 threads running) with 4 cargo jobs at nice 10:
1:21:53, peak RSS 8.63 GB (`build_w.log`, `build_w.err`). Timing as before (`--threads 4 --reps 6`, default state),
runs 11-16 (`time_<n>_<B>.log`, `time_driver3.log` has the load averages), with job 2 (`rii.py`, 8 threads, about
600-780% cpu) running beside every build. The load inflates every wall time about 3x against the alone runs above.

| quantity | Y | W | Z | W/Y | Z/W | Z/Y |
|---|---|---|---|---|---|---|
| block call wall | 6.875 (6.221-7.503) | 9.842 (9.327-10.237) | 9.714 (9.028-10.522) | 1.432 | 0.987 | 1.413 |
| dense call, Jacobian entry | 5.697 (5.209-6.543) | 9.121 (8.072-9.630) | 9.029 (8.309-9.428) | 1.601 | 0.990 | 1.585 |
| dense call, LU entry | 1.263 (1.133-1.310) | 1.236 (1.173-1.300) | 1.252 (1.119-1.310) | 0.979 | 1.013 | 0.991 |

Per interleaved pair (block wall / dense Jacobian): W/Y 1.450 / 1.581 and 1.413 / 1.613; Z/W 0.987 / 1.016 and 0.978 /
0.967. `summary_YWZ_load.txt`.

Rule written by t5 before the runs: W/Y above 1.10 and W within 3% of Z means the first cut carries the loss. W/Y is 1.43
(block) and 1.60 (Jacobian), and Z/W is 0.987 and 0.990: the rule is met, 37da22587 carries the loss on this CPU. The
dense LU entry does not move between the three builds.

Caveat: the loaded ratio W/Y (1.43) is larger than the unloaded Z/Y of the earlier set (1.15; Z equals W here), so the
code's loss grows under a busy machine. The load is job 2's threads on the same 4 cores, the same for every build.
t5's forecast was W/Y 1.15 (1.05-1.25); the unloaded W/Y was not measured. Job 2 ran slower during the build and the
timing; its factor seconds are not an uncontended figure.

## S = 670adf0cf (t5's 19:34 UTC order): Y S W Y S W beside job 2

S: branch wip/x86-cs-sq-swap, parent 37da22587 (W) plus one change: every cs_sq becomes cs_w with weight 2 on the pairs
and 1 on the middle term (hp/src/field.rs, hp/src/model.rs, 13 insertions and 8 deletions). Crates as Y and W. Worktree
choptuik-kab-s, venv venv-kab-s. Built beside job 2 with 4 cargo jobs at nice 10: 1:17:40, peak RSS 7.06 GB
(`build_s.log`, `build_s.err`). Timing as before, runs 17-22 (`time_<n>_<B>.log`, `time_driver4.log` has the load
averages), job 2 running beside every build. `summary_YSW_load.txt`.

| quantity | Y | S | W | S/Y | S/W | W/Y |
|---|---|---|---|---|---|---|
| block call wall | 5.696 (4.988-6.139) | 6.754 (6.127-7.163) | 6.791 (6.267-7.188) | 1.186 | 0.995 | 1.192 |
| dense call, Jacobian entry | 5.031 (4.268-5.338) | 6.292 (5.898-6.607) | 6.260 (5.824-6.773) | 1.251 | 1.005 | 1.244 |
| dense call, LU entry | 0.881 (0.828-0.922) | 0.872 (0.785-0.932) | 0.871 (0.800-0.943) | 0.990 | 1.001 | 0.989 |

Per interleaved pair (block wall / dense Jacobian): S/Y 1.204 / 1.249 and 1.186 / 1.279; S/W 1.009 / 1.026 and 0.993 /
0.987; W/Y 1.193 / 1.218 and 1.195 / 1.295.

Rule written by t5 before the runs: S/Y at most 1.05 means the sq_il_into/sq_half path is the x86 loss; S within 3% of W
means the loss is in the commit's regrouped sums, not in cs_sq. S/Y is 1.19 and 1.25, and S/W is 0.995 and 1.005: the
second branch of the rule is met. The cs_sq to cs_w swap does not change the time, so the loss is not cs_sq's path.

Caveat: W/Y here is 1.19 (block) and 1.24 (Jacobian), against 1.43 and 1.60 in the first loaded set (runs 11-16) and
Z/Y 1.15 and 1.18 unloaded. Job 2 was in a different phase: its Newton step ran until about 20:48 UTC (10259 s after its 17:57 start), so the first
loaded set (19:20-19:31) ran inside the step and this one (20:52-21:00) in the first minutes of the factor's column
phase. The load on the 4 cores differs, and the size of the loss depends on it (not separated). The ratios within one set are comparable; across sets they are not.
