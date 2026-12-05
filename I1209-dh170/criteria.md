# I1209-dh170 criteria (#1209): pass rules, written before any real read

Written 16:39 UTC 5 Dec 2026 (clock reading, `date -u`). Changes go under Amendments with a clock reading, before the run they affect.

## Step 1: the c0 factor of the regular-centre series (`scripts/step1_series.py`)

Pass rules as written in the script before its first run: (a) sympy identities; (b) hp's recursion, transcribed, equals `solver/dss.py` `centre_series` to a relative
1e-12 at every order <= 12 for D 3.045, 3.030 and 4.0, and a transcription with a wrong delta (k for k - 1) must differ by more than 1e-3; (c) at fixed p1 the exponent of c0 in sup |p_k|
is -(k - 1) within 0.01 k (c0 scaled by 1e-3 and 1e-4).

Run 1 (`scripts/step1_series_run1.out`, exit 1): (a) and (c) hold and the controls fire, **(b) fails**: the difference is 2.8e-16 at order 2 and grows about 3 times per
order to 2.0e-10 at order 12 for p and m (a and c: 5.4e-11 and 5.7e-11 at order 12); the worst difference is 2.0e-10 to 2.5e-10 at the three D. The wrong-delta control gives
1.0, so a wrong term is not at this size. I read the growth as the recursion's own amplification of rounding noise (each order differentiates the previous one in tau and divides
by c0 delta); the 1e-12 was my guess, written without that. (b2) below tests the reading: it fails if the difference exceeds dss's own response to a rounding-size input change.

### Amendment 1 (step 1, rule (b), 16:39 UTC 5 Dec 2026, before the rerun)

(b) is replaced by two rules; neither is a looser version of the same number:
- (b1) at omega = 0 (no tau derivative: the recursion is pointwise in tau) the transcription equals dss to a relative 1e-12 at every order <= 12 and D in {3.045, 3.030, 4.0}.
  The wrong-delta control must differ by more than 1e-3.
- (b2) at omega = 1.3: per field and order k <= 12, sup |dss - hp| <= max(10 e_fk, 1e-15 sup |dss_fk|), where e_fk = sup |dss(p1, c0) - dss(p1 (1 + eps u), c0 (1 + eps v))|
  with eps = 2.22e-16 and u, v independent uniform [-1, 1] draws (seed 1209) per point: the response of dss itself to a rounding-size change of its inputs.
  The wrong-delta control must exceed 10 e_fk at some order k >= 2 for every D.
Nothing else in the script changes.

## Main read: pass rules and plants (16:46 UTC 5 Dec 2026, written before any c0 of a stored state is read)

No c0 array of a stored state has been read before this section. What I have read of the stored states: file names, the meta (D, M, nodes, Delta, kappa, A), and dh610's README. dh610's singular values exist only at the D 3.0300 fail state (non-converged; `I1153-dh610/pilot/README.md` and `i1153diag030.out`: 8 smallest 1.39e-9 to 2.74e-8, all mass in p1 and c0). The 3.031 record (`diag031c_*`, named in that README) is not in the raw repository, so no singular value is available at any converged state.

### Quantities, for one state (D, M, Delta, omega = 2 pi / Delta)

