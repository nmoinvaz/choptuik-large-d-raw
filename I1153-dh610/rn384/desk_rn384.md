# desk_rn384: predicted dDelta(M 384 - M 320) at D 3.026, 3.022 and 3.030 (#1153, t5's order of 2026-12-09 ~01:15 UTC; written 2026-12-09 01:2x UTC, before any solver call or probe)

Machine dh610. Recipe: macm3's (raw I1153-macm3, desk/resample_rn3024.md, build_rn.sh, run_rn384_3024.sh). Inputs measured so far, same chart (re-noded, K 20, designed h, A 1.45e-3):
dDelta -3.97417e-9 at 3.028 and -1.379538e-8 at 3.024 (macm3, 2 Newton calls each). The 3.020 value is not reported yet (macm3 due ~02:40 UTC); this file gets a line when it arrives.

## Premise of each seed
| D | seed (M 320 state) | git blob | sha256 | Delta (M 320) | state |
|---|---|---|---|---|---|
| 3.026 | march/mq_D3.0260_M320.npz | 37f4ceacd0832ffaa921b9f93b11d6f12f0d70b1 | d03f87c283b2b2f27ff390e1cb6a9f030bbf0fdf619d8fe6a494182a793f8b42 | 2.2718554641530189243506213171582748181044482198336 | converged, reason tol, 3 steps, \|F\| 4.89e-14, 2084 tilted steps, rev 27a20667 |
| 3.022 | march/mq_D3.0220_M320.npz | 9b07f1d389437454dfd6c34744f6385e3fbcc938 | a3921ca94b490540fad38749e2da78ddd2506f6acb6253ede56447622c4cd2cf | 2.2271229748996523928665081334458762061541536609460 | converged, reason tol, 4 steps, \|F\| 2.03e-17, 1991 tilted steps, rev 27a20667 |
| 3.030 | pilot/p5y_D3.0300_M320.npz | 18fa0bd4b94b49d77a884849efda2dff7fcf76d0 | 10613f5594030baf467ad109272a7332e0e8e3ffce8f831539e11fcd05f394dd | 2.3132677466802840158901721211689694477871114269052 | converged, reason floor, \|F\| 1.11e-28, 2103 steps, OLD layout, A 2.5e-3, rev 4692a7b8 |

- 3.026 and 3.022 are the solve's own file (mq, as macm3 used at 3.024), not a replan: neither has an mqr state, and the M 384 plan needs the larger step count.
- 3.030 is NOT on the re-noded chart. The re-noded march ran 3.028 downward, so no re-noded M 320 state exists at 3.030. Its seed would sit on the old chart (valley under-resolved,
  margin 9.2e-5 against 5.4e-4), where macm3's own M 384 solve from this same state stopped at |F| 4.3e-4 after 3 calls (probe 1.11e-3; cuts 1.55, 1.49, 1.11; Delta within 1.2e-8 of
  dh610's). So a dDelta at 3.030 is a change of chart and resolution together, and is not the same test as at the other rows. Run only if t5 confirms after this note.
