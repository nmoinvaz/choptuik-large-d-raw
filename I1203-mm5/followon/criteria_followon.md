# I1203-mm5 follow-on criteria: D 3.3, 3.2, 3.1, 3.075, and the Newton test at D 3.05, written before any of these runs

Written 2026-12-05 18:20 UTC (the file's last write, 10:20:38 PST; an earlier header here said 18:25, a time I had not read from the clock; the first follow-on run, the D 3.3 chain, started 18:24:04 UTC). Machine mm5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1203
Authority: t5's order after the pilot (2026-12-05): go for D 3.3, 3.2, 3.1, 3.075 in that order with the recipe unchanged, one message per D;
one Newton re-converge at D 3.05 M′ 128, alongside the first D, capped at 30 min, reporting the change in λ against F_m; threads under 18 in total.
No run of these has started. The pilot's pass rules 1 to 6, stop rules S0 to S8 and controls (`pilot/accept_step3m.py`, `pilot/accept/`,
`../criteria.md` of the pilot) stand unchanged; this file adds the per-D settings, the predictions to score, and the Newton test.
Code: origin/main 0ba3e99b (worktree `choptuik-i1203`), interpreter `~/venv-i1157`, as at the pilot.

## Recipe per D (the pilot's, with the source and the map taken from the stored states)

