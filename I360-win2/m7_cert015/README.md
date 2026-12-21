# I360-win2/m7_cert015: the M = 7 C² point certificate on the path ρ = ξ₁ = 0.15

Machine: win2 (Core Ultra 7 265K, 20 cores, 95 GB, Windows 11). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/360. Order: Nathan, 2026-12-21: "redo the M = 7 point
certificate with CERTIFY_M_RHO=0.15 CERTIFY_M_XI1=0.15 on win2 (~2 h); it replaces the current path". Run over hc by
a subagent of t5.

- Code: choptuik-large-d branch `wip/i360-cert015`, commit b8559983 (on main a541c3ab): the kit
  `solver/proof/m7_c2_kit.sh` follows `CERTIFY_M_RHO` and `CERTIFY_M_XI1`, names the stored inputs of another path
  `data/*_r<rho>_x<xi1>.json` and gains an `inputs` stage that makes them; charts and finite differences record their
  path, and the box run, combine, d2check, corner and corner_d2 refuse a record of another path (exit 2). Worktree
  `C:/Users/nathan/Source/choptuik-i360c`.
- Python: `C:/Users/nathan/Source/venv-i1274` (Python 3.14.10, python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, numpy
  2.5.4), one BLAS thread, BelowNormal priority.

Why: y+ has singularities near the arc |u| = 25 (u = 1/ξ², so |ξ| = 0.2) and within about 1 of the real axis at
u = 20-40 (F778, raw `I360-mac/m7_sing` 312d9e646), so lemma 6b1's covering cannot use the arc at 0.2, and lemma 6a(7)
is not established at ξ₁ = 0.3 (F780). On the path ρ = ξ₁ = 0.15 the arc is at u = 44 and there is no real leg.

## Step 1: the path's inputs and the pilot (registered 2026-12-21 16:22 UTC, before the runs)

`step1.sh` (started by `step1.cmd`):

- `prep/`: `m7_c2_kit.sh prep setup inputs` with `CERTIFY_M_RHO=0.15 CERTIFY_M_XI1=0.15 JOBS=10`: the centre check on
  the 0.15 system (`m7_zero_mp.py check --rho=0.15 --xi1=0.15 --mixed` at the stored zero `data/M7_zero_mp.json`),
  the 32 finite-difference points, their combination, the chart, and the widths rule's P_i for the kit's box.
- `pilot/`: the main box (h 1e-14; w 1e-29, 1e-31, 1e-32) for 400 steps at Taylor orders 28/16, as
  `I360-dh610/order_pilot/`: `p020` on the old path with the stored chart (this machine's baseline, run beside the
  inputs), then `p015` on the new path with the new chart.

| run | pass | forecast | range | basis |
|---|---|---|---|---|
| `in_centre` | CHECK PASS: largest full Newton step <= 1e-20 | 1e-43 | 1e-50 to 1e-30 | 1.0e-43 on the 0.2/0.3 system (`data/M7_zero_mp_check.json`) |
| 32 `in_fd` points | exit 0 | 5 min each | 3 to 10 min | 465 s each on dh610 on the 0.2/0.3 path |
| `in_widths` | INFO | the kit's box has max P_i <= 0.12 | 0.01 to 0.5 | the rule chose this box on the 0.2/0.3 path |
| `p020` | INFO | the radii of dh610's `ord28.json` (centre max\|q\| 4.34e-47, V0 1.04e-26, W 5.09e-12 at ray t 0.032888) bit for bit | | same code path and arithmetic |
| `p015` | centre max\|q\|, V0 and W radii at step 400 each at most 2 times `p020`'s | within 1.1 times | 0.5 to 2 times | the first 400 steps stay near \|ξ\| <= 0.06 on both paths; only the chart (C, Γ) differs |
| s per step | | 3 | 2 to 5 | 3.68 on dh610 |

Stop: `in_centre` fails, or `p015` fails its bar. Then no full run, and the subagent reports to t5.

What the pilot cannot see: the arc at 0.15, where the box's widths grew most on the old path (V0's radius from 8e-19
to 2e-6 across the arc at 0.2). The full run's main box log is read there.

## Step 1b: pilots of lemmas 6a(7) and 6b₁(7) on the new path (not rigorous; registered 2026-12-21 16:26 UTC, before the runs)

