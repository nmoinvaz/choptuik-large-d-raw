# D 3.010875 (M 320, nh chart, step 1.25e-4 from 3.0110): forecasts, written before the build (10:14 UTC 11 Dec 2026)

Order (t5, 09:51 UTC): 3.01075 stopped at the gate after call 3 (|F| 9.15e-3 -> 5.33e-3, a cut of 1.72 < 3x), so halve the step: D 3.010875, the parabola seed through 3.0110r, 3.01125r and 3.0115r, the same recipe (`--delta0 quad --hold_k 60`) and stop rules (gate 1.5e-2 on the start; it_max 8; floor_cut 10; gate 1e-3 after 3 calls; 6 h), then the last-D replan on its own plan.
Spacings 1.25e-4, 3.75e-4, 6.25e-4: P3 = 2.93e-11 (3.0110: 1.25e-10; 3.01075: 9.375e-11). Delta at 3.01075 is not converged (2.0764186114 after 3 calls, |F| 5.33e-3), so no gap is taken at 3.01075.

## The two Delta extrapolations (from the converged 3.0115r, 3.01125, 3.0110)

1. The parabola: Delta0 = **2.0783652208** (2.078365220781720854).
2. The exponent extrapolation: the gap L - formula_L by midpoint, -0.004846 (3.011375), -0.005016 (3.011125), widening about 0.75 per unit D, so at the midpoint 3.0109375 **-0.005157 (-0.005140 to -0.005175)**; solving for Delta(3.010875) given Delta(3.0110): **2.0783653** (gap -0.00513: 2.0783646578; -0.00517: 2.0783656079). It lies +8e-8 above the parabola's.
3. Converged Delta forecast: **2.0783651 (2.0783643 to 2.0783653)**. Delta0 - Delta forecast 1e-7 (-1e-7 to 1e-6): 3.0110 gave +1.6e-7 (K 1301 per P3), 3.01075 is at +4e-6 after three calls but not converged.

## Build and start

K3 = start |F| / P3: 9.85e6, 1.0175e7, 1.294e7, 1.739e7, 5.41e7 (3.0110), 1.05e8 (3.01075). Only one spacing halves, so the P3 scaling holds; K3 itself keeps rising (x1.9 last step): 1e8 (5e7 to 1.5e8).
4. Start |F| = **2.9e-3 (1.5e-3 to 4.4e-3)**; the gate 1.5e-2 passes with p 0.97.
5. Plain parabola control (`--hold_k 0`): 1e12 (1e11 to 1e14) (3.0110: 1.55e11; 3.01075: 1.36e14). HOLD max change 5e-3 (2e-3 to 1e-2) (3.01075: 9.9e-3). Margin 5.98e-4 (5.95e-4 to 6.00e-4). min(c-x) -2.4e-3 (-2.3e-3 to -2.5e-3). Plan on the predicted state 1900 (1750 to 2000) (3.01075: 1965).
6. The horizon block (m, k about 160) holds the maximum, p 0.7.

## Solve (calls: |F| after each, with range)

3.01075 went 9.8e-3 -> 1.83e-2, 9.15e-3, 5.33e-3 (c 190, 27, 64); 3.0110 went 6.76e-3 -> 2.07e-2, 2.12e-3, 4.80e-5, 1.51e-6; 3.01125 went 4.08e-3 -> 1.07e-3, 2.53e-5, 1.42e-8.
7. Call 1: **1.5e-3 (3e-4 to 2e-2)**. Call 2: **5e-4 (3e-5 to 1e-2)**. Call 3: **5e-5 (1e-7 to 5e-3)**. Call 4: **1e-7 (1e-12 to 1e-4)**. Call 5: **1e-12 (1e-20 to 1e-8)**.
8. Calls to |F| < 1e-20: 6 calls p 0.2, 7 calls p 0.3, 8 calls p 0.2, more or stopped p 0.3. Per call 1300 s (1210 to 1380) on about 1900 steps.
9. The gate (|F| < 1e-3 after 3 calls) passes with p 0.6. t5's stop rule (calls 1 and 2 both above range) stands; t5's rule after a gate stop: a cut of 3x or more at call 3 resumes with the gate off for at most 3 calls, a cut under 3x halves the step again.
10. Own plan after convergence 1830 (1650 to 2050). Replan floor 1e-28 to 2e-27 (inside it is a hit), 1 or 2 calls.

## Build scored (10:16 UTC; controls sign rc 1, zero rc 1, plain rc 0; HOLD passed, Delta0 bit for bit the parabola's 2.0783652207817208540)

| Item | Forecast | Actual | Score |
|---|---|---|---|
| Start \|F\| | 2.9e-3 (1.5e-3 to 4.4e-3) | 4.141e-3 | hit, high end (K3 1.41e8 = 4.141e-3 / 2.93e-11) |
| Plain control | 1e12 (1e11 to 1e14) | 1.095e7 | **miss**, 4 orders below the range |
| HOLD max change | 5e-3 (2e-3 to 1e-2) | 4.182e-3 | hit |
| Margin | 5.98e-4 (5.95e-4 to 6.00e-4) | 5.9177e-4 | **miss**, low |
| min(c-x) | -2.4e-3 (-2.3e-3 to -2.5e-3) | -2.3842e-3 | hit |
| Plan | 1900 (1750 to 2000) | 1858 steps | hit |

The plain control's start is 2.6e9 times the held one (3.01075: 1.4e16, 3.0110: 2.3e13): the plain control fell by 4 orders from 3.0110 to 3.010875 where I had assumed 2 (my forecast took the held start and the plain one to scale alike with the step). The start passes the gate 1.5e-2 (4.141e-3); pilot unit i1153nh15p launched from nh310875s at 10:17 UTC.

## Call 1 (10:17:09 to 10:38:42 UTC, 1274 s; scored 10:39 UTC)

|F| 4.141e-3 -> **3.74e-3**, a cut of 1.11 (forecast 1.5e-3, 3e-4 to 2e-2: inside the range, 2.5x above the central value). The step was damped: lam 0.125 with max|dz| 1.16, dDelta -1.13e-7, Delta 2.0783651082 (inside the Delta forecast range 2.0783643 to 2.0783653 and 6e-8 below the parabola's Delta0, 1.9e-7 below the exponent's). c1 = 3.74e-3 / (4.141e-3)^2 = 218 (3.01075: 190; 3.0110 and 3.01125 started at 4.9 and 22 after call 2).
Stop rule (calls 1 and 2 both above range): call 1 is inside, so it does not trigger, whatever call 2 does is read alone.
Call 2 forecast, written 10:40 UTC (ends ~10:59): the step stays damped (3.01075's call 2: cut 2.0, lam not recorded here); c 20 to 200 on 3.74e-3 gives 3e-4 to 3e-3, but a lam of 0.125 again caps the cut near 1.15: **1.8e-3 (2.5e-4 to 3.5e-3)**. Call 3: 8e-4 (3e-5 to 3.2e-3). The gate (|F| < 1e-3 after call 3) passes with p 0.35.

## Where call 1's step goes (t5's 10:40 UTC order; `dz_bands.py`, no solve; output `dz_bands_call1.md/.json`)

dz = (state after call 1 - start) / lam, lam 0.125; its largest entry 1.163054 equals the pilot's logged max|dz| (check passes). Selftest passes; `--mutate=edges` and `--mutate=lam` exit 1. The state after call 1 is kept as `nh310875_it1_D3.010875_M320.npz` (the pilot's checkpoint is overwritten by call 2).
- By field: **p1 holds 0.9999 of |dz|^2** (grid space 0.99987, harmonic amplitudes 0.9999); a_h 1e-4, m 3e-5, the rest below 3e-6. The centre block p1 is the first block of z (odd harmonics).
- By band of k/M for all fields: 0-0.5: 0.232, 0.5-0.9: 0.536, 0.9-0.95: 0.070, 0.95-1: 0.162. **Above 0.9 M: 0.232**, below the half. For p1 alone the same.
- The largest harmonics are spread (k 239, 313, 307, 169, 311, 203, 171, 201, amplitudes 0.06 to 0.11): no single band-edge mode. dz(p1) alternates in sign grid point to grid point; its largest entry is at grid index 57.
- Size: the step is 8.4e-4 of |p1| (p1 up to 2012), |dz| 2-norm 5.55, the Delta entry -9.0e-7. The nodes' fields move by 1e-5 to 1e-3 relative.
Rule of t5 (more than half of |dz|^2 above 0.9 M in both calls): call 1 does not satisfy it (0.23). Call 2 decides.