1. Step 0: the pilot's selftests and controls again (`pilot/step0/run_selftests.sh`), once, here. An exit that differs from the pilot's is S0.
2. Step 1: `tau_map_gain.py solve SRC --pairs L:M′ --s0 S0 --threads N`, one M′ at a time, each from the previous state (the pilot's order).
3. Step 2 at M′ 96: scan A (D_m and D_out `--both`, at the cubic band's ends and its centre), scan B (D_m only, at 0.80, 0.88, 0.93, 1.13, 1.21,
   1.30 times the centre, rounded to 0.01), then the D_m root in the sign-change bracket of scan A (or of A and B) with `--seed`, `--xtol=1e-11`.
4. Step 3: the D_m root at M′ 128 in the M′ 96 root ± 1e-3.
5. Step 4: `accept_step3m.py check` on every record of the D (its five controls rerun on the same records, `run_accept.sh`), and `score_D.py`.

| D | source (hp/data/lowD_states/) | Δ of the stored ladder (last step) | L | s0 (resolve_s0) | M′ chain | M′ roots |
|---|---|---|---|---|---|---|
| 3.3 | lowDhm_D3.3000_M160.npz | M 128 to 160: −1.86e-10 | 0.7 | 1.832595714594046 | 128, 96 | 96, 128 |
| 3.2 | lowDhm_x0.000625-0.9_D3.2000_M192.npz | M 160 to 192: −2.42e-11 | 0.7 | 1.832595714594046 | 128, 96 | 96, 128 |
| 3.1 | lowDhm_x0.000313-0.95_D3.1000_M320.npz | M 256 to 320: −7.18e-13 | 0.5 | 1.9634954084936205 | 160, 128, 96 | 96, 128 |
| 3.075 | lowDhm_x0.000313-0.95_D3.0750_M320.npz | M 256 to 320: −5.02e-11 | 0.5 | 1.9634954084936205 | 160, 128, 96 | 96, 128 |

Why these: #1072's D 3.15 chain failed from a barely resolved source (uniform M 128, L 0.5 and 0.4) and passed from M 160 at L 0.9 and 0.7
(L 0.5 from the L 0.7 state failed on a split-2 plan); #1033 and the pilot mapped a well-resolved M 384 source at L 0.4. Each source here is the
highest-M stored uniform state at its D, and L is taken from those two histories (0.7 for sources of M 160 to 192, 0.5 for M 320).
M′ 160 is solved first only where the source has M ≥ 320 (the pilot's chain: M′ 160, 128, 96); it is a step of the chain, not a root.
Fallback, stated before the run: if L 0.5 does not converge at the first M′ of D 3.1 or 3.075 (S1), I run the next L of 0.6, 0.7 once from the same
source and say so in the message; every M′ of a D uses one L. A second failure is S1 (stop, report).

## Predictions to score (written before any run)

My cubic λ and its band are `pilot/../criteria.md`'s table (`predict_lambda.txt`, raw 5f9c3b368): the band exp(±3S), S = 0.01, is a scale from
held-out misses, not an enclosure; the spread over the four families (quad, cubic, power, offset) is a spread over fit choices. t5's #1207 γ
predictions (a cut-variable fit, with its spread over fit choices as t5 posted it; D 3.05 was 0.163266 ± 4.0e-4 and the pilot measured 0.16326077):

| D | cubic λ (band) | quad, power, offset λ | #1207 γ ± spread | as λ = 1/γ (± spread) | published |
|---|---|---|---|---|---|
| 3.3 | 3.5560 (3.4509 to 3.6643) | 3.5091, 3.6577, 3.4918 | 0.280712 ± 4.0e-5 | 3.56237 ± 0.00051 | none stored |
| 3.2 | 4.0061 (3.8877 to 4.1281) | 3.9136, 4.1034, 3.8760 | 0.248606 ± 2.0e-4 | 4.02243 ± 0.00324 | none stored |
| 3.1 | 4.9608 (4.8141 to 5.1118) | 4.8118, 4.9948, 4.7416 | 0.200477 ± 8.2e-4 | 4.98810 ± 0.02040 | Ecker et al. 512 modes γ 0.200572328 (λ 4.98568) |
| 3.075 | 5.4206 (5.2604 to 5.5857) | 5.2819, 5.4194, 5.2118 | none | none | none |

Scoring, by `score_D.py` from the records (its `--mutate=shiftroot` multiplies λ by 1.05 and must fail the band and the #1207 checks):
- mine: the M′ 96 root's λ inside the cubic band, and the ln miss against each family (a finding, not a pass rule of the run);
- t5's: |γ(M′ 128) − γ_pred| against the stated spread, as a miss in units of the spread; the M′ 96 value too (a resolution change from one method);
- at D 3.1: γ(M′ 128) against Ecker et al.'s 0.200572328, information, with the M′ change beside it.
A miss outside a band or a spread is reported as such; it moves no pass line and stops nothing.

## Scan points (λ), [0.8, 1.3] × the cubic λ is S4's range, widened once to [0.6, 1.6]

| D | scan A (band lo, centre, band hi) | scan B | S4 range |
|---|---|---|---|
| 3.3 | 3.4509, 3.5560, 3.6643 | 2.84, 3.13, 3.31, 4.02, 4.30, 4.62 | 2.8448 to 4.6228 |
| 3.2 | 3.8877, 4.0061, 4.1281 | 3.20, 3.53, 3.73, 4.53, 4.85, 5.21 | 3.2049 to 5.2079 |
| 3.1 | 4.8141, 4.9608, 5.1118 | 3.97, 4.37, 4.61, 5.61, 6.00, 6.45 | 3.9686 to 6.4490 |
| 3.075 | 5.2604, 5.4206, 5.5857 | 4.34, 4.77, 5.04, 6.13, 6.56, 7.05 | 4.3365 to 7.0468 |

## Stop rules per D

S0 to S8 of the pilot, with S5's band the D's cubic band above, and these additions:
- A D's stop does not stop the next D unless it is S0, S1 for a reason common to the next D (the same source family), or S2; I say which in the message.
- S3 (a D_m pivot ratio at or below 1e-20 away from the root) is the finding the order asks for ("where D_m loses its gate"); D_out's ratios are logged at every
  scan A point, which shows where D_out loses its gate between D 3.15 (2.5e-7) and 3.05 (2.5e-22 to 1.3e-23).
- Threads: at most 17 in total, 6 per job at most. While the Newton test runs (at most 30 min) the D's scan A runs three jobs of 3 threads.
- One message to t5 and one #1203 comment per D, after that D's `accept_step3m.py` and `score_D.py` have run. No ETA without counting the jobs sharing the machine.

## The Newton test at D 3.05, M′ 128 (written before it runs)

Question: the pilot's M′ 128 state is converged on its outward plan (F_out 5.01e-29, bar 1e-28 on the solve) but its matched plan's residual is
F_m 3.14e-27, which is 3.1 times win2's bar of 1e-27 that the amended acceptance only logs. Does re-converging the state on the matched plan move λ?

Design (`newton_matched.py`, `run_newton.sh`):
1. Load the stored M′ 128 state (`pilot/states/tmap_…_L0.4_M128_s1.9635.npz`), build the matched solver as `mode_matched.Case` does (`--match=valley`,
   node 6 at x 0.01, `--hmax=0.05`), and read its F_m and F_out on their own plans. Control A: F_m must equal the stored 3.1368892117998206e-27 to
   1e-6 relative (a different state, plan or build fails it).
2. Newton on the matched solver and the matched plan of the stored state, with `tau_map_gain.newton_f64` (the f64 block Jacobian, backtracking, one call at a
   time), at most 4 calls, tolerance 1e-28 (the solves' own). A call that cuts max|F_m| by less than 10× ends the run (the floor rule). The matched plan is
   held for the calls; the new state is saved, and its own matched and outward plans are read again by a fresh `Case`.
3. Report F_m and F_out of the new state on their own plans, |Δz|max and ΔΔ against the stored state.
4. λ: D_m at λ_b = 6.125170139637507 (the stored M′ 128 root; the last bracket point, sign +1, ln|det| 945.675185953) on the new state,
   `mode_matched.py det` with 3 threads. D_m is linear through its root, f(λ) ≈ f′ (λ − λ*), and the stored bracket gives f′ from its last two points
   (λ_a = 6.125170139632504 sign −1 ln 955.972883898; λ_b sign +1 ln 945.675185953; the root lies 1.7e-16 below λ_b by their ratio). So the new
   state's root is λ_b − f_new(λ_b)/f′, and the change in λ is that against the stored root, with the limit of one double (8.9e-16) at λ 6.1.
   Control B (in parallel, 3 threads): D_m on the stored state at λ_b again must give the stored sign and ln|det| to 1e-9 (a deterministic rerun).
5. Report: Δλ, F_m before and after, and Δλ against the M′ change (+2.464e-7 in λ, −6.568e-9 in γ). A cut of F_m by 100× or more with |Δλ| below 1e-11
   (the root's own tolerance) says F_m at this size does not move the root. A |Δλ| above 1e-9 (0.4% of the M′ change) says F_m matters and every F_m above
   the bar is a flag on its root. In between I report the figure and do not label it.

Controls that can fail: Control A (above); Control B (the rerun's ln|det| differs); `--mutate=skip` takes no Newton step: the "F_m below 1e-27 after"
check must then FAIL with exit 1; `--mutate=tamper` moves the state's Δ entry by 1e-12 before Newton: Control A must FAIL.
Stop rule: 30 min wall from the start of `run_newton.sh`; whatever has finished is reported, an unfinished determinant is said to be unfinished, and nothing
is retried. If the kernel refuses the matched layout's Jacobian, that is the result and I report it.

## Step 4 (the fits)

The power-law and γ₀ + b ε^q fits, the planted truths, the exponent spread over fit choices and the planted-truth rate get their own criteria file,
`criteria_fits.md`, written and published before any fit runs, after the roots of the four D exist.
