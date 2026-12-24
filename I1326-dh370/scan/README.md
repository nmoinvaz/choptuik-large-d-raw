# I1326-dh370/scan: the second echoing solution walked down from D 50 with the double-double solver (form A)

Machine: dh370 (dh370-fedora), session t2h's form S states converted by hp/second_form_a.py, walked with hp/scan_hp.py.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Summary of the all-free walk to D 8.5 (resolved table, radius law, failed trials): the section 'Ninth part' at the end.
Code: branch wip/i1326-scan. t2h's own form S output is in I1326-dh370/low/ and is not touched here.

Contents (2026-12-23). The form A part (first list) is a negative result; the form S part is below.
- conv44, conv44h7, conv50, conv50b, conv55, conv65, conv80: form S to form A conversions (convert.jsonl, states). conv55 holds the flip3 control (not converged, as required).
- relay/: the states relayouted to 7 nodes (0.3..0.9) and the 6-node, ks 300 variant at D 44; try44_* are layout and ks trials at D 44.
- probe/probe.jsonl: foothold probes (5-node states fail, 7-node pass).
- ctrl_a/: control (a), known solution walked three steps down from up3_D23.0433 (history up4_D25.0797, up4_D24.0797; kfreeze 13).
- pintest/, wtest/, walk1/walk3/trial44 attempts: failed walks (no foothold at 5 nodes; at 7 nodes the weak p1 harmonics stop Newton). Kept as the evidence of the failure, not as results.
- logs/: every run's log.

