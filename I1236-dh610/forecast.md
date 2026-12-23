# Forecasts (written before each run)

## Build of hp into venv-1236 (2026-12-23 00:19 UTC)
Release build, CARGO_BUILD_JOBS=3, nice 19, load ~25 on 20 cores. Notes record 15-51 min for multishoot 5.3.2 builds
with a 6-15 GB peak. Forecast: 35 min (range 20-80 min, the machine is loaded), peak under 16 GB.
Pass: build.sh exits 0 and prints "hpkernel ... multidouble ...".

## Build outcome (scored)
Forecast 35 min (20-80). Actual: 00:19 to 05:27 UTC, exit 0, 5 h 8 min. rustc ran at nice 19 beside a load of ~24 on 20 cores
(24 min of CPU in the first 1 h 54 min). Wrong by a factor of 8 because of the load, not the build's size.

## M 32 runs (2026-12-23 05:30 UTC), 1 thread each (RAYON_NUM_THREADS=1), nice 19
- complexd_check rot,real at M 32 (fixture: Newton from the f64 D 4 state, ~12 dense dd steps of 8.2 s Jacobian at 8 threads):
  forecast 30 min under this load. Pass: exit 0, real and rot checks pass (P1: real rows bit for bit, imaginary rows 0).
- s9_check KD2 at M 32: columns dd 8.2 s at 8 threads -> ~70 s x load factor; dense Jacobian + LU ~60 s; four factors.
  Forecast 25 min. Pass: clean error within 10 kappa max(rho); gdefect control > 100x; lo control > 1e3x and within 10x of f64's.

## Forecast for step 6: Newton at D = 3.5 + i/16 (written 2026-12-23, before the run)
Source: `forecast_delta.py 3.5 0.0625 0.25` (14 real-axis M 96 rows of delta_dd_lowD.csv, D 3.25..3.7; polynomial fits of
degree 4-9; la.polyfit). Degree 9, spread over degrees 7-9 in brackets:
Delta 3.42279092 [4.5e-7], D' 0.413009 [2.1e-5], D'' -2.60918 [8.1e-4], D''' 11.391 [3.0e-2].
Formula Delta(D+i eta) = Delta - eta^2 D''/2 + i(eta D' - eta^3 D'''/6), eta = 1/16:
  Re = 3.4278870, Im = 0.0253496.
The error of the formula is the dropped terms: eta^4 D''''/24 = -3.9e-5 in Re (D'''' about -61), and in Im about 3.3e-6
(eta^5 term, from the degree-9 fit through eta^5: Re 3.4278482, Im 0.0253529). The derivatives' spread adds 2.5e-6.
The error bar used is 1e-4 (about 2.5x the first dropped term): a spread over truncation of the series, not an enclosure.
Pass: |Re - 3.4278870| <= 1e-4 and |Im - 0.0253496| <= 1e-4.
Time (M 96, 2 threads, nice 19): scored after the M 32 timing; 4 dd Jacobians at about 25-30 min each at 2 threads on an idle
machine, so 2-4 h under this load. Result: max|F| <= 1e-26 after 3 Newton steps from the series prediction.

## Rebuild after the port of 37da2258, d61cc229, 9ee0702b (2026-12-23 06:05 UTC)
Release build (fat LTO), taskset 0-3, nice 19, CARGO_BUILD_JOBS=3, same target dir (dependencies cached; only hpkernel
recompiles). CPUs 0-3 are now mine alone (the walk is on 4-19). Forecast: 45 min (range 20-150), peak under 16 GB.
Pass: build.sh exits 0 and prints "hpkernel ... multidouble ...".

## ND at M 32 after the port (started 2026-12-23 10:18 UTC)
Command: s9_check.py --M=32 --tests=ND --legs=0.03,0.0625 --nterms=8 --conj=1 with fc = pre-port pilot Delta
(3.4462414119554861 - 0.0095963327698597 i), fc_err 1e-10 (a comparison against the pre-port kernel, not an error bar).
Forecast: exit 0 in ~250 s (4 threads, beside the walk); end |F| about 1e-30; Delta equal to the pilot to <1e-24;
conjugate control within 1e-24; quadratic check finds the steps 6.13e-12 -> 5.5e-24 (ratio of |F1|/|F0|^2 ~ 0.15).
Controls to run after: --mutate=1, --mutate=2, --mutate=3 each exit 1.