`step1b.sh` (started by `step1b.cmd`), from a second worktree `C:/Users/nathan/Source/choptuik-i360d` at commit
5a2b62b9 (branch `wip/i360-cert015`, which adds `probe --alts`), into `pilot6/`. Both are NOT rigorous: they choose the
settings of the rigorous runs and forecast them.

- Lemma 6a(7) pilots, `lemma6_jump_M.py --M=7 --pilot=R --xi1=X --rho=X' --xia=0.0625 --rp=0.075 --k=20 --x=P7`
  (B₁ is a double-precision y⁺(ξ₁) at p̂ inflated by R; P7 is p̂ of the chart): `a0` ξ₁ 0.3, ρ 0.2, R 3.7e-9 (the
  calibration: stage 3's certified run had a start box of radius 3.70e-9 and failed with B's largest radius 20.7 and
  ‖I − R G_slow‖ ≤ 208.6); `a1` ξ₁ = ρ = 0.15, R 1e-10; `a2` ξ₁ = ρ = 0.15, R 1e-12.
- Lemma 6b₁(7) probe, `lemma6b1_cover_M.py probe --M=7 --rows=J --alts=24:70,20:70,16:60,14:60,12:60,10:50,8:50` for
  the rows 1 to 19 of the current M = 7 design (row 19, |u| 46.74, is the last one the covering needs at u_in = 44),
  five processes. Stage 4's probe tried rows 0 and 16 to 21 only.

| run | forecast | range | basis |
|---|---|---|---|
| `a0` | B's largest radius 20.7, G_slow not proved | 7 to 60 | the same flow as stage 3's run, from a start box of the same radius |
| `a1` | B's largest radius 0.6, lemma 6a not established | 0.05 to 20 | B's radius linear in the start radius (37 times smaller) |
| `a2` | B's largest radius 6e-3, ρ₆ₐ < 1 | 1e-3 to 1 | as `a1`, 3700 times smaller |
| probe rows 16, 18 (ray side) | fail at r = 24 and 16 as in stage 4 (Λ 3743678.627 at row 16, r = 24, n = 70) | | stage 4's `probe.log`, same code and centre |
| probe rows 1 to 15 | r = 24 passes on both sides | r = 20 | row 0 passes at r = 24; row 16 at r = 22 on the axis |

These do not stop the certificate: they set the M = 7 disc sizes (`disc_params`) and the radius of the state box
that lemma 6a(7) needs.

## Step 1c: the probe of the M = 7 design with its new disc sizes (not rigorous; registered 2026-12-21 16:31 UTC, before the run)

Step 1b's probe (`pilot6/probe_*.log`, 266 discs) found y⁺'s singularities nearer the rows below |u| = 150 than the
M = 5 disc sizes allow: r = 24 fails at |u| 128.4 (ray side, Λ 1.3), r = 20 at 101.8 (Λ 1.3), r = 20 at 79.2, r = 14
at 61.4 (Λ 1.6) and r = 12 at 46.7 (Λ 1e3); rows 1 to 14 pass at r = 24 on both sides (Λ ≤ 0.26), and row 16 at
r = 24, n = 70 gives stage 4's Λ 3743678.627 again. Commit 4f5b53c6 sets the M = 7 sizes by row radius (r = 24 from
|u| 150, 20 from 128, 16 from 100, 14 from 80, 12 from 60, else 8) and u_in = 44 (the certificate's arc is at
|u| = 44.4). The design keeps rows 0 to 14 and has new rows 15 to 21 (|u| 130.44, 110.28, 93.54, 79.02, 65.70, 54.42,
45.54; 592 discs; row 21's tiles reach 40.74).

`step1c.sh`: `lemma6b1_cover_M.py probe --M=7 --rows=J --alts=r:n,r+2:n,r:n+10` for rows 15 to 21 (one process
each, `pilot6/probe2_J.log`).

| run | pass (for the design) | forecast | basis |
|---|---|---|---|
| rows 15 to 21 at their own (r, n) | ok on both sides with Λ ≤ 0.5 | pass, Λ 0.15 to 0.35 | step 1b's passes at the nearest probed radius |
| the same at r + 2 | none needed | passes at rows 15, 16 and 18, fails at 19 and 21 | step 1b's failures |

Stop for the design: a row failing at its own (r, n). Then its sizes shrink and the probe is rerun before the ray.

## Step 3: lemma 6b₁(7)'s covering on the new design (rigorous; registered 2026-12-21 16:51 UTC, before the run)

Step 1c's probe (`pilot6/probe2_*.log`): every new row passes at its own (r, n) on both sides with Λ 0.15 to 0.23,
and at r + 2 too (Λ up to 0.56 at row 21; the forecast had r + 2 failing at rows 19 and 21). Step 1b's 6a pilots at
ξ₁ = 0.15 (`pilot6/a1.log`, `a2.log`): the double-precision start box has radius 1.7e-8 whatever the inflation (the
asymmetry of y⁺ and σ(y⁺) in double precision), the flow 0.15 → 0.0625 takes 607 steps, B's largest radius is 0.041
and 0.040, ‖I − R G_slow‖ ≤ 0.067 and ρ₆ₐ = 0.163 and 0.162 < 1 (not rigorous). `a0` at ξ₁ = 0.3 is void: the
double-precision y⁺(0.3) is 2.5e3 wide (the real leg runs past the singularities) and the flow fails at once.

The covering does not depend on the certificate's path except through u_in: its box is p̂ ± h with h = 2e-14 (the same
p̂, P7, as stage 4), and the certificate's box on the new chart lies within p̂ ± 1e-14 in (A, ω/ω∞) and ± 4.1e-15 in
the higher harmonics (the tilt C and Γ are those of the old chart to the digits used). So it runs beside the kit.