- `c0`: the stored centre unknown, M values on the half grid theta_j = pi j / M, periodic over pi. Time on the grid: tau = theta / omega (the equations carry omega d/dtheta for d/dtau), so tau_min is in [0, Delta/2).
- `m` = min over theta of c0: trigonometric interpolation of the M samples (harmonics cos 2k theta, sin 2k theta), evaluated on 16 M points, then a bounded polish inside one fine-grid cell. `m_grid` = min_j c0_j is reported next to it. The argmin is `theta_min` and `tau_min = theta_min / omega`.
- Layout check (a control that can fail): the stored first node's c (x = nodes[0], x0 here 1.6e-4 to 6.3e-4) must equal c0 to |c_node0 - c0| <= 10 x0^2 max|c0| + 1e-12, since c = c0 + O(x^2). Reading c0 from the p1 slice must fail it.
- Centre series radius `R`: `DSS(n = D - 2, N = 2M, Kc = 16).centre_series(odd(p1), even(c0), omega)` of solver/dss.py (step 1 showed hp's recursion is the same up to rounding), n_k = max(sup|p_k|, sup|m_k|), two-step ratios R_k = (n_k / n_(k+2))^(1/2) for k = 8 to 14, R = the median of those seven, and the `window range` = max - min of them. The window range is a spread over the choice of k, not an error bar. Prediction (step 1): R is proportional to c0 as c0 -> 0, so R / m should be roughly constant; reported, not a pass rule.
- `dh610 sigma_min`: reported where it exists (above), not used in any rule.

### States (fixed before the read)

`scripts/list1209.py` writes `states.txt` (D, M, path, source folder, converged yes/no) from file names and meta only, before any c0 is read, and `states.txt` is not edited afterwards. Converged = a stored final state of a solve that finished (files3.py's PLAN_PAIRS, HX_ADDED, LX_ADDED, XCHART, SAME_D, T82's D 3.0475, and the I1153 states named `p5x_*`, `q384_*`, `replan_*` that dh610's README lists as converged); not converged = a name with fail, ckpt, stalled or astray. Non-converged states (D 3.0300) are read into a separate table, are not used by any fit and are not used by the verdict. The primary series has one state per D, the highest M; the secondary series has the other M at each D that has two.

### Fit and spread

Points (D_i, m_i) of the primary series, ascending in D. Windows: the lowest 4, 5, 6 and 8 points. Families, each fitted by least squares on the window:
- lin: m = a (D - D0);
- sqrt: m^2 = a (D - D0);
- quad: m = alpha + beta u + gamma u^2, u = D - D_lowest; its zero is the largest real root below D_lowest, if any.
That is 12 variants. For each: D0 (the zero of the extrapolant below D_lowest, or "none") and m30 (the extrapolant at D = 3.030). The reported spread is [min, max] of D0 and of m30 over the 12 variants, called the `fit-choice spread` (not an error bar of a model: all three families can be wrong together). The same 12 variants are run on the secondary series.

### Verdict rule (applied to the primary series, after the plants pass)

- **PHYSICAL** ("min c0 heads to 0 near D = D0, the wall is physical") iff (i) m rises with D over the lowest 6 points (each step larger than the M-pair difference where there is one), (ii) all 12 variants have a zero D0 and every D0 is in [3.020, 3.031), and (iii) the secondary series, if it has at least 5 points, does not contradict (its 12 variants satisfy the same).
- **CHART'S** ("min c0 stays at or above F down to 3.030, the wall is the chart's", F = the smaller of the lowest m_i and the smallest m30 over the 12 variants) iff no variant has a zero in [3.020, 3.031) and every variant has m30 >= 0.5 m_lowest.
- **UNDECIDED** otherwise, with the spreads written out.
- The window [3.020, 3.031) is "near D 3.030" as I define it: from 0.011 below the lowest converged D up to it; dh610's two-point line gives 3.02995.
- Resolution: if the M-pair difference |m(M1) - m(M2)| / m exceeds 1e-3 at any of the lowest 3 D, the verdict is capped at UNDECIDED unless the primary and the secondary series agree on the class.
- A control that fires on real data (layout check, a non-finite series, a plant failing) stops the work until the cause is known; no threshold is changed to make it pass.

### Plants (`scripts/plant1209.py`, exit 0 iff every item below holds; run before the real read)

State files are copies of a real state's meta with c0 and p1 replaced and written through the same loader, in a scratch directory (not in raw; the generator and its seed 1209 are). Plant c0(theta; D) = m(D) + 0.3 (1 - exp(kappa (cos 2 (theta - theta0) - 1))), kappa 5.5 (smooth) or 200 (sharp), theta0 = 0.3711 pi (between grid nodes); p1(theta) = 0.2 cos(theta - 0.3) + 0.05 sin 3 theta; Delta = 2.33. M = 320 and 384 at the D of the real primary series. Noise: m_i (1 + nu r_i), r_i standard normal, nu in {0, 1e-6, 1e-4, 1e-3}.

| plant | m(D) | truth |
|---|---|---|
| P1 | 10 (D - 3.0295) | zero at 3.0295 |
| P2 | 1.2 sqrt(D - 3.0295) | zero at 3.0295 |
| P1b | 10 (D - 3.0150) | zero at 3.015 (outside the window) |
| P3 | 0.06 + 2 (D - 3.031) | positive; lin zero at 3.001 |
| P4 | 0.08 + 100 (D - 3.031)^2 | positive, flat at 3.031 |

Acceptance (every item must hold; the controls show what a failure looks like):
1. Reader precision at nu = 0: |m - m_true| <= 1e-10 for kappa 5.5 and 200 at both M (every D of P1); the argmin theta_min within 1e-6 rad of theta0. Control `--mutate=gridmin` (grid minimum) must fail it on kappa 200, `--mutate=swapmax` (maximum) must fail it everywhere.
2. Recovery: for P1 and P2 at nu <= 1e-4, the true zero lies inside the fit-choice spread [min D0, max D0] of the 12 variants, and the variant of the plant's own family (lin for P1, sqrt for P2, window 4) is within 2e-4 of it at nu <= 1e-6. Control `--mutate=shiftD` (D labels shifted by +0.002) must fail the 2e-4 check.
3. Not flagged: P3 and P4 never give PHYSICAL at any nu; P1b never gives PHYSICAL. P1 and P2 never give CHART'S. The class each plant does give is printed for every nu, so the rule's power is visible (a P1 that gives only UNDECIDED means a real UNDECIDED carries little).
4. Layout control: the check on the first node passes on a plant and fails when c0 is read from the p1 slice (`--mutate=wrongslice`).
5. Radius estimator: (a) on a synthetic n_k = rho^(-k) (1 + 0.3 (-1)^k) with rho = 0.07, R is within 1e-3 of rho; control `--mutate=radone` (one-step ratio without the square root) must fail it. (b) On the series of P1 at D 3.031 with c0 scaled by lambda = 1e-3 and 1e-4 (p1 and omega fixed), R(1e-3) / R(1e-4) = 10 within 1%. (c) The series' response: c0 changed by random relative 2.2e-16 moves R by at most 1e-6 relative.
The plants' results are written to `plant1209.out` and `plant1209.json`. After they pass, `scripts/real1209.py` reads the real states.

### Predictions (written now)
- The layout check passes on every state.
- m falls as D falls over the lowest 6 primary points, and R / m stays within a factor 3 over the series. I have no prediction of the verdict (reworded 16:47 UTC, before any run; the first wording said nothing testable).

### Main read, Amendment 1 (16:47 UTC 5 Dec 2026; written after the state list (`states.txt`, 49 states) and before any c0 was read)

Two things in the section above did not fit the states that exist; neither depends on a c0 value.
1. **Series.** "One state per D, the highest M" mixes M 320 and M 384 along D, which puts a resolution jump into the series. Replaced by constant-M series, the #1204 chains. The **primary series** is the M 320 chain states at D from 3.031 up to 3.05 (3.031, 3.0325, 3.035, 3.03875, 3.040, 3.0425, 3.045, 3.05: eight points, so all four windows exist). The **secondary series** is the M 384 chain states at D from 3.033 up to 3.05 (3.033, 3.036, 3.038, 3.0425, 3.045, 3.05: six points, windows 4, 5 and 6 only, so 9 variants). The `pair` states (D 3.043, 3.04315) and the M pairs of the chains at 3.0425, 3.045 and 3.05 give the resolution difference `dM(D) = |m(M 320) - m(M 384)| / m`. `variant` states (replanned copies) give a plan difference, reported only. The M 256, 192 and 160 states and D above 3.05 are read and tabulated, not fitted.
2. **Rule (iii) and the resolution rule.** (iii) now reads: the secondary series' 9 variants do not give CHART'S (their lowest D is 3.033 and they extrapolate farther, so I do not ask them to give PHYSICAL). The resolution cap applies to dM at D 3.0425, 3.043, 3.04315, 3.045 and 3.05, the only D with two M: if any exceeds 1e-3, the verdict is capped at UNDECIDED unless the primary and secondary agree on the class. No pair exists below D 3.0425, so the resolution at D 3.031 to 3.040 is untested; the verdict sentence says so.
The plants use the primary's D at M 320 and the secondary's D at M 384. Everything else stands.

### Plant result (16:50 UTC 5 Dec 2026; written after the plants ran, before any c0 of a stored state was read)

`scripts/plant1209.py` exits 0 (`plant1209.out`, `plant1209.json`; first run, `scripts/plant1209_run1.out` is the same file): items 1 to 5 hold. Reader precision: worst |m - m_true| 2.8e-15 (kappa 200, M 320), worst |theta_min - theta0| 2.4e-10 rad. R(1e-3) / R(1e-4) = 10.000000; a 2.2e-16 input change moves R by 1.8e-11 relative.
Each control exits 1 on the item it targets (`plant1209_mut_<name>.out`): `gridmin` item 1 (and 2), `swapmax` items 1, 2, 3, `shiftD` item 2, `wrongslice` items 4 and 1, `radone` item 5a.

What the classes say about the rule's power (item 3 asked for it to be visible), at nu = 0 to 1e-4:

| plant | class | variants without a zero below the data |
|---|---|---|
| P1 (linear zero 3.0295) | UNDECIDED | the four sqrt variants: on a linear m the fit of m^2 crosses zero above the lowest D |
| P2 (sqrt zero 3.0295) | PHYSICAL | none; D0 spread [3.0221, 3.0295] |
| P1b (zero 3.015) | UNDECIDED | none; the sqrt variants put D0 at 3.0248 to 3.0268, inside the window |
| P3 (positive, 0.06 at 3.031) | UNDECIDED | none |
| P4 (flat, 0.08 at 3.031) | CHARTS | the four quad variants |

So the rule calls a sqrt-type zero PHYSICAL and a flat curve CHART'S. A linear zero inside the window gives UNDECIDED, because PHYSICAL needs all 12 variants to have a zero in the window and the sqrt family does not find one on linear data. A real UNDECIDED therefore means: no flat curve, and no sqrt-type zero in the window. It does not exclude a linear one. At nu = 1e-3 P2 drops to UNDECIDED through the resolution cap: the plant's noise is drawn independently at M 320 and M 384, which gives dM above 1e-3 at 3.0425 to 3.05.
Reading of the cap implemented in `lib1209.classify` (Amendment 1 says "unless the primary and the secondary agree on the class"): the secondary's class is PHYSICAL if all its 9 variants have a zero in [3.020, 3.031), CHART'S if none has one and every m30 >= 0.5 m_lowest of the secondary, else "mixed"; the cap releases only when it equals the primary's class. This was fixed in the code before the plants ran and is not changed after them.
The predictions above stand. `scripts/real1209.py` is written next, from the same `lib1209`.

### Main read, Amendment 2 (layout check and radius cross-check, 16:53 UTC 5 Dec 2026; written after the first real run stopped, before the second)

**What happened.** `scripts/real1209.py` run 1 (`scripts/real1209_run1.out`, kept) printed m, theta_min, R and the layout check for all 49 states and then stopped: the layout check failed on every state, converged or not (|c_node0 - c0| 1.4e-5 to 9.1e-5 against a bound of 1.7e-8 to 5.1e-7). So I have seen the m column of every state, the R column, and that m at the lowest primary point (D 3.031, M 320) is 9.93e-3 and at D 3.05 is 1.235e-2. The verdict rules above were written before and are not touched by this amendment.
**Cause** (`scripts/layout_cause1209.py`, `layout_cause1209b.py`, with `.out`): my bound assumed c = c0 + O(x^2) with an x^2 coefficient of the order of max|c0|. The series' own coefficient is sup|C_2| = 735 at D 3.031 (6.7e-2 max|c0|, a factor 1e4), 618 at D 3.0425, 340 at D 3.1. With it c(x0) = c0 + C_2 x0^2 + ... reproduces the stored node-0 c: the residual after the series to x^2k equals the next omitted term (1.99e-7, 6.97e-9, 2.47e-10, 8.47e-12 at D 3.031 for k = 1 to 4) and at x^16 is 2.3e-14 (D 3.031), 2.8e-17 (D 3.0425 and D 3.1) and 5.6e-17 (D 3.2). The layout (c0 = zz[M:2M], node 0's c at offset 5M) is right; the data are not at fault, my constant was.
**Replacement** (stricter, not looser): `layout_check` compares the stored node-0 c with Sum_{k <= 16} C_k x0^k, the series of `DSS.centre_series` evaluated on the stored p1 and c0, and passes iff max over theta_j of |difference| <= 1e-12 (absolute; NaN fails). The tolerance was set after seeing the residuals above (at most 2.3e-14 at four states, so a margin of 40) and before it was applied to the other 45 states. It can fail: a relative change of c0 by 1e-9 moves c(x0) by about 6e-11, and c0 read from the p1 slice moves it by order 1.
**Plants for it** (item 4 of the plant list, replaced): the plant writes node 0's c as the series sum of its own p1 and c0 (so the check is an identity there and passes); (4a) it passes on P1 at kappa 5.5 and 200, M 320 and 384; (4b) with c0 changed by a relative 1e-9 in the stored array only, it fails, and the printed table gives the smallest relative change among 1e-12, 1e-11, 1e-10, 1e-9 that fails; (4c) with c0 read from the p1 slice (`--mutate=wrongslice`) it fails. The plants of items 1 to 3 and 5 are unchanged (their m and classes do not depend on node 0).
**Radius cross-check.** In run 1 the window range of R (p, m) was large (up to 2.1 R at D 3.0425, M 320) and R at D 3.0425 differs between M 320 (4.84e-4) and M 384 (9.11e-4). I add R_C, the same estimator on n_k = sup|C_k| (C_k is nonzero for even k only: k = 8, 10, 12, 14, four ratios, median and range). The series of C at D 3.031 falls by a factor 28 to 35 per two orders, so its radius there is about 5.5 x0 = 8.6e-4, five times the R of p, m (1.6e-4); the two estimates disagree and I do not know which tracks the nearest singularity. Both are reported with their window ranges and with R(M 320) / R(M 384) at D 3.0425, 3.045 and 3.05.
**Rule for the radius-trend sentence** (new, before the rerun): it says "R falls toward the wall" iff both estimators (p, m and C) give R(D lowest of the series) / R(D 3.0425) < 1/1.5 on the primary and on the secondary series; "R rises toward the wall" iff both give the ratio > 1.5; otherwise "the trend is not determined by this estimator", with the numbers. Plants for R_C: the synthetic of item 5a on even k only, within 1e-3 (control `--mutate=radone` must fail it), and the perturbation response of item 5c, <= 1e-6 relative.
The prediction "R / m stays within a factor 3 over the series" is judged on R (p, m) as defined above, and the result is quoted as it comes.