## ND at M 96, D = 3.5 + i/16 (started 2026-12-23 10:36 UTC)
Command: s9_check.py --M=96 --state=hp/data/lowD_states/lowDhm_D3.5000_M96.npz --tests=ND --legs=0.0625 --nterms=8 --conj=1
--fc_re=3.4278870 --fc_im=0.0253496 --fc_err=1e-4, 4 threads under taskset 0-3 nice 19.
M 32 measured after the port (nd_m32_post.log, 2 legs, 449 s beside the walk): each leg 35 s blocks, 4 steps x 33 s.
Scaling by (96/32)^3 = 27 on the blocks (16 blocks, not 10): about 15-25 min for the blocks and 4 steps of 15-25 min
each: 1.5-2.5 h for the one leg (beside the walk). By the task's rule (more than 90 min -> M 64) this is borderline;
there is no stored M 64 state at D 3.5 (M 80 and M 96 are), the cap is 17:00, so M 96 runs with a stop rule: if
the first factor's blocks take more than 45 min, stop it and run M 80 (stored) instead, and say so.
Forecast result: max|F| <= 1e-26 at the end (M 32 reached 2.2e-30; at M 96 the floor is higher, say 1e-28),
|F_k+1|/|F_k|^2 <= 1e3 on steps above 1e-18, Delta within 1e-4 of 3.4278870 + 0.0253496 i (a spread over series
truncation, not an enclosure).

## Rebuild for the ordered factor (2026-12-23 10:52 UTC)
Release build (fat LTO), taskset 0-3, nice 19, CARGO_BUILD_JOBS=3, same target dir, one change in python.rs. Beside one
ND M 96 run (4 threads) on cores 0-3, the walk off cores 0 and 1. Forecast: 50 min (range 25-150); the previous
build took 3 h 54 min while rustc got 34% of a core, so the range's top is that case.

## Scores (2026-12-23 10:52 UTC)
- Rebuild after the port of 37da2258, d61cc229, 9ee0702b: forecast 45 min (20-150). Outcome: started 06:04, exit 0 at
  about 09:58 UTC (3 h 54 min, build2.log). Wrong by a factor 5 and outside the range: rustc's single-threaded fat-LTO
  phase got 34% of a core at nice 19 beside the walk's load of 24-57, until t5 moved the walk off cores 0 and 1
  (about 09:19), after which it ran at about 0.9 core. The forecast treated the machine as idle.
- ND at M 32 after the port: forecast exit 0 in ~250 s. Outcome: exit 0, 449 s (load); end |F|max 2.2e-30; quad
  ratios 0.15, 0.15 as forecast; conjugate control |Delta' - conj Delta| 0 (forecast < 1e-24); Delta equal to the
  pre-port pilot in all 20 printed digits (forecast < 1e-24). Controls --mutate=1,2,3 each exit 1 as forecast.

## ND at M 96: outcome, and ND at M 80 (2026-12-23 11:52 UTC)
M 96 run (started 10:36, nd96/nd96.log): base factor blocks 1864 s (forecast: stop rule 45 min; passed), eta = 0 control
ok (Delta moved 0.00), series ratio 3.85, predicted first step 1.85e-07. Then the first Newton step's factor at the
predicted state raised "non-finite pivot (NaN) at column 388" (exit 1). Cause not a solver defect: the residual at the
lifted base state at eta 1/16 is 2.4e135 in interval 5 (linear in eta up to 0.055, 0.09 max; NaN from 0.07), at M 96
only; M 80's is linear to 1/16 (diag_eta.py, diag_eta2.py). A second leg at M 96 would take about 5 h; not run.
ND at M 80, state data/lowD_states/lowDhm_D3.5000_M80.npz, one leg to Im D = 1/16, 8 terms, same forecast of Delta
(3.4278870 + 0.0253496 i, error 1e-4, a spread over series truncation, not an enclosure; the same as for M 96).
Forecast: base blocks 1100 s (range 800-1900), 4 factors in all, about 1.7 h in all (range 1.2-3); exit 0;
max|F| at the end <= 1e-26, quad ratios <= 1e3, eta = 0 and conjugate controls ok. If the residual at the predicted
state is non-finite again, the run fails the same way and the cause is the evaluation, not the solve.