`step3.sh` (started by `step3.cmd`), worktree `C:/Users/nathan/Source/choptuik-i360d` at 4f5b53c6, all with
`--M=7 --h=2e-14 --tag=_cert015 --runsdir=cover/lemma6b1_runs_M7_cert015 --x=P7`, into `cover/`: the C¹ ray run,
row 21 (the innermost, a pilot), rows 0 to 20 over 8 processes, `check`, and the controls `check --mutate=droprow:21`
and `--mutate=g0`, `c1check` and `c1check --mutate=nov`.

| run | pass | forecast | range | basis |
|---|---|---|---|---|
| `ray --c1` | exit 0 | 1 h | 0.5 to 3 h | stage 4's ray on the old design, 08:42 to 09:41 UTC |
| `row` 21 (14 discs, r = 8) | exit 0, every disc certified | 30 min | 10 min to 2 h | stage 4's row 21 failed after 44 min |
| rows 0 to 20 (578 discs) | exit 0 each | 3 h wall | 1.5 to 8 h | stage 4's forecast of 4 h on 10 processes |
| `check` | exit 0, C2 to C8 hold | pass | | |
| `check --mutate=droprow:21` | exit 3 | 3 | | without row 21 the covering stops at \|u\| 49.62, above u_in 44 |
| `check --mutate=g0` | exit 3 | 3 | | 0.99 g0 is below 1/(R₊ sin 0.4) |
| `c1check` | exit 0 | 0 | | |
| `c1check --mutate=nov` | INFO | exit 0 (does not fire) | | c1_tol's docstring: nov does not fire at h ≤ 1e-13 at the excited centres; at h 2e-14 the moved points are 45 ulps of A from p̂ |

Stop: the ray or row 21 failing stops the step before the other rows.

## Step 2: the kit on the new path (registered 2026-12-21 17:15 UTC, before the run)

Step 1's results (`prep/summary.txt`, `pilot/`):

| step 1 run | result | forecast scored |
|---|---|---|
| `in_centre` | CHECK PASS, largest full Newton step 1.20e-52 (\|g\| 1.03e-53), 256 ray and 139 arc steps, 328 s | pass, as forecast; the step is below the forecast range (1e-50 to 1e-30) |
| 32 `in_fd` points | exit 0, 315 s each | 5 min: as forecast |
| `in_chart`, `in_widths` | chart made; the kit's box has max P_i 6.91e-4 (B5, C5), the fallback 6.91e-5; the largest box the rule allows at h 1e-14 is w = 1e-18, 1e-19, 1e-21 (P_i <= 5.6e-2) | max P_i <= 0.12: as forecast, at the low end of the range |
| `p020` | ray t 0.032888 after 400 steps; centre max\|q\| 4.338081974120266e-47, V0 1.0416544336943407e-26, W 5.092892362175416e-12, state 5.219989678119069e-16: every number of dh610's `ord28.json` bit for bit; 3.71 s per step | as forecast |
| `p015` | ray t 0.050280 after 400 steps (\|ξ\| 0.059302; `p020` 0.059285); centre max\|q\| 4.43e-47, V0 9.85e-27, W 5.13e-12, state 5.22e-16: 1.02, 0.95, 1.01 and 1.00 times `p020`'s; 3.82 s per step | the bar (at most 2 times): PASS; within 1.1 times, as forecast |

