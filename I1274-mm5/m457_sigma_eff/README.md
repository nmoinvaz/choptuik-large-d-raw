# I1274-mm5/m457_sigma_eff: how strongly the equations hold the walk's d6 noise (check only, no solve)

Machine mm5 (Mac mini M5 Pro). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (t5 order m457, beside the m455 gamma run).
Written 2026-12-17 12:45 UTC, before any evaluation of F on a perturbed state. `build_w.py` and its output `build_w.out` (norms,
exact construction) ran before this README; they evaluate no F.

## Question

The h22 walk's sixth difference in D (d6) of the kept states W60..W66r is 1e-11..1e-10 in c0 and 1e-4 in n6.p (m456), while
|F| of each state is 1e-27. sigma_eff = |F(z+w)| / |w| says how hard the equations pin a perturbation w of the size of that noise.

## Evaluations (all `rii.py --tilt --check_only --sigma 0 --plan stored --threads 4`, nice 10, run from worktree choptuik-1274m)

Base z = W66r's state (`I1153-mm5/frontier/h22/W66_r5/nh30884375h22wr_D3.008844_M320.npz`, sha256 c44820ac...), its stored plan and
chart (D 3.00884375, the npz's own meta; only `zh`, `zl` change). Ordered evaluations:

| # | file | state evaluated |
|---|---|---|
| 1 | `z_wlate.npz` | z + w, w = (20/924) d6 of the states W60..W66r (centre W63 = point 64, trailing W66r = point 67) |
| 2 | `z_wlate_x1000.npz` | z + 1000 w (control) |
| 3 | `z_step.npz` | z + s, s = z(W66r) - z(W65r) scaled to the same max norm as w (smooth step) |
| 4 | `z_wearly.npz` | z + w_early, same binomial combination over W52..W58 (points 53..59, centre W55 = point 56, copy starts), scaled the same way |

Extras, flagged as extras (not part of the order): `z_base` (the unperturbed copy, bit-identical to the stored state; it
must read |F| 2.745e-28 as `checks.log` of m455 did), `z_wlate_nop1` and `z_wlate_p1only` (w without and with its p1 block),
`z_wearly_nop1`, and `z63_wlate`, `z55_wearly` (each w on its own centre state, own meta), with `z63_base` and `z55_base` (the stored
states of W63 and W55) as their references.

w = (20/924) times the sixth-difference vector -z(c-3) + 6z(c-2) - 15z(c-1) + 20z(c) - 15z(c+1) + 6z(c+2) - z(c+3), over the 29,441
entries of the state (p1, c0, 22 nodes x p, m, a, c, m_h, a_h, Delta). The factor 20/924 is the minimum-variance estimate of the centre
state's own noise if the noise is white. z + w, z + 1000 w and z + s are formed exactly (Fractions from zh + zl), then split into hi and lo, so
no float64 rounding of z enters F.

## Norm of |w|

Primary: max over the state, |w|max. The 2-norm is reported beside it. p1 (rms 398, range -2326..1699) carries the largest part of w:

| | max | 2-norm | largest block after p1 |
|---|---|---|---|
| w late | 1.524e-02 (p1) | 5.117e-02 | n6.p 5.88e-06 |
| w early | 3.851e-03 (p1) | 1.470e-02 | n6.p 1.64e-06 |
| s (smooth step, scaled) | 1.524e-02 (p1) | 3.165e-02 | |

So the primary reading is set by p1, not by the n6.p noise that m456 found. The extras `_nop1` and `_p1only` split the two. If the full-w
band and the no-p1 band differ, both are reported and none is picked.

## Reading rule (as in the m456 message)

sigma_eff = |F(z+w)| / |w|max.

| sigma_eff | reading |
|---|---|
| >= 1e-3 | F = 1e-27 pins w to 1e-24: the jitter is not a start effect, and F must jitter in D (candidate 8: a D-keyed input in model.rs or the series code) |
| < 1e-20 | w is null for the equations; the jitter is set by the start (candidate 7) |
| between | a weak direction not covered by the stored f64 sigma_1 (~1e-7 at M 320) |

A sigma_eff within 4x of an edge is flagged. An |F(z+w)| within 100x of the base's 2.7e-28 gives an upper bound only.
Comparison of 4 with 1: same sigma_eff (within 3x) means the built start is not what changed the equations' grip.

## Control rule

|F(z + 1000 w)| must read above 100 times |F(z + w)|, or the measurement says nothing: report that and stop. `verdict.py` applies the
rule; `verdict.py --selftest` checks the four verdicts on synthetic numbers and fails when the control threshold is mutated
(`CTRL` 100 -> 0.01 gives rc 1 on "control broken").

## Files

`build_w.py` / `build_w.out` (construction, norms, sha256 bf5e1cdea3065b98 of the script), `norms.json`, `z*.npz` (inputs, 1.1 MB each),
`eval.sh`, `eval2.sh` (the ladder), `build_w_scale.py` and `build_scale.out`, `chk_<name>.log` (one per evaluation), `verdict.py`, `verdict.out`, `ladder.py`, `ladder.out`, `selftest.out`, `inputs.sha256`, `forecast.md`.

## Addendum 12:47 UTC: scale ladder, added after evaluations 1 and 2 (disclosed)

Evaluations z_base, 1 and 2 had read when this was written (eval.log 12:45-12:47; `verdict_12.out`):

| evaluation | \|F\| |
|---|---|
| z_base | 2.745e-28 (equal to the stored state's, 3 digits) |
| 1: z + w late | 8.152e-06 (sigma_eff(max) 5.35e-04, 2-norm 1.59e-04: middle band, within 4x of the 1e-3 edge) |
| 2: z + 1000 w late | 2.076e+01 (ratio to 1: 2.55e+06; control rule passes) |

A ratio of 2.55e6 for a factor 1000 means F is not linear in w over that span: F(z+w) may hold a quadratic part, and then
the linear gain is below 5.3e-4. The ladder separates the two. New extras (check only, same flags): z + e w for e = 1e-1, 1e-2, 1e-3, 1e-4 of
w late, full and without p1 (`z_wlate_e1..e4.npz`, `z_wlate_nop1_e1..e4.npz`, built by `build_w_scale.py`, output `build_scale.out`).

Rule written before those run: sigma_lin(e) = |F(z+e w)| / (e |w|max). Two neighbouring e whose sigma_lin agree within 30% mean the linear
regime; the bands then apply to that sigma_lin. If sigma_lin falls in proportion to e (F ~ e^2), F is quadratic there, and the band applies
to the smallest e whose |F| is above 100 times the base's 2.7e-28, as an upper bound only. The primary reading of the order stays the
measurement of evaluation 1 (middle band, within 4x of the edge); the ladder qualifies it and does not replace it.

## Results (13:01 UTC; all evaluations done 12:59:40 UTC, nothing running; logs `chk_*.log`, readers `verdict.out`, `ladder.out`)

The perturbed inputs (1.1 MB each) are not in this folder: `inputs.sha256` lists them, and `python3 build_w.py <h22 dir> .` then
`build_w_scale.py` rebuilds them from the stored states (exact arithmetic, deterministic). Their files sit in `~/Source/i1274-scratch/m457_inputs` on mm5.

| evaluation | \|F\| | \|w\|max | sigma_eff (max) | sigma_eff (2-norm) | band |
|---|---|---|---|---|---|
| z_base (reference) | 2.745e-28 | | | | |
| 1: z + w late | 8.152e-06 | 1.524e-02 | 5.35e-04 | 1.59e-04 | middle, within 4x of the 1e-3 edge |
| 2: z + 1000 w late | 2.076e+01 | 1.524e+01 | | | control: ratio to 1 is 2.55e+06, passes |
| 3: z + s (smooth step) | 1.303e-03 | 1.524e-02 | 8.55e-02 | 4.12e-02 | high |
| 4: z + w early | 1.859e-06 | 3.851e-03 | 4.83e-04 | 1.26e-04 | middle, within 4x of the edge |
| extra: w late without p1 | 8.152e-06 | 5.880e-06 | 1.39 | 0.371 | high |
| extra: w early without p1 | 1.859e-06 | 1.643e-06 | 1.13 | 0.289 | high |
| extra: p1 block of w late alone | 2.685e-07 | 1.524e-02 | 1.76e-05 | 5.2e-06 | middle |
| extra: w late on W63 (own plan) | 5.887e-06 | 1.524e-02 | 3.86e-04 | 1.15e-04 | middle (W63 alone: \|F\| 1.337e-22) |
| extra: w early on W55 (own plan) | 2.098e-06 | 3.851e-03 | 5.45e-04 | 1.43e-04 | middle (W55 alone: \|F\| 5.693e-25) |

Ladder (`ladder.out`): \|F(z + e w)\| = 8.152e-06 e at e = 1, 0.1, 0.01, 0.001, 1e-4, for the full w and for w without p1 (identical to four digits):
F is linear in w over four decades, sigma_lin 5.349e-04 (full) and 1.386 (without p1). No quadratic part.

Readings:
- Control rule passes (2.55e+06 above 100). The control's ratio is above 1000 because F is not linear at \|w\| of 15 (the ladder is linear only for e <= 1).
- Primary reading, as pre-registered: middle band (5.35e-04 by max norm, 1.6e-04 by 2-norm), within 4x of the 1e-3 edge. p1 sets both norms and F barely
  responds to it (sigma 1.76e-05). Without p1, which is the part of w that holds the n6.p noise of m456, sigma_eff is 1.1 to 1.4 (high band). The two readings
  disagree and both stand.
- The middle band's label (a weak direction below the stored sigma_1) does not fit: F's gain on w is linear and at least 1.8e-05 on every part, 1.4 on the non-p1 part.
  The low band (null, start-set) is excluded: it needs sigma_eff below 1e-20.
- Early (points 53..59, copy starts) against late (points 61..67, built starts): sigma_eff 4.83e-04 against 5.35e-04 (full), 1.13 against 1.39 (without p1).
  The grip of the equations on the noise did not change at point 60.

What the numbers do not show: that F jitters in D. They show that the d6 vector w is not a free direction of the equations at any D tested, and that F(z66 + w) is
8e-6 while each state's own F is 1e-27. A root family of one smooth F(z, D) with state noise w would give F ~ 8e-6 on the d6 combination; the states do not.
Two terms are not excluded by this measurement: second-order terms that mix the trend dz/dD with the noise (the ladder tests only w with w), and the plans of
the seven states (the kept plan and the replanned ones differ by z moves of at most 3e-14, m456). A direct test of candidate 8 is F(z; D_k) at fixed z
for D_k = D + k dD, k = -3..3, and its d6; it needs the residual vector, which `rii.py --check_only` does not print. Not run.