- Seeds (this folder): seed384_from320_D3.0260.npz and _D3.0220.npz, from rn384/build_seed_rn.py (macm3's) with resample_z method exact. The venv-1153 hpkernel predates the exact method,
  so rn384/rs_exact.py holds main cb6c9ab96's resample code verbatim (sha256 5209e455...). Band-limit tails 5.3e-17 / 1.1e-16 (3.026), 6.6e-17 (3.022); round trip 1.6e-19 to 6.5e-19.
- Code: worktree ~/Source/choptuik-1153-renode (wip/i1153-renode b9810d80), venv ~/Source/venv-1153: the build that made these M 320 states (27a20667 line). macm3's M 384 runs used main cb6c9ab96.
  hp/i1153/pilot.py is the same in both; hp/src differs (9 files at 27a20667 per t5's note). No bit-identity check between the builds has been run; a difference between my dDelta and
  macm3's would be read with that in mind.

## Scaling and predictions
Block-0 spectral tail |c_k| at k = 193 / 241 / 289 / 313 of the M 320 states (the same measure as macm3's tails_rn.py):
| D | 193 | 241 | 289 | 313 |
|---|---|---|---|---|
| 3.028 | 2.580e-1 | 7.514e-2 | 1.256e-2 | 3.141e-3 |
| 3.026 | 3.192e-1 | 9.756e-2 | 1.666e-2 | 4.146e-3 |
| 3.024 | 3.983e-1 | 1.284e-1 | 2.224e-2 | 5.509e-3 |
| 3.022 | 5.015e-1 | 1.709e-1 | 2.990e-2 | 7.298e-3 |
| 3.030 (old chart) | 2.104e-1 | 5.844e-2 | 9.607e-3 | 2.416e-3 |
Growth per 0.002 at k 241 to 313: 1.30 to 1.33 (3.028 to 3.026: 1.24 / 1.30 / 1.33 / 1.32; 3.026 to 3.024: 1.25 / 1.32 / 1.33 / 1.33; 3.024 to 3.022: 1.26 / 1.33 / 1.34 / 1.32).

Scaling: |dDelta| proportional to tail^p, with p = ln(13.795/3.9742) / ln(1.72) = 2.29 from the two measured same-chart points (tail growth 1.72 over 3.028 to 3.024, k 241 to 313),
interpolated and extrapolated with the measured per-0.002 tail growth 1.31 (3.028 to 3.026) and 1.33 (3.024 to 3.022). Cross-check: the measured |dDelta| growth per 0.002, 1.863.
Two same-chart points fix one number, so p is not tested by the fit; the third and fourth rows (this task, 3.020) test it. Range: p 2.0 to 3.0, widened by 1.3 for the one-chart base.

| D | central dDelta | range | sigma_1 (model3x) | sigma_csv = 3 sigma_1 | central / sigma_csv |
|---|---|---|---|---|---|
| 3.026 | -7.4e-9 | -(5.0 to 10)e-9 | 5.005e-9 | 1.5014e-8 | 0.49 |
| 3.022 | -2.6e-8 | -(2.0 to 3.8)e-8 | 1.2437e-8 | 3.7312e-8 | 0.70 |
| 3.030 | see below | | 2.014e-9 | 6.0416e-9 | |
(3.026: p = 2.29 gives 3.974e-9 x 1.31^2.29 = 7.36e-9; the 1.863 rate gives 7.40e-9; p 2 and 3: 6.8e-9 and 8.9e-9. 3.022: 1.3795e-8 x 1.33^2.29 = 2.65e-8; 1.863 gives 2.57e-8; p 2 and 3: 2.4e-8 and 3.3e-8.)
sigma_csv is the model3x column of march/delta_tilted.csv (formula 3 exp(a + b D), (a, b) = (669.54377586, -227.57986490)); sigma_1 is a third of it.

Bins (against each row's sigma; as in macm3's desk files):
- bin 1: |dDelta| <= sigma_1 (the model's 1 sigma overstates the change by sigma_1 / |dDelta|);
- bin 2: sigma_1 < |dDelta| <= sigma_csv (inside the csv bar; the model's 1 sigma is low by |dDelta| / sigma_1);
- bin 3: |dDelta| > sigma_csv (the csv sigma is understated by |dDelta| / sigma_csv).
My probabilities (a judgment, not a computation):
| D | bin 1 | bin 2 | bin 3 |
|---|---|---|---|
| 3.026 | 10% | 80% | 10% |
| 3.022 | 3% | 70% | 27% |

3.030 (old chart, if run): the old-chart pairs of macm3 (m384/: -2.0e-9 at 3.038, -1.15e-8 at 3.036, -9.8e-8 at 3.033, -1.8e-7 at 3.032) grow 1.84 per 0.001, which gives about
-3.3e-7 at 3.031 and -6e-7 at 3.030. Central -4e-7, range -(1e-7 to 2e-6): bin 3 at 90%, and the 1e-6 branch guard may fire. This extrapolates the chart whose valley I judge under-resolved
(margin 9.2e-5), and its M 384 solve already stalled, so I give it no weight as a test of sigma. If it does not converge, the report is the plateau, not a dDelta.

## Other predictions
- Start |F| of the resampled seed (probe, one residual, --it_max 0): tail growth from 3.028 (1.25e-4) and 3.024 (2.49e-4) goes as tail^1.24 (measured over 3.028 to 3.024).
  3.026: central 1.7e-4 (range 1.2e-4 to 2.4e-4); 3.022: central 3.6e-4 (range 2.5e-4 to 6e-4). (3.020 measured 5.41e-4.)
- Calls: two Newton calls then the finalizer (F1 = c1 F0^2 with c1 1.36 to 1.46, F2 = c2 F1^2 with c2 2.4 to 2.8): 3.026 F1 about 4e-8, F2 about 4e-15; 3.022 F1 about 1.9e-7, F2 about 1e-13. A third call only if F2 > tol 1e-12.
- Time: unmeasured on dh610 at M 384 (an M 320 call took 1230 to 1305 s on 10 threads, 0.6 s per step; macm3's M 384 took 1.8 to 2.0 s per step on 8 threads). The probe sets it: I give the
  per-step time from it and a predicted end before call 1. Plan: 2084 steps (3.026), 1991 steps (3.022), 6 threads each, nice 10.

## Stop rules (macm3's)
floor; cut with --min_cut 2; two lam <= 0.125 in a row; gate (--gate_calls 3 --gate_F 1e-3); --tol 1e-12, no replan; --start_max 0.4; branch guard |Delta - Delta(M 320)| > 1e-6;
no call starts when its predicted end (now + the measured call time) is after the cap end. Cap: 4 h from ~01:15 UTC, ends 05:15 UTC. Last call's end time is judged by the previous call's wall.
The Newton convergence error of dDelta is stated as at 3.028 (the last step's dDelta per unit input |F|); dDelta is a resolution change, not an error bar on Delta(M 384).

## Probe (written 2026-12-09 01:21 UTC, before call 1; rn384p_D*_M384.*, one residual each, 6 threads, both at once)
| D | start \|F\| | predicted | margin | tilted steps | residual wall |
|---|---|---|---|---|---|
| 3.026 | 1.73e-4 | 1.7e-4 (1.2e-4 to 2.4e-4) | 5.380e-4 | 2084 | 25 s |
| 3.022 | 3.58e-4 | 3.6e-4 (2.5e-4 to 6e-4) | 5.544e-4 | 1991 | 24 s |
Both inside. Time per Newton step, scaled from macm3 (44 s residual, 1.9 s per step at 2051 steps: ratio 90): about 1.1 s per step, 2300 s (3.026) and 2200 s (3.022) per call,
with the two runs sharing the machine (+20% allowed). The runs start at about 01:25 UTC; two calls end about 02:45, a third by 03:30. The cap end 05:15 UTC leaves room.

## 3.030 skipped (t5, 2026-12-09)

D 3.030 is not re-solved. Its M 320 row is on the old layout, so a dDelta against an M 384 solve would mix the chart change with the resolution change and measure neither. The row keeps its M 320 value (2.3132677466802840158901721211689694477871114269052) and its σ_csv 6.0416e-9. The prediction above (about -4e-7, bin 3 at 90%) is withdrawn and not scored.

## Result 3.022 (2026-12-09 04:06 UTC), scored

| Item | Predicted | Measured |
|---|---|---|
| F after step 1 | 1.9e-7 | 1.93e-7 |
| F after step 2 | 1e-13 | 1.78e-13 |
| dDelta (M 384 − M 320) | −2.6e-8 (−2.0 to −3.8e-8) | −2.7349e-8 |
| Bin (σ₁ 1.2437e-8, σ_csv 3.7312e-8) | 2 (70%) | 2, at 0.73 of the bar |
| Wall per step | 2200 s | 5225 s and 4653 s (missed by 2.1–2.4×) |

- Step 1 moved Delta by −1.32e-9 and step 2 by −2.60e-8. A first-step reading alone gave 1/20 of the final dDelta.
- Smallest pivots of the Jacobians: 3.9e-5 (step 1 and step 2).
- Newton convergence error: the last step moved Delta by 0.135 per unit input |F|, so the remaining |F| 1.78e-13 implies about 2.4e-14 (an estimate from that ratio, not a bound).
- The pilot's `converged` is false because `--it_max 2` ended the loop before its |F| < tol (1e-12) test; |F| 1.78e-13 is below tol. The state is saved as `rn384_D3.0220_M384_fail.npz` for that reason (sha256 9f6381fac3bb80d52dd68dcc3842bec478f1c76a7b478becedc998ddeef4de8f). A third call would only have logged "|F| < tol: no Newton call".
- Kernel: pilot worktree b9810d80, hpkernel wheel from 4692a7b87 at `/home/nathan/Source/venv-1153/lib/python3.14/site-packages/hpkernel/__init__.py`.

## Result 3.026 (2026-12-09 04:16 UTC), scored

| Item | Predicted | Measured |
|---|---|---|
| F after step 1 | 4e-8 | 4.32e-8 |
| F after step 2 | 4e-15 | 4.73e-15 |
| dDelta (M 384 − M 320) | −7.4e-9 (−5.0 to −10e-9) | −7.2563e-9 |
| Bin (σ₁ 5.005e-9, σ_csv 1.5014e-8) | 2 (80%) | 2, at 0.48 of the bar |
| Wall per step | 2300 s | 5303 s and 5190 s (missed by 2.3×) |

- Step 1 moved Delta by −1.06e-9 and step 2 by −6.20e-9.
- Smallest pivot of the first Jacobian 4.1e-5. The last step moved Delta by 0.144 per unit input |F|, so the remaining |F| 4.73e-15 implies about 7e-16 (an estimate, not a bound).
- |F| 4.73e-15 is below tol 1e-12. The state is saved as `rn384_D3.0260_M384_fail.npz` because `--it_max 2` ended the loop before the tol test (sha256 13cd6dc75cdcc814cf43e5d7f98bd0b048264d6d3219b723ed4a1948354c900f). t5 accepted the same for 3.022: converged as stored.
- Kernel as for 3.022.

## No-Newton call (2026-12-09 04:18 UTC, t5's order)

`run_rn384_tol.sh` resumed each solve from its checkpoint with `--it_max 3`: the loop's |F| < tol (1e-12) test ended it before any Newton step (18 s each, residual and plan only). The records now read reason `tol`, converged true, Delta and |F| unchanged. The `.npz` is byte-equal to the `_fail.npz`. The earlier records are kept as `rn384_D<D>_M384_it_max.json(l)`.

| D | |F| | own plan steps | steps used |
|---|---|---|---|
| 3.022 | 1.78e-13 | 2093 | 1991 |
| 3.026 | 4.73e-15 | 2109 | 2084 |

The own plan is longer than the steps used at both D (the M 320 track's bar 5 would not pass); the march's rule applies that check to its last D only.