The chart of the new path has the old chart's p̂ (the stored zero) and, to the digits used, its tilt C: the box lies
within p̂ ± 1e-14 in (A, ω/ω∞) and ± 4.1e-15 in the higher harmonics on both paths.

The inputs are committed as `solver/proof/data/M7_zero_mp_check_r0.15_x0.15.json`, `A_M2_fd_M7_r0.15_x0.15.json` and
`A_M2_chart_M7_r0.15_x0.15.json` (commit a825e563 on `wip/i360-cert015`; line endings made LF, contents as written
here), and the kit worktree is checked out there.

`step2.sh` (started by `step2.cmd`): `m7_c2_kit.sh kit setup runs` with `CERTIFY_M_RHO=0.15 CERTIFY_M_XI1=0.15
CERTIFY_M_NTAY=28 CERTIFY_M_NJAC=16 JOBS=10 CAP_BOX=10h`, then `m7_c2_kit.sh kit checks` at the default orders (as
`I360-dh610/ord28/run.sh`). The box runs read the stored chart of the path; the runs stage makes the centre check, the
32 finite-difference points and the 4 corner points again and compares them with the stored ones.

| verdict (`kit/summary.txt`) | expected | forecast | range | basis |
|---|---|---|---|---|
| `centre_check` | 0, CHECK PASS, C, p_out and Dg bit for bit as stored | as expected | | same machine and code as step 1 |
| `box_main`, `box_fallback`, `box_w0`, `box_chart`, `box_lin2` | 0 | 5.8 h each, about 3100 ray and 1500 arc steps | 4.5 to 7.5 h | ord28's 3539 ray and 1184 arc steps and 3.86 and 5.9 s per step on dh610 (win2's p020 runs at the same speed), scaled by the centre check's numerics steps (256 and 139 here, 292 and 111 on the old path) |
| 32 `fd_*`, 4 `corner_*` | 0 | about 5.5 min each | | step 1's `in_fd_*` |
| `fd_combine` | 0 of 512 D2 entries and 0 of 18 Γ differ | as expected | | same machine and code as step 1 |
| `krawczyk_main` | K(X) ⊂ int X, (a7) and (b7) True | pass; smallest relative margin 1 − max P_i ≈ +0.999 (1 − 6.9e-4) | fail to +1.000 | on the old path the margins (+0.909 smallest) were the second-order terms the widths rule predicts, and \|Y g\|/w was 1e-14 |
| `krawczyk_fallback` | the same | pass, margin about +0.99 | | old path: +0.991 |
| `hier_mutate_hier`, `hier_mutate_mpzero` | 1, with (b7) False resp. (a7) False | as expected | | |
| `controls_main` | CONTROLS ALL AS EXPECTED | as expected | | |
| `d2check_main`, `d2mid_main` | 0 | as expected | | |
| `d2check_mutate_fd`, `d2check_{w0,chart,lin2}`, `d2mid_{w0,chart,lin2}` | 1 | as expected | | |
| `recheck_main` / `recheck_main_mutate` | 0 / 1 | as expected | | |
| `export6a_main` | 0 | as expected | | |
| `corner` / `corner_nochart` | 0 at all: True / 1 at all: False | as expected | | |
| `corner_d2_main`, `corner_d2_fallback` / `_w0`, `_chart`, `_lin2` | PASS / FAIL | as expected | | |
| `krawczyk_{w0,chart,lin2}`, `widths_rule` | INFO | | | |

Reading points: the main box's steps log at the end of the ray (about 20:40 UTC; the arc's end about 23:10 UTC) and of the arc. A failure of the
main box is reported to t5 at once; the fallback box and the search (`krawczyk_main_search`) then say whether a smaller
box passes.

Python-flint 0.9.0 and FLINT 3.6.0 (the kit's `setup` records both, with the commit).

## Step 4: lemma 6a(7) at ξ₁ = 0.15 (rigorous; registered 2026-12-21 17:18 UTC, before the run)

`step4.sh` (started by `step4.cmd` with step 2 running) waits for the kit's `box_main` verdict and stops unless it
is OK. It then exports the main box's state box at ξ₁ = 0.15 (`certify_M2.py export6a`, as the kit's
`export6a_main` does) and runs `lemma6_jump_M.py --M=7 --box=<export> --x=<its p> --rp=0.075 --k=20 --xia=0.0625`,
as stage 3 did at ξ₁ = 0.3, in worktree `C:/Users/nathan/Source/choptuik-i360d` (4f5b53c6; lemma6_jump_M.py as in
main), into `lemma6a/`. Beside it the control `--mutate=swap`, and after it, on the saved B, `--mutate=partial` and
`--mutate=Bscale`.

