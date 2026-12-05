# desk/resample_3030: can dh610's M 320 D 3.030 state seed M 384? (#1153, t5's desk check, 2026-12-05 20:57 UTC, nothing run on the solver)

Machine macm3. Inputs: raw I1153-dh610/pilot/p5y_D3.0300_M320.npz (converged, floor, |F| 1.11e-28, 2103-step plan, own plan 4922, margin 9.185e-5);
I945-win2/leg/states/lowD343_D3.043150_M320.npz and _M384.npz (both converged x-chart states); my q384_D3.0320_M384.npz and q384a_D3.0320_M384_fail.npz.
Scripts: mdiff.py, spikes.py (this folder; hpkernel.driver.resample_z_numpy, numpy FFT).

Charts (meta): same nodes, kc 100, ks 250, kt 36, kappa 5.5, A 2.5e-3, hmax 0.05, kfreeze None. Different: M 320 vs 384; valley index iv 7 vs 9
(theta 0.0687 vs 0.0736, recomputed by tilt_chart as argmin(c_a - x_a) on the new grid); plan segs (2103 vs my 2391 steps). Layout 4(K+1) = 88 blocks of M plus Delta
(K 21) in both: resample_z applies. The tilt vanishes at the nodes, so the node unknowns do not depend on iv or the plan. pilot.py has no M resampler.

Truncation: M 384 minus resample(M 320) at D 3.04315: max 5.9e-2, 2-norm 0.205 (relative 5.4e-5), Delta entry -1.008e-10 (Delta M 384 - M 320).
Block 0 (p1) carries the slow tail: |c_k| at odd k = 193: 0.42 (3.030, M 320), 0.13 (3.04315, M 320); the median block's |c_k| at 0.85-0.95 M is 1e-10.
Delta of the M 320 state at 3.030: 2.3132677466802840; expected M 384: minus (3 to 5)e-10 (D 3.04315's -1.0e-10 times the 3 to 5 growth of |c_k| at k 240-288).

Start |F| of the resampled state at M 384 on my plan (prediction, written before any solver run): between 4e-4 and 3e-2, central 3e-3.
 low end: |F| = 6.5e-4 |dz| (3.032 call 3: 7.33e-7 for dz 1.13e-3, the soft directions) times the 2-norm 0.6 (0.205 scaled by 3 for 3.030);
 high end: |F| = 4.1e-2 |dz| (3.032: start 2.99e-2 for a start-to-final displacement 0.729) times 0.6.
 F per unit of dz spans 1e2 between directions (pivot ratio 4e9 in call 1), so the desk data fix no better than this range.
Call 2's reach: the second calls at M 384 cut |F| by 28.8 (3.038), 36.6 (3.036), 8.6 (3.033) and 168 (3.032) (jsonl files). Applied to 1.325e-2: 8e-5 to 1.5e-3.
 3.030's first call cut only 4.3 (the first calls at 3.038, 3.036, 3.033, 3.032 cut 95, 107, 50, 243), so the upper part of that range is likelier: about 1e-3.
Verdict: the predicted start (central 3e-3, range 4e-4 to 2.5e-2) is not below what call 2 is likely to reach (about 1e-3, range 8e-5 to 1.5e-3), so the rule says continue the chain.