Form S full solves (2026-12-23, 11:00 to 13:30 UTC), hp/second_full.py and form_s.py jump on branches wip/i1326-own-step and wip/i1326-guess. Each D's output is a folder with jump.log, the state `jump_s_D<D>.0000.npz` and one row in walk.jsonl.
- Results kept (M 32, kfreeze 13 unless named): g36 (D 36), w34, w32, w28 (D 28, 26; D 24 failed on the 0.3 grid and is a trial), x24 (D 24 on the 0.2 grid, dd/qd), x20 (D 22, 20, 18), x16 (D 16 fails at kc+20 on 0.2), y16 (D 16, 14 fails on the A rule), y15 (D 15 to 12 pass, D 11 fails at kc+20), k21 and k29 (kfreeze 21 and 29 solved from the kfreeze 13 state of the same D, deg 0; D 24's k21 state is t5's, in t5in).
- Regridded inputs: rg_in (t5's nine states with the 0.2 node, copied from out-1326s/rg), rg48 (the same at M 48), rg15 (0.15 node), rg15k21; t5in holds the two states of t5's I used (m48_D24 and k21_D24).
- Failed trials, kept as evidence and not results: g36free, g36k21 (kfreeze none and 21 from kfreeze 13 states, before the eight-part fit), none26, w24 (killed), m48 and m48b (M 48 fits from far states: horizon block 1.9e13; D 26 near 3 not converged), m48c (M 48 from the M 32 state: step leaves the linear range, float64 start of jump, fixed by t5 in ab3f0071), none48 (kfreeze none at M 48, D 24: Delta settles to 2.17685595618835733 but |F| stays at 1e-12, killed), z18 and z19 (kfreeze 21 fitted from 6 states: Newton step too large, killed), qd/ (quad-double form A attempts).
- logs/ also holds the logs of these runs.

Form S, second part (2026-12-23, 13:20 to 15:45 UTC), same code (form_s.py jump, second_full.py, regrid; branch wip/i1326-guess, plus t5's regrid --xh commit, unused).
- k21/D<D> (D 36 to 12), k29/D<D> (D 24, 20): kfreeze 21 and 29 solved at that D from its own kfreeze 13 state, deg 0, qq/od, M 32. k21/D12 is NOT converged (trial, on the 0.15 grid). k21m48/D<D>: the k21 states lifted to M 48 and re-solved (D 20 and 26 converge, D 16 NOT converged, D 14 killed).
- y11, y10, y085 (D 11 to 8.5, node 0.1, mob 8, ks 504; D 10 in y11 and D 8 in y085 FAIL), y08, y08b (D 8.25 to 7.5, mob 1, ks 200; y08/D8 fails the A rule), y07, y07b, y07c (node 0.05; y07/D7 and y07b/D6.75 FAIL at |F| 1e21, 1e33 from the fit's guess; y07c/D6.875 and D6.75 pass at M 32 but are unresolved rows, see top_harmonic).
- mob1, mob0.5, mob2: D 8.5 deg 0 re-solves at ks 200 with those Moebius parameters; mob1_D<D>, mob1set: the states D 11 to 9 re-solved at mob 1, ks 200, and the set the walk fitted from.
- rg10, rg07, rg05 (+ *in inputs): regrids to nodes 0.1, 0.07, 0.05; xh_in, xh08, xh075: regrid --xh trials at D 8.5 to 11 (not used for any row, t5 chose mob 1 instead).

Form S, third part (2026-12-23, 15:45 to 16:50 UTC): M lifts and kfreeze chains (mob 1, ks 200, dd/qd, deg 0), scripts lift.sh, solve.sh, kchain.sh, resample_m.py, th_M.py (the grid's top harmonic: form_s.top_harmonics reads harmonics 29-32 at every M), lifts.py.
- lift/M<M>_k<k>_D<D>: the state at D lifted to M (seed.npz is the resampled start) and solved at kfreeze k. M48_k13 at D 12, 10, 8.5, 7; M64_k13 at D 10, 8.5 (D 7 M64_k13 is still running, so not here); M96_k13_D8.5 NOT converged (trial). M48_k13_D12 was first tried from the mob 8 ks 504 state (NOT converged, trial, overwritten log in logs/lift_M48_k13_D12*).
- lift/M64_k21..knone_D10 and M48_k21..knone_D10: the kfreeze chain at D 10, each step from the one before; results in logs/solve_*.log and forecast.md.

Form S, fourth part (2026-12-23, 16:50 to 19:00 UTC): D 7 on M 48 and M 64, and the direct-start test (rtable.py makes the table from the logs).
- lift/M48_k21_D7, lift/M48_k25_D7, lift/M64_k21_D7: converged (kfreeze 21 and 25 at M 48, 21 at M 64). lift/M64_k13_D7 converged.
- lift/M48_knone_direct_D7: TRIAL, NOT converged (k 13 straight to none at M 48: first step no progress, |dz| 117). lift/M48_k29_D7: TRIAL, NOT converged (from k21, killed at |F| 1e4, folder not kept; log only), logs/solve_M48_k29_D7.log, and from k25 (killed, stalled at |F| 5e-5). lift/M64_k29_D7: TRIAL, stalled (|F| 0.16) from k21, killed. lift/M96_k13_D8.5: TRIAL, NOT converged.

Form S, fifth part (2026-12-23, 19:00 to 21:00 UTC): all free (kfreeze none) states at D 12, 10, 9.5, 9 ... on M 48 and M 64, each D from the M 32 mob 1 row of its own D lifted at k13, then the ladder k21, 29, 37, 45, none (dfree.sh, kchain.sh). The form S kernel takes M 32, 48, 64 only. Trials, NOT converged: lift/M96_knone_D10 (kernel), and logs free_M48_D9.5, free_M48_D9.75 (all-free jump in D from D 10 and D 12 states: first step |dz| 1e5 to 1e6, lam 0), solve_M48_k13_D9.5 and solve_M64_k13_D9.5 (k13 jump from the D 10 state, |dz| 7e2). free/ holds their dirs, and lift/M48_knone_D12, lift/M64_knone_D12 are the D 12 states (M 64 lifted from M 48 none).

## Sixth part (2026-12-24 00:00 to 01:30 UTC): kc 600, NOT USED states, ratio starts
- kc check (`kc_check.py`): |F| at the same z with kc 260, the state's own kc and twice it. The kc 330 states with free p1 harmonics above k21 are wrong
  (M64_k25_D8.5, M64_k27_D8.5, M48_k21_D8, M48_k29_D8: dirs without suffix) and are NOT USED. Their kc 600 reruns carry the suffix `c600`.
- `M48_knone_D8.5` and every M 48 and M 64 none state at D 9 and above pass at kc 330 (|F| unchanged at 2x kc).
- Ratio starts (`ratio_start.py`, `rsolve.sh`): harmonics above the base state's set from z(k+2)/z(k), `--ref=A,B` takes that ratio per k from all-free states at other D.
  `M48_k21rs_D8c600` (converged, same state as the ladder's k21), `M64_k37rs_D8.5c600` (converged; kc 1200 check fails at 4.1e-17, so NOT USED),
  `M64_knone_rs_D8.5c600` (converged, passes kc 260/600/1200 at 8.3e-27).
- FAILED or killed trials, not data: `M48_k37_D8c600` (non-finite Jacobian), `M48_k33_D8c600`, `M64_k29_D8.5c600` (stalled), `M48_k33rs_D8c600` (start |F| 5e31),
  `M48_k37rs_D8c600` (diverged), `M48_k33_D8`, `M48_k37q_D8`, `M96_k13_D8.5` (kernel limit M 32/48/64), `free/` (all-free extrapolations, fail at step 0).

## Seventh part (2026-12-24 01:30 to 04:55 UTC): D 8.25 and D 8 stall
- D 8.5 is resolved all free: M 48 none 3.5984713564420196, M 64 none 3.5984713563563533 (`M64_knone_rs_D8.5c600`, passes kc 260/600/1200), dM -8.57e-11.
- D 8.25: `*_D8.25c600` states are NOT USED (kc 1200 moves |F| to 1.1e-18 at M 64 k27 and 7.4e-10 at M 48 k31). `*_D8.25c1200` k27 (M 64) and k31 (M 48) converged; M 48 k33 and M 64 k29, k37 stall: dirs `*rs_D8.25c600`, `*rs_D8.25c1200` beyond them are FAILED trials.
- D 8: `M64_k13_D8_FAILED_fromM32` and `_fromM48` (start |F| 52 and 9e-2 in block 0, step 0 lam 0). `M48_k33rs_D8.25c600_FAILED` and `M48_knone_rs_D8.25c600` (killed) are trials.

## Eighth part (2026-12-24 05:00 to 05:20 UTC): centre-series radius and fold watch
- `centre_radius.py` and `logs/centre_radius.jsonl`: radius of the centre series per state (first row is the --mutate control, window 100 to 50). Radius of p's first harmonic is 0.126 (D 12), 0.106 (10), 0.095 (9.5), 0.089 (9), 0.087 (8.5): about 0.0128 (D-2).
- `fold_table_M64.csv` (M 64 none rows D 12 to 8.5) and `logs/second_fold_M64.log`: second_fold.py exits 0, no fold; --mutate=fold exits 1.
- `logs/kc_check4.log`: kc 330 vs 660 checks of the M 64 none states D 12, 10, 9.5, 9: |F| unchanged.

## Ninth part (2026-12-24, 05:00 to 06:00 UTC): summary of the all-free walk, and the centre data
Resolved all-free (kfreeze none) states, mob 1, ks 200, nodes 0.07 (0.1 at D 12), 0.1, 0.15, ..., 0.7, eight-part, jump deg 0 with jac dd, res qd, tol 1e-26.
dM = Delta(M 64) - Delta(M 48). No dk (the M 64 none state against a higher kfreeze at the same M) was done at D 8.5: its k37 state fails the kc 1200 check. Resolved means |dM| <= 1e-9.

| D | M 48 none | M 64 none | dM | kc of the M 64 state | status |
|---|---|---|---|---|---|
| 12 | 2.9025592280325813 | 2.9025592280325340 | -4.7e-14 | 330 | resolved |
| 10 | 3.2262121566594 | 3.2262121566561827 | -3.2e-12 | 330 | resolved |
| 9.5 | 3.3337719766460658 | 3.3337719766372642 | -8.8e-12 | 330 | resolved |
| 9 | 3.4566512645203294 | 3.4566512644954688 | -2.5e-11 | 330 | resolved |
| 8.5 | 3.5984713564420196 | 3.5984713563563533 | -8.6e-11 | 600 | resolved |
| 8.25 | k31 only (3.6779413703265624, kc 1200) | k27 only (3.6779407674099838, kc 1200) | not all free | 1200 | unresolved at M <= 64 |
| 8 | k29 only (3.7641302883, kc 600) | not started (lifts fail) | | | unresolved |

Every none state above passes the |F| check at twice its kc (logs/kc_check4.log; the M 48 ones in logs/kc_check*.log).
Centre series radius (`centre_radius.py`, logs/centre_radius.jsonl; p's first harmonic, last 50 orders, estimator scatter about 4%, the control `--mutate` moves it 4%):
0.1263 (D 12), 0.1061 (10), 0.0951 (9.5), 0.0891 (9), 0.0866 (8.5). Linear fit: 0.0119 D - 0.0158, zero at D 1.33 (median over fields and harmonics: zero at D 2.41).
The radius is about 0.0128 (D - 2); it does not go to 0 near D 8. The first node over the radius rises (0.66 at D 10, 0.81 at D 8.5, 0.89 at D 8.25, 0.91 at D 8),
which is why kc must grow as D falls. Fold watch on the M 64 rows (`fold_table_M64.csv`, logs/second_fold_M64.log): no fold called.
FAILED, killed or not used (all marked as such above): the kc 330 states with free harmonics above k21 at D 8.5 and 8, the kc 600 states at D 8.25, `M64_k37rs_D8.5c600`,
the M 64 lifts at D 8 (`_FAILED_fromM32`, `_fromM48`), `M48_k33rs_D8.25c600_FAILED`, the stalled M 64 k29 and k37 at D 8.25, all-free extrapolation starts (`free/`),
single-ratio starts from a truncated base, M 96 (the form S kernel is built for M 32, 48 and 64 only: python.rs fs_sizes!, ValueError at the first residual call, 2026-12-24 05:01 UTC).

`centre_M64.npz` (made by `centre_npz.py`, log logs/centre_npz.log): the centre data of the M 64 none states D 12, 10, 9, 8.5 (the D 9 and D 10 states are those above; D 8.5 is M64_knone_rs_D8.5c600). Keys per state, prefix `D12_` etc.:
- `_y_x_harmonics` (42, 32) complex: coefficient of x^n (n = 0..41, row n) of y = p - m in the odd tau harmonic k = 1, 3, ..., 63 (key `harmonics_y`). Rows with n even are 0 (y is odd in x).
  Convention: y(x, tau_j) = Re sum_k c_k(x) exp(+i pi k j / M), tau_j = pi j / M, j = 0..M-1, c_k = (2/M) sum_j y_j exp(-i pi k j / M). `_y_scaled_harmonics` is the same in powers of x / sigma, sigma = `_sigma` (0.0625; 0.125 at D 12).
  `_y_tau` (42, 64): the same coefficients on the tau grid. `_series_scaled_pmac_tau` (42, 4, 64): the scaled series of p, m, a, c on the tau grid (multiply row n by sigma^-n).
- `_omega` = 2 pi / Delta (`_omega_str` 30 digits, `_Delta_str`); omega is form S's own definition (form_s.s_to_a: om = 2 pi / Delta).
- `_c0_tau` (64): c at the centre, form S's unknown c0 on the tau grid; `_c0_harmonics` (33) its even harmonics k = 0, 2, ..., 64 (`harmonics_c0`), c0_j = Re sum_k c_k exp(+i pi k j / M) with the k = 0 and Nyquist terms single-weighted (c_k = (2/M) sum for the others, 1/M for k = 0 and 64).
- The series are the kernel's centre series, double-double summed to float64. The harmonics rebuild the tau values to 1e-14 (checked in the script; exit 1 otherwise; `--mutate` drops harmonic 1 and exits 1).

## Tenth part (2026-12-24 05:00 to 05:35 UTC): first node 0.035 and the D 8.375 half step (t5's order)
- `lift/rg035_M64_D8.5`: the D 8.5 M 64 none state regridded to a first node at 0.035 (kc 330, `form_s.py regrid --x 0.035`): blocks <= 8.3e-27, PASS. `lift/rg035_M64_k13_D8.5`: the same for the M 64 kfreeze 13 state, PASS.
- `lift/rg035_M64_D8.5_mob0`: control at D 8.5, hmob 0, ks 200, kc 330: converged with no step, Delta 3.598471356356353304103875908758890121849, equal to the hmob 1 state's to all 40 digits.
- FAILED, not data: `lift/rg035_M64_D8.375_mob0` (jac dd, res qd), `rg035_M64_D8.375_mob0_j16` (the same with --junk 16, which changes nothing: no junk line in its log) and `rg035_M64_D8.375_mob0_qd` (jac qd, res od, 950 s per step): the D 8.5 all-free state stepped to D 8.375 has |F| 1.40e-2, a Newton step |dz| 2.00e6, dDelta -4.73e-3 in all three, and every trial lam 1 .. 1/128 gives |F| inf (a Taylor step goes NaN), so lam 0. The step is the linear solve itself, not rounding. The saved npz in each folder is the unchanged start.

## Eleventh part (2026-12-24 05:50 to 07:20 UTC): D 8.375 ladder fails, D 8.25 reaches none on the 0.035 grid
- FAILED, not data: `lift/rg035_M64_k13_D8.375_FAILED_deg0` (k13 at D 8.375 from the D 8.5 k13 state, degree 0 guess: start |F| 1.4e-2, then 3.7e-2 and 1.3e-1, killed), `lift/rg035_M64_k13_D8.375_deg1_FAILED` (degree 1 guess from the D 9 and 8.5 k13 states: start |F| 4.85e-4, |dz| 12 to 15, lam 0.06 then 0.016, |F| 4.55e-4 and 4.48e-4, 12 min a step, killed at it 2) and `lift/M64_k13_D8.375_deg1_x07_FAILED` (the same on the old grid, first node 0.07: same start |F| and |dz|, |F| 17 after it 0, killed). The first node is not the cause; the guess from the two k13 states cannot be reached by Newton at D 8.375. `lift/rg035_M64_k13_D9` is the D 9 k13 state regridded (blocks <= 5.7e-26, PASS).
- `lift/rg035_M64_k13_D8.25` and `lift/rg035_M48_k13_D8.25`: the D 8.25 k13 states regridded to first node 0.035, kc 330 (blocks <= 4.3e-29 and 1.2e-24, PASS).
- `lift/M64_k{21,29,37,45}rs_D8.25c330` and `M64_knoners_D8.25c330`, `M48_k{21,29,37}rs_D8.25c330` and `M48_knoners_D8.25c330`: ratio-start ladders at D 8.25 from those states (`ladder0825.sh`, `rchain.sh`, refs the none states of D 9 and 8.5, hmob 1, jac dd, res qd, ks 200, kc 330). Every rung converged (the 0.07 grid stalled at k29 and k33). `logs/table0825.md` (from `table0825.py`) is the table. M 64 none: Delta 3.677940767486427055255558054778461780196, |F| 2.4e-27; M 48 none: 3.677940767658156655722207538450399228795, |F| 7.9e-38; dM = M 64 minus M 48 = -1.72e-10. `kc_check.py`: |F| at kc 260, 330 and 660 equal (2.40e-27 and 7.92e-38).

## Twelfth part (2026-12-24 07:25 to 08:27 UTC): D 8 at M 64, D 7 at M 48
- FAILED, not data: `lift/rg035_M64_k13_D8_deg1_FAILED` (k13 base at D 8, M 64, degree 1 guess from the D 8.5 and 8.25 regridded k13 states: start |F| 1.0e-3, then 6.5e-2 and 89, killed) and `lift/M48_k37rs_D7c330_FAILED` (D 7, M 48, k37 rung: |F| 1.8e-6, 3.9e-7, 1.9e-7 at lam 1, not quadratic, killed at 08:26).
- `lift/rg035_M48_k13_D8` (regrid of the M 48 k13 D 8 state to first node 0.035, kc 330, PASS) and `lift/M48_k{21,29,37}rs_D8c330`, `M48_knoners_D8c330`: the M 48 ladder at D 8 (refs the M 48 none states of D 8.25 and 8.5), all converged; none: Delta 3.764091626932482662866451630134, |F| 1.4e-35 (`ladder` run by `rchain.sh 8 48 ...`).
- `lift/rs64_M64_knone_D8`: that M 48 none state resampled to M 64 (`resample_m.py`, start |F| 3.3e-5) and solved with kfreeze none (deg 0, hmob 1, jac dd, res qd, ks 200, kc 330): converged in 4 steps of about 95 s, Delta 3.764091626568799099207080283747685602205, |F| 2.4e-28; dM = -3.64e-10; kc_check: |F| equal at kc 260, 330 and 660. Top harmonics: c(61)/c(5) = 1.4e-5.
- `lift/rg035_M48_k13_D7` (11 nodes, regrid PASS), `lift/M48_k21rs_D7c330` and `M48_k29rs_D7c330`: D 7 at M 48, Delta 4.196062039440106010835459758660 (k21) and 4.195911900439602116396930297598 (k29).
- `dk_D2024.py` (new): Delta(k29) - Delta(k21) at M 32 from the stored states `k29/D20`, `k21in` (D 20 and D 24): -1.3578e-12 and +1.52e-13, exit 0; `--mutate` crosses the D, exit 1; log `logs/dk_D2024.log`.

## Thirteenth part (2026-12-24 08:30 to 12:55 UTC): D 8 at M 80 and 96 (new kernel), the k13 chain, the degree 5 walk of the all-free M 64 state
- `lift/rs80_M80_knone_D8`, `rs96_M96_knone_D8` (resamples of `rs64_M64_knone_D8`) and `rs80_M80_knone_D8_s`, `rs96_M96_knone_D8_s` (solved, new kernel hpkernel from 37446224a, venv-1326k): Delta 3.764091626569094228857700174074 (M 80) and 3.764091626569094901614387143391 (M 96); M 96 minus M 80 is 6.73e-16.
- `lift/M48_k13_D*_c3`, `M48_k13_D7.875_deg3`: the k13 (truncated, not used) chain at M 48 from D 7.875 to 6.375, steps 0.125, degree 3 (`walk13.sh`).
- `lift/M48_k21rs_D7c330g026`, `M48_k29rs_D7c330g026`, `M48_k21rs_D7.5c330g028`, `M48_k29rs_D7.5c330g028` and `M64_k25_D7`, `M64_k29_D7_rs`: M 48 ladder rungs at D 7 and 7.5 (k37 stalls at both).
- FAILED, not data (folders end in `_FAILED`): the k37 and k33 rungs at D 7 and 7.5, `M48_knone_D7.875_deg3`, `M64_knone_D7.875_n1`, `M64_knone_D7.75_n1`, `M64_knone_D7.625_n1`, `M64_knone_D7.5_n1` (`walkn.sh` accepted "NOT converged;" as converged, so the last three started from failed states), `M64_knone_D7.875_j8` (--junk 8: NaN pivot in a worker), `M48_knone_D7.9375_pa`, `_pb`, `M48_knone_D7.96875_pc` (killed at it 1, 2 steps in).
- `lift/rg035_M64_knone_D{10,9.5,9,8.5}`: the all-free M 64 states regridded to first node 0.035, kc 330 (blocks <= 1.5e-23, PASS). `lift/M64_knone_D8.125_d5`, `D8.0625_d5`, `D8.1875_d5`: degree 5 interpolation from six states, 3 steps each. `lift/M64_knone_D7.9375_d5` and lower: `walk5.py` (degree 5 from the six nearest states, step 0.0625); `start_errors.tsv` has each start's |F| and first |dz|.
- `loo.py` (guess vs solved state; `--mutate` adds 1e-6 and the printed error shows it), `ok_check.sh` (the "NOT converged" control for the converged test; `--mutate` fails).

## Fourteenth part (2026-12-24 12:55 to 23:05 UTC): M 80 and 96 lifts D 8.125 to 7.5, the M 64 walk to D 6.875, M 96 at D 7.4375, D 7.00390625 from t5's form A state
- `lift/rs80_M80_knone_D*` and `rs96_M96_knone_D*` (suffix `_s` solved; without it the resample): D 8.125, 7.875, 7.75, 7.6875, 7.625, 7.5625, 7.5 (D 8 is in the thirteenth part). Every solve ends at |F| below 1.3e-24. `liftab.py D...` prints Delta at M 64, 80, 96, the differences and |F|: 96 minus 64 is +1.947e-13 (8.125), +2.958e-13 (8), +4.903e-13 (7.875), +1.015e-12 (7.75), +2.542e-12 (7.625), +1.585e-12 (7.6875), +4.085e-12 (7.5625), +6.446e-12 (7.5); 96 minus 80 at most 2.4e-15. `FAILED` and `_FAILED_seed` folders are not data (`rs80_M80_knone_D7.25_s_FAILED`, `rs80_M80_knone_D7`, `rs96_M96_knone_D7.5_s_FAILED`).
- `lift/M64_knone_D*_d5` and `rg026_M64_knone_D*`: the degree 5 walk of the all-free M 64 state from D 7.4375 down to 6.875 (`walk5.py`, rows in `start_errors.tsv`; D 7 is the degree 5 interpolation from six states incl. 6.99995). Preliminary: the top harmonic of p1 at M 64 (`p1harm.py`) rises from 2.79e-6 (D 7.5) to 1.03e-5 (7.0) and 1.49e-5 (6.875), above the bar 1e-5 from D 7.0 down (the `th_M.py` grid measure in `start_errors.tsv` is another quantity). `M64_knone_D6.84375_*_FAILED`, `M64_dz_it*_D6.84375`, `M64_ks400_D6.84375_d5_FAILED`, `loo_M64_D8.25`, `rl800_M64_D*_KILLED` (relay at 800 s, not data) are the D 6.84375 diagnosis (`dz.py`, `logs/dz_D6.84375.txt`: the first dz of 7.2e-4 is all in p1, peak harmonic 57).
- `p1harm.py` (p1 spectrum, `--mutate`), `logs/p1harm_M64.jsonl` (26 M 64 states), `cmin.py` and `cmin_table.tsv` (min over tau of (c - x)/x per node), `trunc_fc.py` (forecast of the p1 top harmonic vs M and D, `--mutate`).
- `lift/M96_knone_D7.4375_d5it2/jump_s_D7.4375.npz`: M 96 at D 7.4375 from the eight states 0.0625 apart (spread 2.45e-6, `guess_spread.py`, `walkM.py`), saved after two steps, NOT converged: |F| 1.69e-19, Delta 3.98725349883504602388, the weak direction (Delta's gain 1.4e6, 5.6e8, 2.0e9, 3.1e9 over four steps). `M96_knone_D7.4375_d5_KILLED` (the four-step run, log in `logs/solve_M96_knone_D7.4375_d5_run1.log`), `M96_knone_D7.375_d5_FAILED` and `M96_knone_D7.4375_d5_FAILED` (guess spread 5.6e-5 and 1.4e-5), `M96_knone_D7.4375_d5_KILLED_dryrun` (a real solve started by mistake, killed) are not data.
- `lift/fa_D7.0039/startS.npz`: t5's form A state `formA_D7.0039.npz` (D 7.00390625, M 96, float64) as a form S start by `conv_formA.py` (a and a_h dropped; `--mutate` adds 1e-3 to p1 and the printed distance doubles). `lift/M96_formA_D7.0039_s_KILLED`: its solve (deg 0, ks 200, kc 330, jac dd, res qd): start |F| 2.221e-7; it 0 |F| 3.463e-14, Delta 4.194033452891230222; it 1 |F| 3.375e-14, Delta 4.194033452891230232, lam 0.0625. Killed in step 2 at t5's order; no state saved, the iterates are in `logs/solve_M96_formA_D7.0039_s.log`. Value taken: 4.19403345289123 +- 1.5e-14 (spread of the iterates and t5's form A value, not an enclosure); t5's RT solve gives 4.194033452891234806. `m64_at_7.py`: M 64 walk rows interpolated to D 7.00390625, 4.194033452852 (degree 4) and ..2922 (degree 5), so M 64 minus M 96 is -3.9e-11 and +3.1e-11 (`--mutate` moves it by 1.8e-5).
- `forecast.md` F127 to F147 (forecast and score for each run of this stretch).