| run | pass | forecast | range | basis |
|---|---|---|---|---|
| `box_main`'s verdict | OK | about 23:05 UTC | 21:45 to 00:45 UTC | step 2 |
| `export6a` | exit 0 | state box radius at ξ₁ below 1e-8 | 1e-12 to 1e-8 | stage 3's export at 0.3: 3.7e-9 |
| `main` | exit 0, ρ₆ₐ < 1 | ρ₆ₐ ≈ 0.16, about 607 steps, B's largest radius ≤ 0.05, ‖I − R G_slow‖ ≤ 0.07, about 30 min | ρ₆ₐ 0.1 to 0.5 | pilots a1, a2 (start radius 1.7e-8, ρ₆ₐ 0.163, 0.162) |
| `swap` | exit 0 (caught) | 0 | | the reflection μ → −μ dropped |
| `partial` | exit 0 (caught: G_slow not square) | 0 | | |
| `Bscale` | INFO | exit 3 (not caught: ρ₆ₐ about 5 × 0.16 = 0.8 < 1) | | it scales the fast rows of B by 5, and ρ₆ₐ is linear in them |

If `main` passes, lemma 6a(7) is certified on the main box's state box at ξ₁ = 0.15 (assuming the point
certificate's box run and lemma S(7), as at M = 5). A failure of `main` or of `swap` or `partial` is reported to
t5 at once.

## Step 3b: a c1check control that fires at h = 2e-14 (registered 2026-12-21 20:53 UTC, before the run)

Step 3's results (`cover/step3.out`; scored against step 3's table):

| run | result | forecast scored |
|---|---|---|
| `ray --c1` | exit 0, 3260 s, to \|u\| 45.54 (4134 steps), state set radius 3.5e-9 there | 1 h: as forecast |
| `row` 21 | exit 0, 14 discs certified, 2409 s; largest Λ 0.448 and box radius 0.38 at the last disc, by the axis | 30 min: within the range (10 min to 2 h) |
| rows 0 to 20 | exit 0 each; the last process ended 20:45:59 after 8415 s (2 h 20 min) | 3 h: within the range (1.5 to 8 h) |
| `check` | exit 0, LEMMA 6b_1 CHECK: PASS; 592 tiles glued, 1951 polar rectangles, 1591 links; C8: the bands run from 542.40 to 40.74 and cover A₁ = {44 ≤ \|u\| ≤ 525}; largest Λ 0.556 (row 14) | as forecast |
| `check --mutate=droprow:21` | exit 3: the innermost band starts at 49.62, not below 44 | as forecast |
| `check --mutate=g0` | exit 3: G0's radius 519.75 is below 1/(R₊ sin 0.4) = 524.07 | as forecast |
| `c1check` | exit 0: every point inside its set; largest excess 9.2e-16, inflation 1.0e-11 | as forecast |
| `c1check --mutate=nov` | exit 3, does not fire: the smallest excess of an off-centre point over the centre set is 2.8e-15, below the inflation 1e-11 | verdict (does not fire) as forecast; exit code MISS (forecast 0, got 3) |

So at h = 2e-14 c1check had no control that fires. Below C1_HMIN = 1e-13 its inflation is 1e-11, and a point moved
by h moves y⁺ by about 0.14 h = 2.8e-15. `--mutate=far` (commit 4bfd2283 on `wip/i360-cert015`) moves the
off-centre points by 1000 times the inflation, 1e-8, outside X: they must fall outside the full sets, inflated as in the
clean check, and the centre must stay inside. `step3b.sh` runs, in a new worktree
`C:/Users/nathan/Source/choptuik-i360e` at 4bfd2283, on step 3's ray:

| run | pass | forecast | basis |
|---|---|---|---|
| `c1check` (`c1check_b`) | exit 0, the same lines as step 3's `c1check.log` | as expected | the clean path is unchanged |
| `c1check --mutate=far` (`c1check_far`) | exit 0 (fires): every off-centre point outside, the centre inside | fires; smallest excess about 1e-9 | 0.14 × 1e-8 = 1.4e-9 against the inflation 1e-11 |