## p1 by order, call 1 (t5's amendment of 10:42 UTC; `p1_orders.py`, selftest passes, `--mutate=bins` and `--mutate=lam` exit 1; output `p1_orders_call1.md`)

(a) The state's p1 harmonic amplitudes **fall with the order k**: largest 262 at k < 32, 67, 39, 22, 13, 8.1, 4.8, 3.0, 1.5, and 0.41 at k 288-319 (rms 0.26). They do not grow toward the last orders. The fall is slow: about e^(-k/45), three orders of magnitude over 320 harmonics, so the top orders are 1e-3 of the leading ones, not at roundoff.
(b) The step's amplitudes are flat in k (largest per 32-order bin 0.03 to 0.11, rms 1e-3 at the lowest, 0.1 in the top bins), so the step over the state grows with k: 9e-6 at k < 32, 1.7e-3 at 96-127, 1.8e-2 at 224-255, 0.20 at 288-319. By share of the step's squared amplitudes: k < 160 0.23, 160-255 0.44, k >= 256 0.33 (k >= 288: 0.23). The point-to-point alternation (lag-1 autocorrelation -0.40 on the grid) comes from the upper orders: the part below 0.5 M alone has +0.44.
Reading (mine, not tested): the step is a flat-spectrum correction whose top-order amplitude is 20% of the state's there, which is the size of the truncation of p1 at M 320.

## p1's decay across the converged points (t5's 10:44 UTC comparison; `p1_decay.py`, selftest passes, `--mutate=length` and `--mutate=bins` exit 1; output `p1_decay.md`)

Top bin (k 288-319), largest amplitude / decay length L (slope of ln amplitude against k over 0.25-0.95 M; my "45" in the call-1 reading was an eyeball of the bin ratios, the fit gives 52):

| state | top bin max | top bin rms | L | max p1 |
|---|---|---|---|---|
| 3.0140r | 0.243 | 0.138 | 47.4 | 1653 |
| 3.0125r | 0.301 | 0.181 | 49.4 | 1808 |
| 3.0120r | 0.357 | 0.205 | 50.5 | 1866 |
| 3.0115r | 0.439 | 0.239 | 51.5 | 1928 |
| 3.01125r | 0.449 | 0.250 | 51.8 | 1961 |
| 3.0110r | 0.431 | 0.255 | 52.0 | 1995 |
| 3.010875 start | 0.412 | 0.259 | 52.1 | 2012 |
| 3.010875 after call 1 | 0.410 | 0.258 | 52.1 | 2012 |

