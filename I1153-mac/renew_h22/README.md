# I1153-mac/renew_h22: the h22 walk's chart renewal, its driver, lane scripts, checks and stub test

Machine: written on the coordinator's Mac (M5 Air), to run on mm5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. march_rn.py's --at_z1 and --chart_from are in main b9e24d62.

# renew_h22: a chart renewal for the h22 walk, its driver, lanes and stub test

Machine: mm5 (the walk's folder `I1153-mm5/frontier/h22` of the raw clone `~/Source/raw-1274`). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Written on the M5 Air; nothing here has run on mm5 or on a
real kernel yet.

## Why the walk needs a new chart

The tilted chart on the valley segment [0.005, 0.02] is x = ξ + h(θ) β(ξ), β = 16 s²(1 − s)². In it the p and m
equations divide by x − c − ω x_θ and x + c − ω x_θ (hp/src/model.rs 1009–1010; the kernel forms
W = x (x − c − ω x_θ) at 1086–1088 and divides every Taylor coefficient of p by W at the step's start, `iw0 = 1 / ww[0]`).
The margin is min over the plan's points and angles of c − x + ω x_θ (hp/i1153/pilot.py 140, `mg = d + omega*hp_*be`;
renode.py `Profile.evaluate` gives the model margin from a spline of the old chart's march, 110–120). It is −W/x: how far
the chart's ξ lines are from being characteristics of p.

h is fixed when the chart is made, and c − x along the valley grows more negative as D falls: min(c − x) went from
−2.428e-3 (W13) to −2.603e-3 (W58). So the kept chart's margin falls by 7.3–7.9e-6 per point (4.714e-4 at W13,
1.294e-4 at W58). Its zero, extrapolated through W48, W53 and W58 (parabola, exact arithmetic), is at point 74.2, about 16
points past W58 (line through W57 and W58: 74.4).

As the margin falls, the zero of W comes closer to the real ξ path. The series' radius shrinks, and the plans grow: own
plan steps 1834 at W10 (margin 4.93e-4), 3050 at W56 (1.45e-4), and 393 + 32.0/√margin fits W33 and W45 to 1%. At margin
0, W vanishes on the path: the p equation is singular there, the march's coefficients are not finite, and the solve fails
(pilot.py stops on a non-finite |F| at 550). B1 only gates builds. It has failed at every point since W23 (B1 needs
0.8 eps0 = 4e-4; W22 had 4.050e-4, W23 3.976e-4), which is why the lanes copy starts, at 3–4 Newton calls a point
instead of one. These last two statements come from the code and the records, not from a run at margin 0.

## Design

Renewal at N = 60, the first point not started (W57 = 58 and W58 = 59 are in flight). The anchors are the points
N−6 .. N−1 = 54 .. 59 (W53 .. W58). The build of N reads N−2 .. N−5, the walk check of N (chk_rp_b.py, the sixth
difference d6 over N .. N−6, bar 5e-11) reads N−1 .. N−6, the build of N+1 reads N−1 .. N−4, and Δ0 reads N−2 .. N−4.
So six anchors are re-solved.

May a build mix two charts? The code allows it: `start_state` and `in_layout` check only M, the nodes and distinct D, and
KEEP compares Z1 only (chart_from_check.py case 7b builds from a Z1 on another chart than Z2..Z4 and passes). The
numbers forbid it. A state on the other chart has |F| about 3e-4 there (the three trials' starts) and Δ 4.5e-9 off. The
cubic's weights 10, −20, 15, −4 carry that offset into the start, and d6 sees 4.5e-9 at weight 1, 90 times its bar. So all
six anchors go on the new chart, and lane_a6.sh and lane_b6.sh refuse a build whose four states differ in h or h'.

Each anchor is put on the new chart from its own converged state, at its own D, with no extrapolation:

    design at N−1:   march_rn.py --build OUT Z1 - - D(N−1) --at_z1 (fresh h at eps0 5e-4, plan made at the state)
    re-chart N−2..N−6: march_rn.py --build OUT Zk - - D(k) --at_z1 --keep_chart --chart_from C

C is the design's npz. Both flags are new in hp/i1153/march_rn.py on branch lowd/i1153-renew (ed81a351), with their test
hp/i1153/chart_from_check.py. The new chart's three trials (W13, W16, W19) gave a model margin of 5.93e-4 (1.19 eps0)
with no raise, so the design's B1 is met by a margin of about 1.9e-4.

## Bars, written before any run

| step | bar | source |
|---|---|---|
| design | --mutate sign and zero exit 1 with B1: FAIL; build exits 0; build_gate.py: B1 ≥ 0.8 eps0, min x_ξ ≥ 0.2, B2, state 0 max\|F\| ≤ 1e-3; log says "(plan predicted state)" | march_rn.py, build_gate.py |
| re-chart (5) | controls sign, zero (B1: FAIL) and keep (KEEP: FAIL); build_gate.py --keep | as the lanes' builds |
| solve (6) | converged, reason tol or floor, max\|F\| ≤ 1e-26 | the walk's tol |
| plan check | point_check.sh rc 0: own-plan \|F\| ≤ 1e-20, stored plan within 10× | planchk |
| one chart | chart_same.py on C and the six: same h, h', M, nodes, orders, plan; old vs new at N−1 must differ | chart_same.py |
| O1 smooth | \|d5\| ≤ 5e-11 of the offsets δ(K) = Δ_new − Δ_old over the six anchors | the walk's d5: rms 1.8e-12, max 4.95e-12 (W10–W56) |
| O2 size | 2.2e-9 ≤ δ(K) ≤ 9.2e-9 at each anchor | trials +4.375e-9, +4.580e-9, +4.4725e-9, widened to ½ least, 2× largest |
| install | new lane_tools.py answers as the old for 0..N−1 with no map; with the map, json K gives the renewed records | lt_equiv.py |
| first new point (each lane) | build passes B1, B2, KEEP; walk check yes against the renewed anchors | lane_b6.sh / lane_a6.sh |

O2 is an estimator range from three trials, not an enclosure. A failed bar stops the renewal (renew_stop.txt), and the
lanes stay stopped.

## Controls that must fail

- In the build: --mutate sign, zero (B1) and keep (KEEP), each run before the real build.
- chart_same.py --mutate (one ulp in h[0]) on the renewed states, and old against new at N−1.
- offsets.py --plant 6e-11 (O1), --mutate window (O2) and --mutate mixed (anchor N−6 from the old chart).
- lt_equiv.py --mutate (Δ0 moved by 1e-40).
- The first new point of each lane (FIRST_CTL=1): chk_rp_b.py with --plant ±6e-11 (sign of d6, so |d6 + J| > 5e-11), and
  chk_rp_b.py with LANE_MAP missing point n−6, which then reads its old-chart record. Each must print no.

## Files

| file | what it is |
|---|---|
| renew.sh | the driver: steps 0–7, DRY=1, UTC log in chart2/renew.log, stop on any failed bar, reruns skip what passed |
| lane_tools.py | the walk's lane_tools.py plus chart_map.txt (LANE_MAP): jpath(K) returns the mapped record |
| chart_same.py | same chart for a list of states (--no_segs: h and h' only, the plans may differ by lane) |
| offsets.py | δ(K) and bars O1, O2 |
| lt_equiv.py | the new lane_tools.py equals the old with no map |
| lane_a6.sh, lane_b6.sh | lane_a5/b5 plus the one-chart guard before each build and the FIRST_CTL controls |
| renew_test.sh | 26 cases against stub interpreters, with the walk's own build_gate.py, chk_rp_b.py and lane_tools.py |

## Commands on mm5

The driver needs march_rn.py of branch lowd/i1153-renew, in a worktree beside choptuik-1153q:

    git -C ~/Source/choptuik-large-d fetch origin main
    git -C ~/Source/choptuik-large-d worktree add --detach ~/Source/choptuik-1153r b9e24d62
    # kernel and interpreter: venv-1274 (hp 65bdff00), as the lanes use

Stop the lanes after W58 (lane_stop.txt), wait for W57 and W58 to finish and pass, then:

    DRY=1 bash renew_h22/renew.sh 60            # prints every command
    bash renew_h22/renew_test.sh                # the stub test, 2 min
    nohup bash renew_h22/renew.sh 60 > renew.out 2>&1 &
    START_LANES=1 bash renew_h22/renew.sh 60    # after RENEW yes: starts lane_b6.sh B 10 60 and lane_a6.sh A 10 61

## Test result (M5 Air, venv-1153's numpy, the walk's tools from origin/main of the raw repository)

    REAL=<raw>/I1153-mm5/frontier/h22 bash renew_test.sh ~/Source/venv-1153/bin/python

26 cases judged as expected, exit 0, in 128 s. The deciding lines:

    ok  the renewal passes (map, lane_tools.py installed, 23 march calls, 6 solves, 20 from C, offsets and controls): RENEW yes ...
    ok  DRY=1 prints every step, runs nothing: RENEW dry: every step printed, nothing run
    ok  a solve that stops at it_max: RENEW no point 56: FAIL converged False reason it_max ...
    ok  the rerun skips the six builds and the three solves that passed, runs W55, W54, W53: RENEW yes ...
    ok  a solved state one ulp off the chart: RENEW no the renewed states are not on one chart: differ ...
    ok  an anchor's Delta 6e-11 off the smooth offset: RENEW no offsets: d5 of the offsets +6.000e-11 (bar 5E-11) ...
    ok  lane_b6.sh: W59 built on the new chart, walk check yes, both controls no: yes ...
    ok  lane_b6.sh: Z1..Z4 on two charts stop the lane: STOP, the four build states of W59 are not on one chart ...
    ok  lane_b6.sh: a walk check that cannot see the old chart stops the lane: STOP, W59's walk check passed with point 54 ...

The stubs plant the walk (Δ quadratic in K), the offset (4.5e-9 + 1e-12 K) and the kernel; the gates, the walk check
and the map are the real code.

## Cost

| item | time |
|---|---|
| 23 build calls (6 builds, 17 controls) at 4 threads | about 20 min |
| 6 solves, two at a time at 10 threads, about 1 call + chords each (trials: 2,263–2,339 s) | about 2.1 h |
| point_check.sh and the checks | about 6 min |
| lanes stopped | about 2.5 h, 6 anchors re-solved |

The copy starts take about 7,900 s a pair of points now (W56: 4 calls, 10,415 s), built starts about 2,500 s. The renewal
is repaid about 3.3 h after it starts, after 3 new points. The new chart's margin falls about 8e-6 a point from about
5.9e-4, so B1 holds for about 24 points (to near W83). Over those 24 points: about 10.8 h with the renewal, 26 h with
copies (−58% of time, an estimate from the rates above), and the old chart cannot go past about point 74 at all.

## The chart dependence of Δ (4.5e-9): what it is and how to test it

The plan is not its cause. A plan change moves Δ by about its gain times the own-plan |F| (the walk's Newton shifts are
about 0.03 |F|), and the checked points have own-plan |F| ≤ 1e-20: W53–W56 8.9e-27 or less after R4's replan (planchk;
before it the stale plan of W43–W52 went from 1.3e-25 to 4.96e-20, and W52's failure led to R4). The three trials on the
new chart were not plan-checked, so the test below includes that check. What is left is the θ truncation at M 320, which a chart changes since the solution's θ dependence at fixed ξ
differs between charts, or a Δ that depends on the chart at every M (a defect).

The size fits truncation. The M 320 → 384 change of Δ, on the re-noded charts, doubles about every 0.002 in D
(−3.97e-9 at D 3.028, −7.26e-9 at 3.026, −1.38e-8 at 3.024, −2.73e-8 at 3.022; hp/data/delta_tilted_lowD.csv).
Extrapolated to D 3.0103 that is about 1e-6, so 4.5e-9 would be under 1% of it. That trend is from other charts and is not
a measurement on the tilted chart.

The cheapest decisive test: point W19 (D 3.0103125) on both charts at M 384. Start from exact resamples of the two
converged M 320 states (rs_exact.resample_z, h and h' zero-padded, as I1153-dh610/rn384/build_seed_rn.py), each with its
own plan, solved to max|F| ≤ 1e-26 and point-checked. Compare δ(384) with δ(320) = +4.4725e-9.

- Truncation: |δ(384)| ≤ 0.5 |δ(320)|, and each chart's |Δ(384) − Δ(320)| is at least |δ(320)|.
- Something else: |δ(384) − δ(320)| ≤ 0.1 |δ(320)|.
- Between the two: add M 256 on both charts (about 0.6 of M 320's cost) to fix the convergence rate.
- Control: the same chart solved twice from two resamples gives δ = 0 to 1e-20.

Cost on mm5: a full Jacobian at M 384 is 3,373 s (pilot.py's docstring), 1.83 times M 320's. At D 3.022 an M 384 solve
went 3.6e-4 → 1.9e-7 → 1.8e-13 in two calls (dh610, 6 threads, 5,225 s and 4,708 s). With chords from 1e-5, one call and
chords is about 5,000 s a chart, two calls about 9,000 s. Both charts at once, 10 threads each: 1.4–2.5 h with both lanes
stopped. It needs no new code beyond the resample script.

Logs here: renew_test.out (the run above) and renew_dry_test.log (case 2's DRY log, on the planted walk).