If `far` does not fire, no control of c1check fires at M = 7, and c1check is not relied on there.

## Step 2's verdicts, and step 5: X_c is the fallback box (registered 2026-12-21 21:04 UTC, before step 5's run)

Step 2 (`kit/summary.txt`, the kit ended 20:58 UTC) gave 7 unexpected verdicts. The five box runs exit 0 (13,306 to
13,372 s; the main box's ray 3043 steps and arc 1429, forecast about 3100 and 1500; 3.7 h, forecast 5.8 h, range 4.5 to
7.5 h). The 36 points, fd_combine, centre_check, the d2check and d2mid verdicts and their controls, corner,
corner_nochart, export6a_main and recheck_main_mutate are as expected.

- **`krawczyk_main` FAILS** (forecast: pass; MISS): K(X) ⊄ int X, relative margins +1.000, +1.000, +0.879, +0.875,
  −0.027, −0.065, +0.150, +0.123. The mpmath recheck (`recheck_main`) gives the same eight margins. In the rows B5
  and C5 the first-order term is 0.077 and the outer-outer pair terms reach 0.51, against 3.7e-4 and 0.015 on the old
  path (raw `I360-dh610/ord28/logs/krawczyk_main.log`). The pair terms are the radius of Y l W(X): the corner points
  give the true (inner, outer-outer) entries of Y D²g̃ as about 1e-20 (the chart cancels them), and the enclosure's
  radius is 8.9e-4 at (B3, 00). The raw radii at ξ₁ are smaller than on the old path (V0 1.7e-12, W 8.6e7, V(X) 0.28,
  against 83, 1.4e31 and 6.8e10 after its real leg), so the growth comes from the matching at ξ₁ = 0.15, through Y.
  The widths rule (`in_widths`, max P_i 6.9e-4) uses the midpoints of Y D²g̃ only, so it could not see this.
- `krawczyk_fallback` passes (registered in step 2's table, raw 57efa86a9, before the run): margins +1.000, +1.000,
  +0.990, +0.990, +0.916, +0.916, +0.931, +0.931, (a7) True, (b7) True (0.60 and 0.81 standard errors); forecast
  about +0.99, smallest margin +0.916.
- `krawczyk_main_search` (INFO, registered as the step after a failure): the sub-box of the main run with outer
  half-width 5e-15 and the same inner widths passes, smallest margin +0.714.
- Following from the main box's failure: `hier_mutate_hier` and `hier_mutate_mpzero` (exit 1, but no hier line:
  the test fails before it), `controls_main` (C0, C3, C4, C6 and C6b, which must pass, fail with the clean box; C1,
  C2, C5, C7 and C8, which must fail, fail) and `recheck_main`.
- `corner_d2_main` and `corner_d2_fallback` FAIL on a defect of the check: no entry lies outside the enclosure
  (0 of 128; worst |FD − mid|/rad 5.3e-16 and 7.5e-15), but its bar |FD − mid| ≤ 1e-8 |FD| is about 1 where the true
  entries are about 1e-20 and the midpoint is rounding noise. The w0, chart and lin2 boxes have 32, 20 and 128 entries
  outside the enclosure.

Decision (t5, 2026-12-21): the certificate of record at 0.15 is the fallback box, X_c = p(X) with h = 1e-15 and w =
1e-30, 1e-32, 1e-33 in the chart of the path. It lies in the main box (same chart, smaller widths), so lemma 6a on the
main box's export (step 4) covers it.

corner_d2's bar is changed after seeing the data (commit 9980ebe3): |FD − mid| ≤ 1e-6 rad, with `--mutate=mid`
(the midpoints moved by 1e-3 rad, inside the enclosure) that must fail it. On the old path's stored boxes (raw
`I360-dh610/ord28/`, run on the Mac with the same commit) it gives main 9.8e-10 and fallback 7.1e-9 (PASS), w0
9.5e-4, chart 1.2e-4 and lin2 0.94 (FAIL, with every entry inside the enclosure), and `--mutate=mid` FAIL.
`theorem_A_sets_M.py` gets, at M = 7, (3): X_c inside the box of lemma 6a's state set, exactly (commit 0e4f1dfd).

`step5.sh` (worktree `C:/Users/nathan/Source/choptuik-i360e` at 0e4f1dfd), into `xc/`:

