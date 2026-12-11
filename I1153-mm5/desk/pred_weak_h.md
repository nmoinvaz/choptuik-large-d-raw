# Order (h): sigma_1..8 of J at the rn M 320 state of D 3.022 and at the nh M 320 states of D 3.0130, 3.0125, 3.0120 (and the D 3.0115 predictor). Predictions, written 2026-12-11 01:52 UTC, before any run.

Tool and settings as order (f)/(g) (`tools/weak_dir.py`, w 8, 24 iterations, 14 threads, f64 LU of one `newton_step`; exact |J x| in double-double), one lane, no Newton.
Inputs: rn `inputs/spectra/mq_D3.0220_M320.npz`; nh `inputs/nh/nh3130r`, `nh3125r`, `nh3120r` (dh610's replanned, converged; 3.0120's |F| 9.4e-29) `_M320.npz` (sha1 in `inputs/nh/SHA1S.txt`);
D 3.0140 is order (f)'s nh3140r (sigma_1 6.0e-7). D 3.0115 has not converged on dh610 (calls 1-2 scored, 01fe488ef), so the probe there is dh610's predicted state
`nh3115s_D3.0115_M320.npz` (not a solution: |F| large). Order (g) found sigma state-independent to 1% (seed against converged, rn M 384), which is why a non-solution is a fair probe of J; I will say so in the report.
Each ± is my estimate by reasoning, not a bound.

Predictions:
1. rn M 320, sigma_1: 3e-7 .. 3e-6 (65%), the same band-edge centre family. 1e-9 .. 3e-7 (15%), 1e-13 .. 1e-9 (15%), null (5%).
   Reason: sigma was 6e-7 at nh M 320 and 8e-7 at nh M 192, flat in M; the cliff appears between M 320 and M 384 (order (f), (g)) and I have no reason to give rn a different M-dependence. This is a guess; order (g) was off by 6 orders with the same kind of reasoning.
2. nh M 320, D 3.0130, 3.0125, 3.0120: sigma_1 within a factor 2 of 6.0e-7 (the 3.0140 value), changing smoothly in D (J depends on D through the equations only), with no jump between 3.0125 and 3.0120.
   The rise of |F2|/|F1|^2 from 3.5 to 98 is the curvature of F (second derivative along the step), which sigma_1 of J does not see. I give 70% to "no jump (ratio sigma_1(3.0120)/sigma_1(3.0125) in 0.7 .. 1.4)", 20% to a drop of the 3.0120 value by more than 1.4x, 10% to a rise.
3. Trend with D: sigma_1 falls toward lower D by 10 .. 40% per 0.0010 (30%), is flat within 10% (45%), or rises (25%). No stronger claim.
4. The weak vectors at M 320 are centre odd block, harmonics near the band edge (k about 0.9 .. 0.99 M), no Delta part above 1e-5, at every D; x_5 type (low-k vector with a Delta part, seen at 3.0140) may appear: 30%.
5. D 3.0115 predictor: sigma_1 within a factor 2 of the 3.0120 value (same as 2.). Controls (a) LU against exact within 3x, (b) random |J r| >= 100 sigma_1 pass at every M 320 state (they did at nh 3.0140).
6. F.u/|F| is uninformative at the converged states (|F| 1e-28); it is informative at the D 3.0115 predictor only if |F| is above 1e-6.

What each outcome supports:
| rn M 320 sigma_1 | reading |
|---|---|
| 3e-7 .. 3e-6 | the drop is between M 320 and M 384 on rn as on nh (a property of high M, about band-edge harmonics beyond k 320), and a D-independent one |
| about 1e-12 | M 320 on rn is already weak: the drop is not between 320 and 384; the nh M 320 value (6e-7) is then special to the nh chart or D 3.014, and the M 192/M 320 flat-in-M statement holds only for nh |
| in between | a gradual fall with M (or chart), the cliff is a slope |
| nh sigma_1 vs D | reading |
| no jump, within 2x | the second-call constant's jump is not the Jacobian's weak direction; it is F's curvature along the step |
| a drop at 3.0120 or lower | the weak direction moves toward the step as D falls: supports the idea that the jump of |F2|/|F1|^2 comes from J's weak directions |

Order of runs: rn mq, nh3125r, nh3120r, nh3130r, nh3115s. A run is not started after 03:00 UTC. Cap 1.5 h from 01:52, so 03:22.