3.0110r's top bin (0.431) is within 5% of the start's (0.412), and L moves by 0.1 between them (52.01 to 52.10), on a trend that has been smooth since 3.0140 (47.4 to 52.0, +0.3 per 0.00025). By t5's test the top bin is near 0.41 at 3.0110, so the truncation of p1 did not change between 3.0110 and 3.010875: the step's top-order size (0.1 rms per harmonic, 20% of the state's) is not a new resolution loss. Every bin of the state at 3.010875 is within 7% of 3.0110's.

## Jacobian test (t5's 10:47 UTC order): written 10:55 UTC, before the run

Run: `jac_diag.py` (the #1217 tool, tag nhd3110r on `nh3110r_D3.0110_M320.npz`; tag nhd310875s on `nh310875s_D3.010875_M320.npz`; `--A 1.45e-3` default as the pilot, w 8 weak directions, 5 threads each, nice 10) to `diag/`; then `dz_overlap.py` (selftest passes; `--mutate=swap` and `--mutate=perm` exit 1) with dz = call 1's step (start -> it1, lam 0.125), against each state's weak file. The same dz is used for both points because the converged 3.0110r has no step of its own; the two states have the same unknowns' layout (M 320, K 21), so the overlap of this dz with 3.0110r's v_min is defined. The earlier 3.01125 start and 3.0115r gave sigma_min 7.55e-7 and 7.79e-7 (weak span cosines >= 0.985).
Pass rule, fixed now: **near-singular from a fold or a spurious grid mode = yes** only if (1) sigma_min(3.0110r) / sigma_min(3.010875 start) >= 10 and (2) |<dz, v_min>| / |dz| >= 0.9 at the start (3.010875). Both must hold. (1) true and (2) false: the Jacobian weakened but the step is not along v_min (report the overlap with the span of the 3 and of the 8 weak vectors). (1) false: no fold between the points, whatever the overlap. A tool control: jac_diag's own planted-state control (`--perturb`) is not rerun; the 3.01125 runs (linear model exact at lam 1: |F + J dz| 8.8e-12 |F|) are the reference for the linear model, which each of the two runs here prints again, and a linear-model line off by more than 1e-6 |F| at lam 1 stops the reading.
Forecast: sigma_min at 3.0110r 7e-7 (5e-7 to 9e-7); at the start 6.5e-7 (3e-7 to 9e-7); ratio 1.1 (0.6 to 2): rule (1) fails, p 0.95. Overlap of dz with v_min < 0.3 (p 0.8); span of the 8 weak vectors 0.3 to 0.8. v_min's p1 share > 0.99 (p 0.85), its lag-1 on p1's grid between -0.5 and +0.5 (p 0.6).

## Call 2 score (ended 11:00:04 UTC, 1268 s) and the stop under t5's 10:42 rule

|F| 3.74e-3 -> 6.08e-3: a cut of 0.615 (|F| rose 1.63x), lam 1, max|dz| 0.543 (the log's and dz_bands.py's agree to 1e-9), dDelta -3.39e-6, Delta 2.0783617213401304. Forecast 1.8e-3 (2.5e-4 to 3.5e-3): **miss, above the range**. The call 3 forecast (8e-4) and the gate pass (p 0.35) are void; call 3 was started 11:00:04 and stopped by hand at 11:00:29 (unit i1153nh15p, no result kept).
t5's rule: cut under 3x and p1 holds more than 0.9 of |dz|^2 (it holds 0.9999) -> stop at the call boundary, keep the state (`nh310875_it2_D3.010875_M320.npz`, from the pilot's checkpoint), report; no halving.
dz by band of k/M (all fields; `dz_bands_call2.md`): 0-0.5 0.312, 0.5-0.9 0.526, 0.9-0.95 0.050, 0.95-1 0.113 (call 1: 0.232, 0.536, 0.070, 0.162). p1 0.9999, m, a_h 0.0001.
(a) p1's coefficient size by order (`p1_orders_call2.md`, state after call 1): max amplitude per 32 orders 262, 67, 39, 22, 12.7, 8.1, 4.8, 3.0, 1.5, 0.41 (a fall of 640x over the ten bins, L 52); the step's share of |dz|^2 per bin 0.0001, 0.029, 0.059, 0.112, 0.112, 0.153, 0.134, 0.130, 0.109, 0.162, flat from order 96 up; step / state rms rises from 5e-6 (orders 0-31) to 0.096 (288-319) (call 1: 0.204 at the top).
(b) alternation (`alt_where.py`, selftest and `--mutate=band` ok; `alt_where_call1.md`, `alt_where_call2.md`): lag-1 of dz(p1) by band of k/M, call 1 | call 2: 0-0.25 +0.80 | +0.82; 0.25-0.5 +0.37 | +0.37; 0.5-0.75 -0.39 | -0.36; 0.75-0.9 -0.84 | -0.83; 0.9-1 -0.98 | -0.99. The point-to-point sign alternation is in the highest orders (above 0.75 M, 0.33 of |dz|^2 in call 2); the lowest orders are smooth, and the band shape of the step is the same in both calls.
Delta so far 2.0783617213 (not converged): 3.5e-6 below the parabola seed 2.0783652208 and 3.6e-6 below the exponent seed 2.0783653; the report of the two seeds at convergence (t5's 09:51 rule) stays open.

## kc 164 call (t5's order, about 11:05 UTC): rule and forecast written 11:06 UTC, before the run

Rule (t5): if the Jacobian test is negative, one Newton call from `nh310875_it2_D3.010875_M320.npz` with the centre series' order raised by 64 (kc 100 -> 164) at M 320, then report; if it is positive (both parts of the pass rule above), report first and run nothing more. kc is set apart from M: it is `meta["kc"]` of the state (the pilot's `make_solver(kc=...)`), not a function of M, and the unknowns do not depend on it (28161 either way). The copy is `nh310875_it2kc164_D3.010875_M320.npz` (`set_kc.py`: arrays and every other meta key identical; selftest, `--mutate=arrays|meta` exit 1). Run: `run_nh16_kc.sh`, tag nh310875k164, `--it_max 1`, no gate, 10 threads, nice 10, output `pilot_kc164.out`. The case ratio >= 10 but overlap < 0.9 (inconclusive above) counts as not positive: the call runs, and the report says so.
Premise to check: p1 has M harmonics whatever kc is, and the series' orders are powers of x, not harmonics of tau. A larger kc cannot add top orders to p1, so the alternating band stays at the top of p1's k/M. What kc changes is the series tail at the first node (x0 = 7.85e-5): its terms at x0 are 6e-4 at order 20, 9e-8 at 40, 3.4e-10 at 60, 5.5e-12 at 70 (ratio about 0.7 per order; coefficients in f64 overflow past order 78 unscaled, so the kernel's own scaling is what holds them), so the terms past order 100 are below about 1e-13 against |F| 6e-3.
Forecast: (1) the call runs with finite numbers at kc 164: p 0.75. (2) Start |F| at kc 164 within 1% of 6.08e-3 (5.9e-3 to 6.3e-3): p 0.8. (3) |F| after the call 6e-3 (3e-3 to 1.2e-2); cut >= 3x p 0.1; |F| rises p 0.5. (4) max|dz| 0.5 (0.3 to 0.8); p1 holds > 0.99 of |dz|^2: p 0.9; share above 0.75 M of dz(p1) 0.33 (0.25 to 0.45): p 0.8; lag-1 of the 0.9-1 band < -0.95: p 0.85. (5) The alternating band moves to new top orders: p 0.05.

The kc 164 run above is DROPPED (t5, about 11:10 UTC: kc counts powers of x and cannot move p1's top orders; `set_kc.py`, `nh310875_it2kc164_...npz` and `run_nh16_kc.sh` stay unrun).

## M 384 call (t5's order, about 11:10 UTC): rule and forecast written 11:10 UTC, before the run

Order: if the Jacobian test is negative or inconclusive (ratio >= 10 but overlap < 0.9), resample `nh310875_it2_D3.010875_M320.npz` to M 384 on the kernel's own plan (F539: not a stored plan), then one call and report with the band table; if positive, report first and run nothing.
Build: `build_seed_rn.py` + `rs_exact.py` (copied unchanged from `rn384/`: `resample_z` method exact, the chart's h and hp zero-padded; Delta unchanged; band-limit tails and round trips printed, h 1.2e-16 / 8.7e-19, hp 7.6e-17 / 3.0e-18) -> `nh310875_it2_D3.010875_M384stored.npz` (the M 320 plan, 2623 steps in all, unused); `plan_all.py` takes the solver's own `plan(zh, zl, 1e-30, 0.05)` at the M 384 state for every segment, the valley's on the true chart (tilt set, A 1.45e-3, kappa 5.5), and writes `nh310875_it2_D3.010875_M384.npz`. Its checks: the plan is a fixed point of the kernel's planning at the state; the arrays are the seed's bit for bit; |F| finite. Controls on the real input: `--mutate=stored` (keeps the stored plan) and `--mutate=valley` (valley planned on the untilted field) must exit 1. Run: `run_nh17_m384.sh`, tag nh310875m384, `--it_max 1`, no gate, 10 threads, nice 10, output `pilot_m384.out`.
Rule (t5), made measurable with `alt_where.py` on the step dz = (state after the call - the seed), lam from the log: the alternating band is the band of k/M with lag-1 <= -0.9. **Edge mode of the tau discretization**: the 0.9-1 band of 384 (k >= 346) holds >= 0.10 of |dz(p1)|^2 with lag-1 <= -0.9, as 0.9-1 of 320 did (0.16, -0.99). **Fixed in k (not the edge)**: that band holds < 0.10 and the absolute bin k 288-319 still holds >= 0.10 (its lag-1 at M 384 is about -0.8, since a harmonic's lag-1 is cos(k pi / M)). Otherwise mixed, reported as it is. **Resolution problem**: the call's cut >= 3x. The two are separate readings; both can hold or neither.
Forecast: valley plan 2200 steps (1900 to 2600); start |F| 6.5e-3 (5e-3 to 1.5e-2) (the M 320 value 6.08e-3 plus the tail the M 320 grid dropped; the 3.0220 seeds' probes were 3.6e-4 at tail^1.24 growth, about 2.5e-3 at this D); |F| after the call 5e-3 (5e-4 to 2e-2); cut >= 3x p 0.3; max|dz| 1.0 (0.4 to 2.5); call 2600 s (1800 to 4000). Edge mode p 0.55, fixed in k p 0.15, mixed p 0.30. p1 holds > 0.99 of |dz|^2 p 0.85.

## Jacobian test scored (12:25 UTC; `jac_diag` 10 threads each, 4720 s, no `--replan_all`, i.e. the stored M 320 plans; `dz_overlap_jac.md`)

| | 3.0110r | 3.010875 start | forecast |
|---|---|---|---|
| sigma 0, 1, 2 | 7.361e-7, 9.185e-7, 9.202e-7 | 7.249e-7, 8.199e-7, 8.258e-7 | 7e-7 and 6.5e-7 |
| v_min | p1 k 63, p1 share 1.0000, Delta entry -5.2e-6 | p1 k 63, p1 share 1.0000, Delta entry +5.1e-6 | p1 share > 0.99 |
| v_min lag-1 on p1 | +0.593 | +0.588 | -0.5 to +0.5 (missed) |
| overlap of dz (call 1, lam 0.125) with v0, v1, v2 | 0.044, 0.007, 0.118 | 0.048, 0.214, 0.010 | < 0.3 |
| span of 3 / of 8 weak vectors with dz | 0.126 / 0.238 | 0.219 / 0.320 | 0.3-0.8 for 8 (lower at 3.0110r, in range at the start) |

(1) sigma_min ratio 7.361e-7 / 7.249e-7 = **1.015** (rule: >= 10; forecast about 1.1). (2) overlap of dz with v_min at the start **0.048** (rule: >= 0.9). Both fail: **negative, no fold and no spurious grid mode**. v_min at the start and at 3.0110r are the same vector (|<v0, v0'>| 0.9998; the start's v0 lies 0.9999 in the 3.0110r 8-vector span). The step is not in the weak space: its overlap with the 8 weakest vectors is 0.32. Check that the test saw the call's step: jac_diag's exact Newton step at the start has |x - dz| 1.5e-10 against call 1's dz (max|dz| 1.1631). The 3.0110r solution's own step is 4.97e-26 with |F(z+x)| 4.5e-28 (the converged state). Misses: v_min's lag-1 (+0.59, forecast within +-0.5). Hits: sigma_min ratio, overlap < 0.3, p1 share > 0.99.
The smallest singular values rose slightly from the earlier D (7.55e-7 at 3.01125), so the Jacobian is as well conditioned as at 3.01125 and 3.0110r while a step of |F| 4e-3 gives max|dz| 1.16. The step is large because |F| is large against sigma ~1e-6 over many directions (|dz|_2 5.5 at lam 1), not because of one small singular value.

The M 384 call (`run_nh17_m384.sh`, unit i1153nh17p, 10 threads) started 12:23 UTC. The `--mutate=valley` control of `plan_all.py` is still running at 1 core; the `--mutate=stored` control exited 1.

## M 384 call scored (13:45 UTC; raw tables `dz_bands_m384.md`, `p1_orders_m384.md`, `alt_where_m384.md`; state `nh310875m384_D3.010875_M384_ckpt.npz`)

Call: start |F| 1.160e-2 (2541 valley steps; 5222 steps in all; kernel plan, a fixed point), full step max|dz| 33.85 (lam 1/128, line search), |F| after 9.82e-3: **cut 1.18**, dDelta +9.89e-7 at lam 1/128 (state's Delta 2.0783627105142460), 4721.6 s for the step and 4794 s in all, 0.904 s per planned step (M 320: 0.49 s; scaled by (384/320)^3: 0.85). The call hit `--it_max 1`, converged False, rc 1 (the pilot's rc, taken from the line after the run). The log has no per-step lines.

| quantity | forecast | result |
|---|---|---|
| valley steps | 2200 (1900-2600) | 2541 (in range) |
| start \|F\| | 6.5e-3 (5e-3 to 1.5e-2) | 1.160e-2 (in range) |
| \|F\| after | 5e-3 (5e-4 to 2e-2) | 9.82e-3 (in range) |
| cut >= 3x | p 0.3 | no (1.18) |
| max\|dz\| | 1.0 (0.4 to 2.5) | **33.85 (missed, 13x above)** |
| call time | 2600 s (1800 to 4000) | **4794 s (missed)** |
| p1 holds > 0.99 of the step | p 0.85 | yes, 0.9999 |
| edge mode p 0.55 | | see below |

Band table of the step (share of dz(p1)^2 and lag-1 by k/M): 0-0.25 0.167 (+0.87); 0.25-0.5 0.160 (+0.42); 0.5-0.75 0.157 (-0.36); 0.75-0.9 0.293 (-0.84); **0.9-1 0.223 (-0.988)**. By absolute k: 288-319 holds 0.191 with lag-1 -0.80 (-0.986 at M 320); 352-383 holds 0.217 with -0.989. Field split: p1 0.9999, 0.3268 | 0.4499 | 0.0413 | 0.1819 in the bands 0-0.5, 0.5-0.9, 0.9-0.95, 0.95-1 (M 320 call 2: p1 0.9999, above 0.9 M 0.21 at lag-1 -0.98).

**Rule: edge mode of the tau discretization.** The 0.9-1 band of 384 holds 0.223 (>= 0.10) with lag-1 -0.988 (<= -0.9), and the fixed-k bin 288-319 has moved to lag-1 -0.80, as cos(k pi / M) says it should for a mode locked to k/M. **Resolution problem: no** (cut 1.18 < 3). The alternation follows the top of the grid; it is not tied to a fixed k.
The step's top-order amplitude is 2.4 against a state amplitude of 0.019 (step/state 128 in orders 345-383; 12.8 in 307-344; 1.3 in 268-306). The step is flat at amplitude 1-2.4 in k from order 38 and grew 29x in max|dz| (1.16 at M 320, 33.85 at M 384) while |F| grew 2.8x (4.14e-3 to 1.16e-2). A growth of the step faster than |F| is what a singular value shrinking with M at the top orders gives; nothing here measures that. jac_diag at M 384 would (the plan is now the kernel's own). Stated as a reading, not a result.
The `plan_all.py` control `--mutate=valley` was stopped by hand after 155 min (the valley planned on the untilted field did not finish) and has no exit code; `--mutate=stored` exits 1.

## jac_diag at M 384, on the start of the M 384 call: rule and forecast written 13:46 UTC, before the run (t5's order after the call; the 13:46 pasted hc)

Question: is the call's step (max|dz| 33.85, 29x the M 320 step while |F| grew 2.8x) an AMPLIFICATION by a weak band-edge direction, or does its SOURCE sit in F at the top orders? Context from t5: mm5's #1217 k9 data at D 3.0220 on the asked plan has sigma_1 1.515e-7 (M 320) -> 1.377e-7 (M 384), band-edge weak vectors, so a 10x shrink of sigma from 320 to 384 is not what mm5 saw there.
Run: `jac_diag.py nh310875_it2_D3.010875_M384.npz diag --tag nhd17m384 --threads 8` from `~/Source/choptuik-1153-nh/hp` (the state's stored plan is the kernel's own, made by `plan_all.py`: its log must say 2541 tilted steps), nice 10, unit i1153nhd17 with `-p MemoryAccounting=yes -p CPUAccounting=yes -p RemainAfterExit=yes`, so that peak memory and CPU time are readable after the run. A single job: 8 threads, one per P-core (t5's pair rule was 5 per job). Cap 3 h (started 13:45 UTC, so 16:45 UTC). No `--replan_all` (the plan is already the kernel's).
Definitions (fixed here, before the data), computed by `weak_rule.py` from the start, the call's post state (`..._ckpt.npz`, lam 1/128), jac_diag's `_weak.npz` (8 right singular vectors) and `_F.npz`:
- dz = (post - start) / lam over all unknowns, lo words included. Check: jac_diag's exact Newton step at the start equals dz to 1e-6 of max|dz| (at M 320 it did to 1.5e-10 of 1.16).
- span share = |P_X dz|^2 / |dz|^2 for the 8 weakest right singular vectors X (unit columns; `dz_overlap.py` prints the norm, not its square: the share is its square).
- vectors' high-order share = the sum over the 8 vectors of the p1 energy (harmonics of the vector's first M entries, near_null.harmonics, odd parity) at k >= 0.9 M, over the sum of their p1 energy; also per vector.
- F's p1 energy: F's first M entries (the p rows of the centre block, the rows paired with the p1 unknowns) by harmonics, the share at k >= 0.9 M and by the 10 bins of the step table (`p1_orders.py`'s bins of M/10), plus the share of |F|^2 those rows hold of all of F, and which block holds F's max.
- sigma_min at M 384, against 7.249e-7 (M 320, start).
Rule (t5): **AMPLIFICATION** if span share >= 0.5 AND the vectors' high-order share >= 0.5. **SOURCE** if span share < 0.2 AND F's p1 energy share at k >= 0.9 M is >= 0.2. Anything else **MIXED**, numbers posted. (Both can fail: MIXED.)
Forecast (M 320's numbers: step in the span of the 8 weakest 0.32 in norm, 0.10 squared; weak vectors v1-v4 at k 295-315, above 0.9 M = 288, v0 at k 63):
| quantity | forecast |
|---|---|
| sigma_min | 6.5e-7 (4e-7 to 7.3e-7); p(below a third of 7.249e-7) 0.15 |
| smallest vector | p1, k about 63-70, same family as at M 320, p 0.7 |
| span share | 0.15 (0.03 to 0.7) |
| vectors' high-order share | 0.65 (0.3 to 0.9) |
| F's p1 energy at k >= 0.9 M | 0.10 (0.01 to 0.6); p(>= 0.2) 0.35 |
| verdict | AMPLIFICATION 0.20, SOURCE 0.20, MIXED 0.60 |
| step reproduced to 1e-6 | p 0.9 |
| run time at 8 threads | 4200 s (2400 to 9000) |

`weak_rule.py` (written 13:47 UTC while the run is going, definitions as above; selftest passes, `--mutate=sq|edge|fp1` exit 1): the same rule on the M 320 start and call 1 gives span share 0.102 (norm 0.320), vectors' high-order share 0.559 (v0 0.000; v1, v2 0.959), F's p1 energy at k >= 0.9 M 0.042, and F's p1 rows hold 0.0000 of |F|^2 (block 21, the horizon, holds 0.88): **MIXED** at M 320 (`weak_rule_m320_start.md`). F's p1 rows therefore say little about where F is; the addendum line of the output reports all of F by rfft fifth.

## ks probe: the horizon series' order at the M 384 start (t5's order 14:18 UTC; rule and forecasts pushed 14:20 UTC, before any run)

State `nh310875_it2_D3.010875_M384.npz` (kernel's own plan, 5222 steps; meta kt 36, kc 100, ks 250). Residual only, the same z, the same plan (`segs_t`
of the state's meta, no replan), 4 threads at nice 10, beside the running jac_diag. `ks_probe.py` builds the tilted chart (`pilot.Chart`) with the
meta's ks replaced and evaluates `F` (hi + lo). Settings: ks 250 (the state's), **375 (1.5x)**, 125 (0.5x, wiring check) and 250 again (determinism check);
kc 150 (1.5x) at ks 250. kc is the centre series' order (it enters block 0), not the horizon's; kt (36) is the Taylor order of the steps. The horizon
series' only order is ks, so ks is the probe and kc 150 is posted beside it for block 0.

Per setting: max|F| and |F|_2 of each of the 22 blocks and the phase row, the total |F|, block 21's share of |F|^2.

**Rule (t5's, registered here before the run).** r = max|F| of block 21 at ks 375 over that at ks 250.
- HORIZON TRUNCATION if r <= 0.1 AND every other block's max|F| and |F|_2 change by less than 1% (relative to the block's value at ks 250).
- NO if 0.5 < r < 2 (block 21 changes by less than 2x).
- Otherwise post the numbers (INTERMEDIATE).
Reported beside r: the same ratio in |F|_2, and at 125 and kc 150. If the rule reads HORIZON TRUNCATION, `block_split.py` runs at ks 375.

**Checks that can fail.** (1) ks 250 reproduces the pilot's logged start |F| 1.16e-2 of the call (to 3 digits) and, when jac_diag's `nhd17m384_..._F.npz`
exists, its F bit for bit. (2) ks 250 twice gives bit-equal F. (3) ks 125 must change block 21 (the setting reaches the kernel); if not, the probe is not
wired and no verdict is made. (4) `--selftest`: the verdict logic on planted block norms, and `--mutate=ratio` (inverts r) and `--mutate=edge` (moves the
0.1 edge to 0.3) exit 1.

**Forecasts (before the run).**

| quantity | forecast |
|---|---|
| start |F| total at ks 250 | 1.16e-2 (the call's log), block 21 holds >= 0.8 of |F|^2 (0.88 at M 320) |
| r at ks 375 | 0.9 to 1.1; P(r <= 0.1) 0.12, P(0.5 < r < 2) 0.75 |
| other blocks at ks 375 | bit-identical (P 0.9): ks only enters the horizon block |
| block 21 at ks 125 | changes by more than 10% (P 0.6); the series at 250 terms is already past its floor |
| kc 150 | block 0 changes by less than 2x (P 0.8); other blocks bit-identical |
| verdict | NO (P 0.75), HORIZON TRUNCATION (0.12), INTERMEDIATE (0.13) |

### ks probe, result (run 14:21-14:27 UTC, unit i1153ksp, 4 threads at nice 10, CPU 726 s, memory peak 0.96 GB, `ks_probe_m384.md`, rc 0)

| setting | max|F| | |F|_2 | horizon block max | horizon block |F|_2 | horizon share of |F|^2 | other blocks' change vs ks 250 |
|---|---|---|---|---|---|---|
| ks 250 (the state's) | 1.1595e-2 | 3.0893e-2 | 1.1595e-2 | 2.0477e-2 | 0.439 | 0 |
| ks 375 (1.5x) | 1.1719e-2 | 2.9940e-2 | 1.1719e-2 | 1.9010e-2 | 0.403 | 0 (bit-identical) |
| ks 125 (0.5x) | 3.4514e-1 | 4.3046e-1 | 3.4514e-1 | 4.2984e-1 | 0.997 | 0 |
| ks 250 again | 1.1595e-2 | 3.0893e-2 | same | same | same | 0 |
| kc 150 (1.5x), ks 250 | 1.1595e-2 | 3.0893e-2 | same | same | same | 0 (block 0 too) |

**Verdict by the rule: NO.** r = 1.0107 at 1.5x ks (in |F|_2 0.928), so the horizon block changes by 1%, not 10x; the other blocks are bit-identical. The wiring check
holds (ks 125 raises the horizon block 29.8x), ks 250 twice is bit-equal, and ks 250 gives the call's logged start |F| 1.16e-2 (1.1595e-2). The bit-for-bit comparison
with jac_diag's `F.npz` waits for that run (`--ref`). The series is converged by ks 250: 125 -> 250 cuts the block 30x, 250 -> 375 moves it 1%.

Score of the forecasts: start |F| ok; r in 0.9-1.1 ok (1.011); other blocks bit-identical ok; ks 125 changes the block by more than 10% ok (29.8x); block 21's share of |F|^2 **missed**:
forecast >= 0.8, got 0.439 (0.88 at M 320: the share fell as the other blocks' F grew with M, the horizon block holds the max, not most of the norm). kc 150: forecast "block 0 changes
by less than 2x" holds trivially, since block 0 and all others are bit-identical at kc 150. Its wiring was not a registered check: with no change at all the residual may simply not
read kc here (or the centre series is converged to the last bit at 100 terms); a kc 50 run would tell, and I have not run it.

## block_split: forecasts and plan (written 14:28 UTC, before the run)

Order (t5, 14:18): ks probe reads NO, so block_split runs at the state's ks 250. State `nh310875_it2_D3.010875_M384.npz`, one f64 factorization, then three solves (-F, -F_h, -F_r), block 21 =
the horizon block (rows 21*4M ... 22*4M of F; the phase row is in the rest). It starts when `diag/nhd17m384.rc` exists (waiter unit `i1153bsp`), 10 threads at nice 10, `timeout` 10800 s (cap 3 h).
Rule (t5's): HORIZON-DRIVEN if E(dz_h) >= 0.5 E(dz), with E = the p1 energy (squared harmonic amplitudes of the first M entries of the vector) at k >= 0.9 M; otherwise both shares are posted,
with the cross term. Checks that can fail (exit 1): |dz_h + dz_r - dz| <= 1e-6 max|dz|; max|dz| = 33.85150866914879 to 1e-6; |dz_call - dz|/|dz| <= 1e-6 with dz_call = (post - start)/0.0078125.
`block_split.py --selftest` (planted operator, planted shares to 1e-9; `--mutate=mask|edge|norm|sum` each exit 1) and `--replay_test` (the report path on a made-up split of the call's own step: shares 0.0625
and 0.5625 as planted, max|dz| matches the log) pass.

| quantity | forecast |
|---|---|
| |dz_h + dz_r - dz| / max|dz| | < 1e-9 (P 0.95; the LU is linear, rounding only) |
| |dz_call - dz| / |dz| | < 1e-6 (P 0.6; the pilot's step and this one use the same f64 route, a GMRES refinement was 1.5e-10 at M 320) |
| E(dz_h) / E(dz) | 0.2 to 0.8, central 0.45 (the horizon block holds 0.44 of |F|^2 and the global max); P(HORIZON-DRIVEN, >= 0.5) 0.4 |
| |dz_h|_2 / |dz|_2 | 0.2 to 0.8 (the cross term is not small) |
| f64 step wall time at M 384, 10 threads alone | 6500 s (4500-9000); the solves add < 300 s; total under the 3 h cap, P 0.9 |

### jac_diag at M 384, result (unit i1153nhd17, 13:45:53-14:52 UTC, 8 threads, nice 10; `diag/nhd17m384*`, `weak_rule_m384.md`)

State: 2541 tilted steps (the kernel's plan). f64 step 3731 s, done 3960 s. CPU 29960 s, memory peak 2.03 GB. The exact GMRES step equals the f64 step to 1.2e-8 (|x| 33.852); max|dz| of the call (post - start)/lam is 33.85150867, the log's value (the check in `weak_rule.py` passes).

**Verdict by t5's rule: AMPLIFICATION** (span share 0.6024 >= 0.5 and the vectors' high-order share 0.6076 >= 0.5; the SOURCE test also fails: F's p1 energy at k >= 0.9 M is 0.0150, not >= 0.2).

| quantity | M 320 (start) | M 384 (start) | forecast | score |
|---|---|---|---|---|
| sigma_0..3 | 7.249e-7, 8.199e-7, 8.258e-7, 1.290e-6 | 5.2075e-7, 7.1790e-7, 8.9267e-7, 9.2381e-7 | sigma_min 6.5e-7 (4e-7 to 7.3e-7) | hit |
| smallest vector | p1 k 63 | p1 k 373 (centre; top harmonics 373, 371, 375); sigma_1 is p1 k 51 (the k 63 family) | p1 k 63-70, p 0.7 | **miss** |
| span share (squared) | 0.102 | 0.6024 (norm 0.776) | 0.15 (0.03 to 0.7) | in range, far from the central value |
| vectors' high-order share (pooled) | 0.559 | 0.6076 (each 0.470, 0.025, 0.893, 0.670, 0.707, 0.820, 0.612, 0.663) | 0.65 (0.3 to 0.9) | hit |
| F's p1 energy at k >= 0.9 M | 0.042 | 0.0150 | 0.10 (0.01 to 0.6) | in range |
| verdict | MIXED | AMPLIFICATION | AMPLIFICATION 0.20, SOURCE 0.20, MIXED 0.60 | the 0.20 outcome |
| step reproduced to 1e-6 | | max|dz| ok; the rule's check passes | p 0.9 | hit |
| run time, 8 threads | 4917 s (10, in a pair) | 3960 s | 4200 (2400 to 9000) | hit |

F's p1 energy by bin (bins of M/10): 0.0000, 0.0000, 0.0000, 0.0000, 0.0001, 0.0003, 0.0018, 0.0136, **0.9673** (k 307-344), 0.0168 (k 345-383). So F's p1 energy sits just below 0.9 M (k 307-344), not above it; the edge test with 0.9 M = 345.6 reads that bin as low order. This is a property of the rule's edge, not a reading of the data: at 0.8 M the share would be 0.98. The rule was registered at 0.9 and stays.
F's p1 rows hold 0.0000 of |F|^2 (the horizon block 21 holds 0.439, block 6 holds 0.418, block 7 0.071). The whole-F rfft energy by fifth (addendum): 0.037, 0.146, 0.196, 0.223, 0.398.

Reading (not part of the rule): the weak directions moved with M. At M 320 the smallest vector was the k 63 vector, which shared the step's span 0.10. At M 384 the smallest is a top-order (k 373 > 0.9 M) vector, 0.72x the M 320 sigma_min, and the 8 weakest span 0.60 of the step's squared norm. That is a singular value at the band edge that shrank with M, which is what the 29x growth of max|dz| against 2.8x of |F| needed. The F that drives it sits mostly in blocks 21 and 6 (0.86 of |F|^2); block_split asks which block's share of dz lands at the top orders.
`--mutate=valley` of `plan_all.py` stays unfinished (no exit code); `--mutate=stored` exits 1.

## kfreeze at M 384, dense f64 Jacobian (t5's orders 14:55 UTC; written 15:00 UTC, before any run)

**Item 1 (option for the dense Jacobian): no code change.** `HP_DENSE_M_MAX=384` in the environment is read by both `hpkernel.driver` (`DENSE_M_MAX`) and `python.rs dense_m_max()`;
`newton_mixed(block=None)` then takes `block = M > dense_m_max()` = False, i.e. the dense f64 Jacobian (`jacobian_f64`, which freeze_tests.rs covers, with `DDLu::factor_f64`), and the
pilot's `newton_solve(jac="f64")` passes no block flag. Block storage is not used and refuses kfreeze (model.rs:2163). No diff to push.

**Start state.** t5 named `nh310875s_D3.010875_M320.npz`. It is the march's predicted start of D 3.010875 (its log: "plan predicted state", |F| 4.141e-3, Delta0 2.0783652207817208540 from the
parabola), **not a converged state**: no M 320 solve at 3.010875 converged (call 1 4.14e-3 -> 3.74e-3, call 2 -> 6.08e-3, stopped). I use the file as named (nothing above k 319 by the exact
resample). `build_seed_rn.py` (exact resample, 4 s) -> `kf/kfs_M384.npz`; `set_kf.py` (copy with meta kfreeze 346 / 320, arrays bit for bit, selftest `--mutate=arrays|meta` exit 1) ->
`kf/kfs_M384_kf346.npz`, `_kf320.npz`; `plan_all.py` (the kernel's own plan at M 384, as for the M 384 call) -> `kf/kfp_M384_kf346.npz`.

**Run.** `pilot.py` on `kf/kfp_M384_kf346.npz`, tag nhkf346, folder `kf346/`, `HP_DENSE_M_MAX=384`, 8 threads at nice 10, beside block_split (10 threads), cap 5 h (`timeout 18000`),
the march's stop rules: `--it_max 8 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --tol 1e-20 --floor_cut 10`. kfreeze 320 afterwards the same way, a new 5 h cap, only if 346 converges.
Costs seen in the code: `plow_odd(M, kf)` is formed in mpmath once per solver (M 64, kf 57: 2.7 s; M 384, kf 346: about 25.5e6 cosines, 9 min single-threaded by that rate).

**Reading (t5's, with the added bar).** FREEZE WORKS if kfreeze 346 converges under the stop rules and |Delta(kf 346) - Delta(kf 320)| <= 0.1 |Delta(M 384, kf 346) - Delta(M 320)|.
FREEZE MASKS if both converge but the first difference is above 0.1 of the second. NO if kfreeze 346 does not converge (its calls posted). Added: a call whose max|dz| is above 1 is reported
as the edge mode again, with the share of the step at k >= 0.9 M (`dz_bands.py`, call state `_ckpt.npz`). Delta(M 320) is the converged M 320 value at this D, which does not exist yet:
the comparison needs a converged M 320 reference (the three M 320 states at hand are not converged; open question for t5).

| quantity | forecast |
|---|---|
| start \|F\| (max, kernel plan, kfreeze 346) | 8e-3 (4e-3 to 2e-2): M 320's start 4.14e-3 times the M 384 factor 1.9-2.8 seen on it2 (6.08e-3 -> 1.16e-2) |
| max\|dz\| of call 1 | 1 (0.05 to 40); P(above 1) 0.5; the weak vectors sigma_0, 2, 3 (k 373-379) are pinned, sigma_1 (k 51) and the lower ones stay |
| \|F\| after call 1 | 5e-3 (1e-3 to 2e-2); P(cut >= 3x) 0.4 |
| calls completed in the 5 h cap | 3 (2 to 4) at about 90 min each |
| P(converges to 1e-20 in the cap) | 0.15 (3 calls are the cap's worth; the M 320 calls at this D took 3-7) |
| time of one dense Jacobian | 4000 s (3000 to 7000): the block run's f64 step was 3731 s at 8 threads alone, here 8 threads beside a 10-thread job |
| time of its dense f64 LU (n = 33793, 2.6e13 flop, blocked SIMD, threaded) | 400 s (100 to 2000) |
| memory peak of the process | 18 GB (9 to 28): 9.14 GB matrix, in place or with a zero lo copy (lu_info counts 16 bytes per entry) |
| Delta after call 1 | 2.07836 (2.07830 to 2.07840), Delta0 2.0783652208 |
| Delta converged, kf 346 | 2.078365 +- 1e-5; not forecast to the digits |

## Order D amended (t5 hc 15:00 UTC; written 15:02 UTC, before any result)

Reference at the same freeze: **M 320, kfreeze 288 (0.9 M), D 3.010875**, from the same predicted start (`nh310875s_D3.010875_M320.npz`, its stored M 320 plan, kfreeze 288 in the meta by `set_kf.py`:
`kf/kfs_M320_kf288.npz`), dense f64 with `HP_DENSE_M_MAX=320` (6.4 GB matrix), the same stop rules as the M 384 solves, cap 5 h, 12 threads, started when block_split ends
(`run_kf320m.sh`); with M 384 kf 346 (8 threads) that is 20 threads. Then M 384 kf 320 as planned (new 5 h cap).

Reading (t5's):
- FREEZE WORKS if M 384 kf 346 and M 320 kf 288 both converge and |Delta(384, kf 346) - Delta(384, kf 320)| <= 0.1 |Delta(384, kf 346) - Delta(320, kf 288)|.
- FREEZE MASKS if all three converge and the first difference is above 0.1 of the second.
- NO if M 384 kf 346 does not converge: its calls and the max|dz| bar (a call with max|dz| > 1 is the edge mode, with the share of the step at k >= 0.9 M) are posted.

| quantity | forecast |
|---|---|
| Delta(384, kf 346) - Delta(320, kf 288) | -1.3e-6 (-5e-6 to -3e-7): -2.7e-8 at D 3.022 (delta_tilted_lowD.csv), doubling every 0.002, 5.6 doublings to 3.010875; the freeze's own shift is not in this scale |
| Delta(384, kf 346) - Delta(384, kf 320) | 1e-7 in size (1e-9 to 1e-6): the pinned modes lie in k 321-346, F carries 0.015 of its p1 energy above 0.9 M |
| P(FREEZE WORKS \| all three converge) | 0.35 |
| M 320 kf 288: start \|F\| | 4.14e-3 (the stored state's, 3e-3 to 8e-3; freezing drops rows and pins modes, F changes only through them) |
| M 320 kf 288: max\|dz\| of call 1 / \|F\| after | 0.3 (0.05 to 3) / 2e-3 (3e-4 to 6e-3) |
| M 320 kf 288: P(converges to 1e-20 in 5 h) | 0.4 (the unfrozen M 320 calls here did not converge in 2 calls, the weak vectors were not the cause there as far as known) |
| M 320 dense Jacobian / LU | 2300 s (1700-4000) / 230 s (60-1100), the M 384 forecast scaled by (320/384)^3 |
| M 320 memory peak | 12 GB (6.5-19) |
| P(M 384 kf 346 converges) | 0.15 as forecast above |

## ks probe --ref check (finished 15:02 UTC)

ks 250's F is bit-equal to jac_diag's `nhd17m384_D3.010875_M384_F.npz` (checks: ks twice bit-equal True; ks 0.5x changes the horizon block True; bit-equal to jac_diag's F True; verdict NO stands).

## block_split at M 384 (finished 17:19:27 UTC): NOT HORIZON-DRIVEN

Run 14:52:12-17:19:27 (f64 step 8834 s at 10 threads beside kf 346 and, until 15:02, the ks --ref check; block-storage staircase LU, memory peak 2.09 GB, CPU 8.70e4 s). Files `block_split_m384.{md,out,rc}`, `block_split_m384_dz.npz`.
Checks: max|dz_h + dz_r - dz| 3.6e-15 (bar 1e-6 max|dz|); (post - start)/lam equals dz bit for bit (|dz_call - dz|/|dz| 0); max|dz| 33.85150867 = the logged one.

| | dz_h (block 21 only) | dz_r (the rest) | dz |
|---|---|---|---|
| \|.\|_2 | 2.80 | 142.4 | 143.45 |
| max \| . \| | 0.742 | 33.1 | 33.85 |
| p1 energy at k >= 0.9 M | 1.25e-2 (share 0.0005) | 23.1 (share 0.9658) | 23.9 |

Cross term 2<dz_h,dz_r>/|dz|^2 = 0.0142. By bin of M/10, dz_h carries 4e-4 of dz's p1 energy overall (0.041 of 107) and 5e-4 in the top two bins; dz_r carries the rest in every bin.
The edge mode of the step comes from the rest of F (blocks 0-20; block 6 holds 0.418 and block 7 0.071 of |F|^2), not from the horizon block, although block 21 holds 0.439 of |F|^2.

Scoring of the forecasts of 14:28: sum check < 1e-9 (P 0.95): hit (3.6e-15). |dz_call - dz|/|dz| < 1e-6 (P 0.6): hit (0). E(dz_h)/E(dz) 0.2-0.8: **miss** (4e-4). P(HORIZON-DRIVEN) 0.4: the verdict is the other one.
|dz_h|_2/|dz|_2 0.2-0.8: **miss** (0.020). f64 step 6500 s (4500-9000): in range, near the top (8834 s); solves < 300 s: hit (1 s); total under the 3 h cap (P 0.9): hit (2 h 27 min).

## block_multi: blocks 6, 7, 21 and the rest at M 384 (t5's order of about 17:30 UTC; written 17:23 UTC by the clock, before the run)

Tool `block_multi.py` (selftest passes; `--mutate=mask|edge|norm|sum|band` each exit 1; the report path replayed on block_split's stored parts: sum, bit-for-bit match to the earlier dz and
dz_h, shares 0.0005 / 0.9658 as before). One f64 factorization on the it2 M 384 state, solves with -F_b for b in 6, 7, 21 and the remainder (all other blocks and the phase row), 8 threads,
cap 3 h, `run_bmulti.sh` (unit i1153bmu): starts only when fewer than two pilot jobs run, i.e. after kf 346 ends or is stopped at t5's 19:30 UTC cap, never as a third job beside kf 288 and kf 346.
Shares are of the p1 energy at k >= 0.9 M (sum of squared harmonic amplitudes); the 0.8-0.9 M band is posted beside it (the edge mode is flat from 0.8 M: bins 307-344 and 345-383 hold
22.7 and 25.0 of dz's 107).

Geometry (meta nodes, plan; block b of 0 < b < 21 is the segment from node b-1 to node b, since match_node defaults to K-1 and every segment runs outward):

| block | from node to node | x range | ln x span | ratio | plan steps | max abs F (it2 state) | share of \|F\|^2 |
|---|---|---|---|---|---|---|---|
| 5 | 4 -> 5 | 0.00125 -> 0.0025 | 0.693 | 2 | 115 | 1.8e-3 | 0.039 |
| 6 | 5 -> 6 | 0.0025 -> 0.005 | 0.693 | 2 | 418 (kf 346 plan) | 4.79e-3 | 0.418 |
| 7 | 6 -> 7 | 0.005 -> 0.02 | 1.386 | 4 | 2538 (the valley segment) | 1.61e-3 | 0.071 |
| 8 | 7 -> 8 | 0.02 -> 0.05 | 0.916 | 2.5 | 82 | 6.9e-4 | 0.013 |
| 21 | node 20 (0.975) -> horizon | | | | | 1.16e-2 | 0.439 |

(Plan steps from `kf/kfp_M384_kf346.npz`'s kernel plan: [6, 11, 21, 48, 115, 418, 2538, 82, ...] for segments 0-7, i.e. blocks 1-8; so block 6 has 418 and block 7 has 2538 steps; the row for
block 5 should read 115. The ranges are in the state's coordinate x; node spacing in x is the table's ratio.)

| quantity | forecast |
|---|---|
| share at k >= 0.9 M, block 21 | 0.0005 (reproduces the earlier dz_h to 1e-6) |
| share, block 6 | 0.45 (0.10 to 0.80) |
| share, block 7 | 0.15 (0.02 to 0.40) |
| share, rest (blocks 0-5, 8-20, phase row) | 0.35 (0.10 to 0.70) |
| P(block 6 alone > 0.5) | 0.40 |
| P(some single part > 0.5) | 0.60 |
| cross term sum_(i != j) <dz_i, dz_j> / \|dz\|^2 | 0.03 (-0.2 to 0.3); it was 0.014 for the 21 / rest split |
| f64 step | 6000 s (4000 to 9500): 8 threads, beside kf 288 (12 threads) only; the block_split step took 8834 s at 10 threads beside kf 346 |
| solves | 5 s in all (1 s each in the last run) |
| check bars | sum 1e-14 max\|dz\|; call step and max\|dz\| 33.85150867 reproduced; the 21 part against the earlier dz_h to 1e-6 |
| memory peak | 2.1 GB |

## M 320 kf 288 reference: ended at the start gate (17:23:30 UTC, rc 1)

`kf288m320/pilot.out`: start |F| 3.05 (1858 tilted steps, 235 s), above the pilot's `--start_max 0.4`, so no Newton call. `set_kf.py` leaves the arrays; the solve pins p1 harmonics k > 288 to 0, and the M 320
state holds p1 harmonics there (k 289: 0.41, 297: 0.29, 305: 0.24, 313: 0.097). The frozen formulation at this state is another point from the unfrozen one (|F| 4.14e-3). At M 384 kf 346 the
start |F| was 4.83e-3 because the resampled state has nothing above k 320. Forecast scored: start |F| 4.14e-3 was wrong for the frozen formulation (P(converge) 0.4 stands unscored). Awaiting t5: rerun
with `--start_max 10` (recommended), or drop the reference.

Early block_multi start: the waiter started it at 17:23:39 (one pilot job left) against t5's order; stopped 17:23:53, log kept in scratch only, waiter now waits for kf 346 to end; timer `i1153kf346cap` stops kf 346 at 19:30 UTC.

## t5's 17:30 UTC decision: drop the M 320 kf 288 reference (choice c); block_multi runs beside kf 346; kf 320 forecasts (written 17:25 UTC by the clock, before kf 320 starts)

Recorded result: the M 320 kf 288 run ended rc 1 at 17:23:30 UTC with no call; start |F| 3.05 because the state holds p1 harmonics above k 288 (k 289: 0.41) which the freeze pins to 0. It is another problem, not a reference.
block_multi started 17:25:03 UTC beside kf 346 (unit i1153bmu, 8 threads). kf 320 at M 384 (`run_kf.sh 320`, unit i1153kf320) starts when the kf 346 pilot has ended or been stopped at 19:30 UTC.

What the freeze does to the bands: p1 harmonics above the cutoff are pinned to 0, so the step's p1 has no energy there. For kf 346 the bands k >= 0.9 M (347 and up) are empty by construction; the live band is 0.8-0.9 M (k 307-345), and the weak
directions may sit just under the cutoff (mm5). For kf 320 the live band is k 288-319 (0.75-0.83 M) and 0.8-0.9 M holds only k 308-319. So the reportable shares are: share at 0.8-0.9 M, and share within 10% of the cutoff (0.9 kf to kf).
The "largest |p1| above k 346 in the end state" is 0 by construction (pinned, and the start has nothing there). The measurable form: the frozen-out harmonics of the unfrozen F, i.e. at the converged kf state the residual rows the freeze drops
(p rows above 346 at the horizon block) and the unfrozen |F| there; one residual evaluation, cheap, and I will give it with kf 346's result.

| quantity | kf 320 forecast | kf 346 forecast (stands) |
|---|---|---|
| start \|F\| (kernel plan) | 4.83e-3 (4.8e-3 to 5.0e-3): same state, nothing above k 320 | 4.83e-3 (seen) |
| call 1 max\|dz\| | 3 (0.2 to 40), P(> 1) 0.55 | 3 (0.2 to 40), P(> 1) 0.5 |
| share of step energy in the live band | 0.5 (0.15 to 0.9) at k 288-319 | 0.4 (0.1 to 0.9) at 0.8-0.9 M |
| P(converges within 8 calls) | 0.25 | 0.15 (stands) |
| Delta(kf 320) - Delta(kf 346), both converged | 1e-7 (1e-9 to 1e-6), sign unknown | |
| M 384 minus M 320 at D 3.010875 | -1.3e-6 (-5e-6 to -3e-7) (stands) | |

## unfrozen_resid.py (t5's 17:30 UTC order): the frozen state's residual with and without the freeze

Tool `unfrozen_resid.py` (selftest passes; `--mutate=rows` and `--mutate=kf` each exit 1). Pilot on the kf 346 start state (`unfrozen/start_kf346.{md,out,rc}`, 4 threads, rc 0, about 10 min): frozen and unfrozen |F| both 4.825244e-3; the
residuals agree bit for bit outside the horizon block's p rows; the unfrozen p rows' harmonics above k 346 reach 2.4e-8 (at k 347), the frozen ones 2e-15. This is the baseline for kf 346's end state, if it converges. Per-block max|F|
of the start: block 6 4.825e-3 (largest), block 21 4.33e-3.

## kf 346 call 1: no decrease along the f64 step (log line 18:20:13 UTC); kf_step.py

`kf346/pilot.out`: "newton 0: |F| 4.83e-03: no decrease along the f64-Jacobian step; retrying with the exact Jacobian". Call 1 began 15:16:51; the f64 step (dense Jacobian, LU, solve) plus 11 halvings of about 140 s each ended 18:20:13, so the step
took about 2.6 h (forecast 4000 s, range 3000-7000: missed by 2.4x, beside block_multi and two other jobs at times). The retry is `s.newton`, the dense double-double Jacobian and LU at n = 33793, expected not to end before the 19:30 cap.
The pilot logs no max|dz| for a rejected step and saves nothing, so the bar (max|dz| > 1; shares) cannot be read from the run. `kf_step.py` (selftest passes; `--mutate=band|cut` fail) repeats the f64 step, saves dz first, reports max|dz| and the p1 shares
(k >= 0.9 M, 0.8-0.9 M, within 10% of the cutoff, above it), and writes the residual along lam = 1 ... 2^-10, with no exact retry. Proposed to t5 at 18:51 UTC; not started.

## kf 346 f64 step, exact directional derivative (t5's 18:51 order; forecasts written 2026-12-11 19:04 UTC, before the run)

kf 346 stopped 18:57 UTC (unit and cap timer and the kf 320 waiter stopped; kf 320 held). `kf_step.py` extended: dz saved first (`kf346step/step_dz.npz`), shares by band and by field, exact J dz in dd (Solver.jvp, cut True and False) with per-block |F_b + (J dz)_b| / |F_b|, F.(J dz) / (-|F|^2), the same jvp with the freeze off (projector check), line residuals lam 1 ... 2^-10 per block, the unfrozen residual at the best lam. Selftest passes; `--mutate=band|cut|dir|blocks` each fail. Dry run at M 256 kf 230 with a planted dz (`--dz_from`) ran stages 2-5 to the end (332 s at 2 threads). Same state, same code as kf 346's call 1: the f64 step is deterministic up to thread order.

Forecasts (median, range):
- f64 step plus stages: 11000 s total (9500-13500), cap 12600 s; P(all stages finish inside the cap) 0.65. dz is on disk when the solve returns, so a cap hit after stage 1 loses only the jvp stages (rerun with `--dz_from`).
- max|dz| 10 (0.5-100); |dz|_2 well above 1.
- k >= 0.9 M share of dz's p1 energy 0.05 (0.001-0.5); 0.8-0.9 M 0.10; within 10% of kfreeze 0.20; above kfreeze 0 (pinned; the stage-4 check reads it).
- |F + J_exact dz|_2 / |F|_2: 0.5 (0.01-5). P(< 0.1) 0.30 (the f64 direction is a good Newton direction and frozen F and J mismatch); P(> 1) 0.35 (J_f64 far from J_exact).
- F.(J dz) / (-|F|^2): P(0.5-1.5) 0.45, P(< 0) 0.25 (not a descent direction even exactly).
- jvp with the freeze on and off differ only in block 21's first M rows: P 0.85; the p1 content of dz above kfreeze is 0 to 1e-12: P 0.9.
- Line: the no-decrease down to 2^-10 reproduces: P 0.9; the best |F|_2 is within 1% of the start: P 0.8.
- Unfrozen max|F| at the best point is within 3x of the frozen max|F|: P 0.7 (it equals the start's 4.8e-3 at a point that did not move).
- Block with the largest |F_b + (J dz)_b| / |F_b|: block 21 (horizon) P 0.35, 7 P 0.25, 6 P 0.15, other 0.25.

## block_multi M 384 result (19:33 UTC, unit i1153bmu, rc 0)

Step 7426 s (forecast 6000, range 4000-9500: in range). |F| 1.1595e-2, |dz|_2 143.45, max|dz| 33.8515 (matches the logged value; dz equals block_split's to 0.0; block 21's part equals its dz_h to 0.0). **Edge mode driven by block 7.** Shares of the k >= 0.9 M energy (23.92): block 6 0.2351, block 7 1.8766, block 21 0.0005, rest 0.0115; of the 0.8-0.9 M energy (23.03): 0.3221, 1.6415, 0.0005, 0.0202. Cross terms sum_(i!=j) <dz_i, dz_j> / |dz|^2 = -0.5593 (blocks 6 and 7 partly cancel). Top two order bins (k 307-383): block 7 holds 36.6 and 46.9 of the dz totals 22.7 and 25.0. Forecast P(block 6 alone > 0.5) 0.40: no. t5's 19:30 report was sent twice; the first send timed out at 95 s and the second too, so receipt is unconfirmed (hc read also unavailable).

## renode7 (t5's order at 20:04 UTC), forecasts before step 1
Step 1 (segments 5-8 at M 384, the it2 start state; per block the largest harmonic amplitude at k >= 0.9 M among the node's p, m, a, c, and p1/c0 for the centre): longest-in-measure segment = block 7 (the valley, x 0.005-0.02): P 0.6; block 6 0.2; block 8 0.1; block 5 0.1. Its amplitude at k >= 0.9 M exceeds block 6's by more than 3x: P 0.5.

### renode7 step 1 result (20:05 UTC) and a blocker on step 2
`edge_amp.py` (selftest passes; `--mutate=edge|node` fail), table in `renode7/edge_amp.md`. Segments (x range, ratio, plan steps): 5 0.00125-0.0025 (2, 115), 6 0.0025-0.005 (2, 422), 7 0.005-0.02 (4, 2541), 8 0.02-0.05 (2.5, 81). The start state's own amplitudes at k >= 0.9 M (345.6) are all 1e-13 to 1e-16 in every node and field (it is the M 320 state resampled), so the state does not rank the segments: the largest is node 7's a, 1.6e-13 at k 348; node 6's a 5.7e-14; the others below 3e-14. Forecast (block 7 longest, P 0.6) holds by length (0.015 in x, ratio 4, 2541 plan steps against 422) and not by this amplitude measure (node 7's a is 2.8x node 6's, below my 3x line).
Step 2 as ordered is not possible with relayout.py or the present kernel: (1) `Solver.set_tilt` (python.rs:675) accepts only [xa, xb] that are two consecutive nodes, so a node inside [0.005, 0.02] is an error; (2) relayout.py renodes and solves in the x chart, in which the valley cannot be marched (the design record's x-march gap is -2.4e-3: c - x turns zero). `Tilt::covers(x0)` (model.rs:186) already tests each Taylor step by x0 in [xa, xb), so a mid node on the tilted slice xi = xi_mid (x = xi + h beta) looks supported by the stepper; the change is the set_tilt check, pilot.Chart (one tilted segment, self.b) and a node-insertion tool like node_half.py but inside the tilted segment.