| run | pass | forecast |
|---|---|---|
| `controls_fallback` | exit 0, CONTROLS ALL AS EXPECTED | pass |
| `recheck_fallback` / `recheck_fallback_mutate` | 0 / 1 | as expected |
| `hier_mutate_hier_fallback` | exit 1, "(a7) True, (b7) False" | as expected |
| `hier_mutate_mpzero_fallback` | exit 1, "(a7) False, (b7) True" | as expected |
| `corner_d2_main`, `corner_d2_fallback` | exit 0, PASS | worst \|FD − mid\|/rad 5.3e-16 and 7.5e-15 (as in step 2) |
| `corner_d2_w0`, `_chart`, `_lin2`, `corner_d2_mutate_mid` | exit 1, FAIL | as expected |
| `sets` | exit 0, HOLD: (2) X_c's hull inside p̂ ± 2e-14 (H2), (3) X_c inside the main box, the box of lemma 6a's state set | hold; slack in A about 1.9e-14 |
| `sets_selftest` | exit 0: the clean check holds, `centre` and `six_a` fail | as expected |

A must-pass check that fails or a must-fail control that passes stops the work and is reported to t5.

## Results of steps 3b, 4 and 5 (written after the runs)

Step 3b (`cover/step3b.out`): `c1check_b` exit 0, its log identical to step 3's `c1check.log` byte for byte (as
forecast). `c1check_far` exit 0, fires: all 16 off-centre points outside at rows 1, 6, 9 and 11, the centre inside,
smallest excess 1.4e-9 against the inflation 1e-11 (forecast about 1.4e-9).

Step 4 (`lemma6a/step4.out`):

| run | result | forecast scored |
|---|---|---|
| `box_main`'s verdict | OK at 20:58:53 UTC | 23:05 forecast (21:45 to 00:45): MISS, earlier than the range |
| `export6a` | exit 0, state box radius 2.03e-15 | below 1e-8: as forecast, but below the range (1e-12 to 1e-8): MISS |
| `main` | exit 0: ρ₆ₐ = 0.14805 < 1, 618 steps, 1423 s, B's largest radius 7.8e-10, ‖I − R G_slow‖ ≤ 1.1e-9; its lemma S at rp 0.075 has contraction 0.8521 and Λ 0.5001 | as forecast (ρ₆ₐ ≈ 0.16, 607 steps, ≤ 0.05, ≤ 0.07, 30 min) |
| `swap` | exit 0 (caught): the backward flow fails, step size underflow | as forecast |
| `partial` | exit 0 (caught): G_slow is 17 × 23 | as forecast |
| `Bscale` | exit 0 (caught): ρ₆ₐ = 5.44 ≥ 1 | MISS: forecast exit 3, ρ₆ₐ about 0.8 (ρ₆ₐ is not linear in the fast rows) |

Step 5 (`xc/step5.out`): every verdict as registered. `controls_fallback` 0 (CONTROLS ALL AS EXPECTED),
`recheck_fallback` 0 with the same margins, `recheck_fallback_mutate` 1, `hier_mutate_hier_fallback` 1 ((a7) True, (b7)
False), `hier_mutate_mpzero_fallback` 1 ((a7) False, (b7) True), `corner_d2_main` 0 (0 of 128 outside, 5.3e-16),
`corner_d2_fallback` 0 (0, 7.5e-15), `corner_d2_w0`, `_chart`, `_lin2` 1 (32, 20 and 128 outside),
`corner_d2_mutate_mid` 1 (1.0e-3 against the bar 1e-6, every entry inside), `sets` 0 (HOLD: (2) slack +1.9e-14 in A,
(3) the same chart, h 1e-15 ≤ 1e-14, w 1e-30, 1e-32, 1e-33 ≤ 1e-29, 1e-31, 1e-32), `sets_selftest` 0 (`centre` and
`six_a` fail).

What the runs establish, with X_c the fallback box: the point certificate on X_c (certified, assuming Braaksma's
theorem through lemma FP(7)); (H1) from `I360-win2/m7_stage3/`; (H2), the covering on p̂ ± 2e-14 and X_c inside it;
(H3), lemma 6a(7) on the main box's export, which covers X_c. So Theorem A(7) holds on X_c by these runs, assuming
Braaksma's theorem. The M = 7 lemma runs and the checks added here have not been reviewed independently.