## ND at M 80, Im D = 1/32 (written before the run, started per nd80b/start)
The M 80 run at 1/16 died at its first Newton step (exit 1, 12:26): the factor at the predicted state raised a NaN pivot,
after a finite base at eta 1/16. At M 96 the residual at the lifted base state is linear in eta to 0.055 and 2.4e135 in
interval 5 at 1/16 (diag_eta2.py); the horizon series is a candidate (its terms grow once the matching node is outside
the radius at complex D), not yet shown. So the leg is halved: Im D = 1/32, below M 96's threshold.
Source: `forecast_delta.py 3.5 0.03125 0.25` (the 14 real-axis M 96 rows, degree 9, formula through eta^5):
  Re = 3.4240625, Im = 0.0128487 (degree 9; spread over degrees 7-9 is 9e-7 in Re, 8e-7 in Im; the first dropped term of
  Re, eta^4 D''''/24, is -2.4e-6 and is included). Error bar 1e-5, a spread over truncation, not an enclosure.
Run: M 80, state lowDhm_D3.5000_M80.npz, one leg, 8 terms, same checks. Forecast: base blocks 1050 s, series about 5 min,
4 factors, exit 0 at about 14:00 UTC (range 13:40-15:00); max|F| <= 1e-26; the predicted first |dz|/|z| near 5e-9
(the 1/16 value 1.77e-7 times 2^-8 for the eighth-order term); quad ratios <= 1e3; Delta within 1e-5 of the forecast;
eta = 0 and conjugate controls ok. M 96 at 1/32 follows only if this one ends by 14:15.

## Score of ND at M 80, Im D = 1/32, and a diagnostic at M 48 (2026-12-23 13:45 UTC)
M 80 (nd80b/nd80b.log): base blocks 1022 s (forecast 1050), eta = 0 control ok, predicted first |dz|/|z| 3.0e-10
(forecast 5e-9: my arithmetic, 2^-9 not 2^-8 on the 1/16 value). Newton: step 1 |F| 1.83e-8 |dz|/|z| 6.25e-4;
step 2 |F| 4.26e-9, |dz|/|z| 8.09e-4 (floor rule ends it); end |F|max 5.95e-9 (bound 1e-26), quad ratio 1.3e7 (bound 1e3):
ND FAILS. Delta = 3.4240625531169723 + 0.0128486756743519 i, forecast 3.4240625 + 0.0128487 i: dRe 5.3e-8, dIm -2.4e-8,
inside the 1e-5 error bar. Forecast wrong: exit 0 and |F| <= 1e-26 expected; Delta right, floor of |F| at about 5e-9.
Not evaluation noise: diag_noise.py at the base state, eta 1/32: same input twice bit-equal; the directional derivative
of F along a random direction is 1.2-1.3e4 for steps 1e-16..1e-8 and F is smooth to 1.4e-17.
Diagnostic: ND at M 48, state lowDn_D3.7000_M48.npz (D 3.7), eta 1/32, 8 terms, no forecast of Delta (fc_err 1 is a
placeholder; the Delta pass line is not read). Question: is the floor a property of M 80 and D 3.5, or of eta/32 in general.
Forecast: about 25 min; one of (a) |F| reaches <= 1e-26 with ratios <= 1e3 (then M or D matters; 55%) or (b) a floor near
1e-9 as at M 80 (45%).

## Jacobian consistency at M 80, eta 1/32 (diag_jac.py, 14:05 UTC, written before the run)
The M 48 diagnostic could not run: the small stored states lack `segs` (KeyError, exit 1); M 80 is the smallest at D 3.5.
Test: solve J x = (F(z + e d) - F(z - e d)) / 2e, e = 2^-27 in double-double, d random, with the dd factor at z; x must equal d.
Forecast: at eta 0 max|x-d|/max|d| <= 1e-9 (about 40 min for both factors, 2 x 17 min). The control, LU(0) on FD(1/32),
must be off by >= 1e-4. At 1/32 the error is the unknown: if J is the derivative of F it is <= 1e-9 (then the floor lies
in the step, not in J); if the floor of 5e-9 comes from J, it is >= 1e-5.
First diag_jac run (eps 2^-27, 14:08 UTC) stopped: at eta 0, where Newton converges, x differs from d by 1.79 of max|d|
(tail 1e-5), so the test as written does not show consistency; the FD truncation error times the solve's amplification
is the likely reason. Rerun with eps 2^-45, 2^-40, 2^-35 in one session (log diag_jac.log). Forecast: eta 0 error
<= 1e-6 at 2^-45 and decreasing with eps over the three; if it does not, the test is not usable and I will say so.

## Findings from the diagnostics, and ND at M 80 in three legs (written before the run; time from nd80c/start)
diag_jac.log (M 80, D 3.5, dd factor of the staircase, x = J^-1 [(F(z+e d) - F(z-e d)) / 2e], d random): at eta 0 the error
max|x-d|/max|d| is 2.6e-11, 2.7e-8, 2.7e-5 for e = 2^-45, 2^-40, 2^-35 (falls as e^2, the FD truncation); at eta 1/32 it is
3.8e-8, 3.9e-5, 4.0e-2 (also e^2, 1400x larger). Control, the eta 0 factor on the eta 1/32 FD: 3.1e6, so the test can fail.
So J is the derivative of F at eta 1/32 and F is about 1400x more nonlinear there than at eta 0.
diag_ks.py: the blow-up of the lifted state's residual at M 96, eta 1/16 (2.35e135) is the same for ks 4..32: not the horizon
series. diag_kt.py: it changes with kt (36: 2.35e135, 42: 7.2e12, 48: 1.3e75, 24 and 30: NaN at eta 0.03) and not with kc 60..160:
it is the Taylor terms of the interval integrator, as in December's M 256 finding (finite only for small Im D).
The first Newton step at 1/32 had |dz|/|z| 6.25e-4 where the series predicted 3e-10, so the predicted state is off by about
6e-4 and outside Newton's basin. Hypothesis: the series in eta of 8 terms is not accurate at a = 1/32 at this state.
Test: three legs 1/128, 1/64, 1/32 (8 terms each). The prediction error should scale as a^9 (6e-4 / 4^9 = 2e-9 at the first leg).
Forecast: each leg's Newton reaches |F| <= 1e-26 in 2-3 steps with quad ratios <= 1e3; the last leg's Delta equals the
single-leg 3.42406255312 + 0.01284867567 i to 1e-8 (the single leg's own error is unknown, so this is a consistency
check, not a test of that value); about 15 min per leg with factors of 275 s: 45-70 min. If a leg again floors, the
hypothesis is wrong and I stop there.

## Score of the rebuild for the ordered factor (build3, 10:52 -> 15:15 UTC)
Forecast 50 min (25-150). Actual 4 h 23 min: rustc got about 50% of a core under load 25. Wrong by 5x, outside the range; same
cause as the first two builds (nice 19 beside the walk).

## P1 at M 32 after the ordered factor (written before the run, started per p1c_m32.start)
Forecast: real passes bit for bit (< 1e-25) with its mismatched-ordering control firing; rot, pred, newton, cont as before;
cr: December had 1.158e-20, forecast: it also passes now, since it is the same pivot-tie mechanism (not checked, so it may
not). Time: a few minutes (load 25).

## Score of P1 at M 32 after the ordered factor (15:37 UTC, p1c_m32.log, exit 1)
rot PASS; real PASS, worst 0.000e+00 (bit for bit; controls 1.0 and 1.73e-3): forecast right. pred PASS (6.01, 5.00). cont PASS
(6 steps, |F| <= 1e-29). cr FAIL 6.704e-21 (December 1.158e-20, same k = 5), newton FAIL (last |dz|/|z| 4.96e-28 > 1e-28;
December 3.05e-28): both failed in December for the dd solve's forward error (t5's 13:58 post), so they are not new.
Forecast for cr (passes) was wrong. diag_cr.py (per order, Re and Im seeds with the interleaved and the real-first factor):
cr 1.1e-25, 2.2e-24, 2.7e-23, 3.2e-22, 6.7e-21 (interleaved) and the same to 10% with the real-first factor, while the two
factors differ from each other by 6e-28..1e-21 (k = 1..5). So the pivot ties are not cr's cause; cr grows 20x per order as in
December, from the solve's forward error carried through the series.

## Score of the D fix and S checks at M 32 (16:15-16:25 UTC)
D after df2c1566: PASS, |dz|/|e| 1.000000, |dz+e|/|e| 1.06e-4; D2 passes, falls 1.1e-4..1.1e-8 with r; `--dmut=1.05` exits 1
(1.050000). Cause of the old D failure: dd_norm is a max norm (checked: dd_norm of a uniform vector equals np.abs(x).max());
the ratio to np.linalg.norm(e) of a 2562-vector is 1/29.2 = 0.0342, as read.

## Score of ND at M 80 in three legs (nd80c, ended 17:00 UTC; the conjugate control still running)
Forecast: each leg 2-3 steps to |F| <= 1e-26, quad ratio <= 1e3, last Delta within 1e-8 of the single leg's. Observed:
leg 1 (0 to 1/128) 2 steps, |F| 4.2e-28, predicted first |dz|/|z| 1.04e-15, observed 1.40e-15. Leg 2 (1/128 to 1/64) 3 steps, |F| 1.04e-29,
predicted 9.97e-16, observed 1.41e-15. Leg 3 (1/64 to 1/32) predicted 5.77e-13, observed 1.62e-8 (3e4 x), steps 2, |dz|/|z|
1.62e-8 twice while |F| fell 4.9e-11, 8.8e-17, final 1.5e-18; floor rule ended it; quad 3.6e4. Delta at the end
3.4240625531115588336 + 0.012848675680940203184 i, the single leg's 3.4240625531169722827 + 0.012848675674351868777 i differ by
5.4e-12 and 6.6e-12 (forecast within 1e-8: right). The fixes: legs help (|F| 6e-9 -> 1.5e-18) but not to the bar. Pivots of the
base factor: max 3.5, 5.7, 61 at 0, 1/128, 1/64: the matrix changes a lot between 1/64 and 1/32. Wrong in my forecast: leg 3.

## Control of cr and the Newton floor on main's real solver (t5's 16:30 order; written before the run)
Real Newton from the M 32 D 4 state moved 1e-6 relative: forecast last |dz|/|z| 1e-28..5e-28 (the complex run's 5e-28 and
December's 3e-28 are the same floor), so the real solver misses the 1e-28 bar by the same factor.
cr's analogue: the real series against the series from another valid LU of the same matrix (interleaved doubled at Im D 0):
forecast 1e-27 at k = 1 growing 15-30 x per order to 1e-22..1e-21 at k = 5; against the real-first LU exactly 0.0 (bit
equal, the `real` check). cr itself at Im D 0 for the interleaved layout 4.3e-26..2.9e-21 (December's), for the real-first
layout: no forecast (the doubled matrix is two copies of the real one there, so 0 or 1e-30 would be possible).
Control: series of a state moved 1e-12: >= 1e-12 at every k.

## Score of the control on main's real solver (diag_real.log, M 32, D 4; diag_blocks.log, diag_blocks2.log)
Newton floor: forecast 1e-28..5e-28 for the real solver. Observed 2.9e-28..4.7e-28 (last four steps), and the doubled system at Im D 0
prints the same numbers to every digit. Right.
Series: forecast real vs the interleaved LU 1e-27 (k = 1) to 1e-22..1e-21 (k = 5), observed 2.9e-28, 5.6e-27, 1.2e-25, 2.7e-24, 1.2e-22
(a factor 20-40 per order): right to a factor of a few at k = 5. Real vs real-first LU: 0.0 at all k, right. cr, interleaved
and real-first: forecast "0 or 1e-30 possible" for real-first; observed 4.8e-26 .. 6.2e-21, the same as interleaved. Wrong:
cr is 160x (k = 1) to 50x (k = 5) larger than the real solver's own two-LU spread, so cr is not the dd solve's forward error alone.
diag_blocks: the doubled Jacobian at Im D 0 has Jri = Jir = 0 and Jrr = Jii in every hi word; the lo words of Jii differ from Jrr's
in 142177 of 1640961 entries, up to 2.68e-28 (entries of |hi| <= 2.4). Where: interval diagonal blocks 0.7e-30..9.5e-30,
rising with the interval, and 2.7e-28 in the rows of the last interval times the 64 horizon unknowns. Solve with Jii vs Jrr (dd LU
each, same b): 1.9e-27; the same with Jrr's entries moved by 1e-30 of themselves: 1.7e-29. So the difference is 100x what noise
of 1e-30 relative does, and it sits in the horizon block (the series ported in 732c1ad9).

## Score of diag_blocks3 (Jacobian error against the octo-double Jacobian, M 32, D 4, 353 s for jacobian_o)
Forecast (written after diag_blocks2): if the horizon block's 2.7e-28 is dd rounding, both Jrr and Jii are that far from the octo
Jacobian and Jii is not worse than Jrr; if Jii is defective it is much worse in that block. Observed: max error Jrr 2.99e-28,
Jii 2.80e-28, the same row-group x column-block pattern: 0.1e-30 .. 9e-30 in the interval blocks, 299e-30 and 280e-30 in the
last interval's rows x the horizon unknowns. Right: the Im quadrant is as accurate as the real solver's own J.
