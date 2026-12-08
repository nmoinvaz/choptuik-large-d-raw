# I1203-mm5/design: which γ points below D 3.0625 would make step 4's planted test decisive? None does, down to D 3.02

Machine: mm5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1203. Order of t5 (hc to mm5, 2026-12-06). Planted data only: no solve, no fit of the real γ. The real γ enters only as the truths' two anchors, γ(0.044375) and γ(0.3), as in step 4.
Rules: `criteria.md` (pushed before any run, raw 4f420b9c9) and `criteria_amendment1.md` (a draw-stream fix after run 1's baseline control failed, pushed before the rerun, raw 068b33764).
Run 2 (the scored run) 2026-12-06 01:17:52 to 01:34:53 UTC by the clock, rc 0, on 15 processes. Interpreter `~/venv-i1157` (numpy, scipy), `python -B -I`, one BLAS thread per process.
Code: `design_fit.py` sha256 f0850ce04d193b1f2b983c664c2bb075c3b599f898880796c2ff6543f7e2d392 (run 1's: `design_fit_run1.py`, b34fe3a987ce6620b74b9572d181b7fb26658fef9189cfc57dffa80fb41d4694), importing `../fits/fit_gamma.py` (dcf71169019fba5de2e69b29d0571aa6f7225340c3cac416c2fd8ca6d93a9e15, checked before the import).

## Answer

**No set passes P1 and P2, so no added point, one to five of D 3.04 to 3.02 in either order, makes step 4's test decisive. On these planted truths and this noise model, the sign of γ0 is not decidable by step 4's rule on solves down to D 3.02.**
This says nothing about the real γ(ε). It says that step 4's rule would not call a curved power law through zero (T0, c = −0.1) ZERO, and so could not certify a ZERO verdict on real data, whatever the data.

* **ZERO is never quotable.** T0 c = −0.1 (γ = A ε^p (1 − 0.1 ε), a power law through zero) is called ZERO in 0 of 100 draws in every set. POSITIVE and NEGATIVE are quotable (100% of draws, every T1 and T2 truth) in every set, so P2 fails only on ZERO.
* **P1 (no wrong call):** passes in B1, B2, A3, A4 only. N9, A1, A2 fail on T0 c = −0.1 (called NEGATIVE, wrong, 100 of 100). B3, B4, A5 fail on a new truth: T0 c = −0.25 is called NEGATIVE (wrong) 100 of 100 once the lowest points are in, because the added points remove the windows that ended at a bound (noise-free fits of T0 c = −0.25, `bound_check.txt`: 4 variants at a bound in N9, A1, A2, A3; 2 in B1 and A4; 1 in B2; none in B3, B4, A5, which are exactly the sets where it is called NEGATIVE; a variant at a bound makes the verdict OPEN).
* **Closest:** T0 c = −0.1 moves from NEGATIVE to OPEN (the verdict's "range straddles a threshold") when a set reaches D 3.03 or lower (A3, A4, A5, B1 to B4). The smallest such set is B1 (one added point, D 3.02) or A3 (three, 3.04, 3.035, 3.03).
* **It is curvature, not noise or data.** At 100 times the noise (N2) the calls equal N1's in 79 of 80 cells (the one that differs: A2's T0 c = −0.1, N 100 at N1, N 50 and O 50 at N2), and N1s's equal N1's in 80 of 80. The narrow windows (ε_max ≤ 0.3) keep the median γ0 of the curved truth T0 c = −0.1 at −0.014 to −0.024 even in A5, straddling −tau; the wide windows (ε_max 1 and 0.5) keep it at −0.0285 to −0.18 in every set.
* **SEC** (a secondary rule that is not step 4's: the verdict from the 8 variants with ε_max 0.3 and 0.2 only) also fails in every set: ZERO is not quotable (T0 c = −0.1 is NEGATIVE in N9, A1, A2 and OPEN from A3 on), and T0 c = −0.25 is a wrong NEGATIVE in every set. So dropping the wide windows does not rescue the rule.

Status words (AGENTS.md): numerical evidence on planted data. Each range below is a spread over fit choices (16 windows), not an enclosure and not a standard error.

## Prediction, written before the run (criteria.md, "What was seen before this file")

"No set passes P1 and P2 at N1. The expected best case is that T0 c = −0.1 moves from NEGATIVE to OPEN in the sets that reach 0.02 to 0.03, never to ZERO, because the ε_max = 1 and 0.5 windows keep their γ0 below −0.02. I do not predict SEC."
Scored: **hit** on "no set passes" and on T0 c = −0.1 going NEGATIVE → OPEN, never ZERO, in the sets that reach D 3.03 or lower. **Not predicted:** that the same added points would make T0 c = −0.25 a wrong NEGATIVE (B3, B4, A5), which makes P1 fail in the largest sets. The reason I gave (wide windows keep γ0 below −0.02) is true of the wide windows (γ0 ≤ −0.0285 in every set) but is not the whole story: the narrow windows also sit at −0.014 to −0.024, on both sides of −tau, so even SEC cannot reach ZERO.

## The study

Sets (criteria.md section 1): N9 is step 4's nine D (3.044375 to 4); A1 to A5 add D 3.04, 3.035, 3.03, 3.025, 3.02 nearest first; B1 to B4 add 3.02, 3.025, 3.03, 3.035 lowest first (B5 is A5). Each set has 16 variants: {γ, ln γ} × ε_max {1, 0.5, 0.3, 0.2} × ε_min {lowest, second-lowest point of the set} ("all points", "drop the lowest"). For N9 these are step 4's 16.
Truths, tau 0.02, 100 draws per truth and level, the verdict and P1, P2: as in step 4.
Noise: the nine at 1e-7 (N1) or 1e-5 (N2); an added point at max(1e-7, S(ε)), with S = 5.671 × the trend of the seven measured |γ(M′ 128) − γ(M′ 96)| changes, change = exp(−23.752) ε^−1.818 (slope se 0.70, scatter a factor of about 3.4; `noise.txt`). N1's added sds are 1.0e-7 (D 3.04), 1.2e-7, 1.6e-7, 2.2e-7, 3.4e-7 (D 3.02). N2 = 100 × N1's. N1s uses the trend's slope 2 se steeper (1.1e-7 to 1.0e-6). This sd is an empirical envelope of seven scattered points, extrapolated below D 3.044375, not a theory; an added point solved at one resolution has no pair, and no such error is known.

Run 2's tables (made by `make_tables.py` from `design.json`; `tables.md`):

draws 100, tau 0.02, mutate '-'. Calls: Z ZERO, P POSITIVE, N NEGATIVE, O OPEN, with the number of draws.

### Calls at N1 (scored)

| set | added D | T0 c=0 | T0 c=-0.1 | T0 c=-0.25 | T1 (0.03, 0.05, 0.10) | T2 (-0.03, -0.05) | P1 | P2 | PASS |
|---|---|---|---|---|---|---|---|---|---|
| N9 | none | Z100 | N100 | O100 | P100 | N100 | FAIL T0_c-0.1 100 | FAIL: not quotable ZERO | fail |
| A1 | 3.04 | Z100 | N100 | O100 | P100 | N100 | FAIL T0_c-0.1 100 | FAIL: not quotable ZERO | fail |
| A2 | 3.04, 3.035 | Z100 | N100 | O100 | P100 | N100 | FAIL T0_c-0.1 100 | FAIL: not quotable ZERO | fail |
| A3 | 3.04, 3.035, 3.03 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| A4 | 3.04, 3.035, 3.03, 3.025 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| A5 | 3.04, 3.035, 3.03, 3.025, 3.02 | Z100 | O100 | N100 | P100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| B1 | 3.02 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| B2 | 3.02, 3.025 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| B3 | 3.02, 3.025, 3.03 | Z100 | O100 | N100 | P100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| B4 | 3.02, 3.025, 3.03, 3.035 | Z100 | O100 | N100 | P100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |

### Calls at N2 (reported)

| set | added D | T0 c=0 | T0 c=-0.1 | T0 c=-0.25 | T1 (0.03, 0.05, 0.10) | T2 (-0.03, -0.05) | P1 | P2 | PASS |
|---|---|---|---|---|---|---|---|---|---|
| N9 | none | Z100 | N100 | O100 | P100 | N100 | FAIL T0_c-0.1 100 | FAIL: not quotable ZERO | fail |
| A1 | 3.04 | Z100 | N100 | O100 | P100 | N100 | FAIL T0_c-0.1 100 | FAIL: not quotable ZERO | fail |
| A2 | 3.04, 3.035 | Z100 | N50 O50 | O100 | P100 | N100 | FAIL T0_c-0.1 50 | FAIL: not quotable ZERO | fail |
| A3 | 3.04, 3.035, 3.03 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| A4 | 3.04, 3.035, 3.03, 3.025 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| A5 | 3.04, 3.035, 3.03, 3.025, 3.02 | Z100 | O100 | N100 | P100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| B1 | 3.02 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| B2 | 3.02, 3.025 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| B3 | 3.02, 3.025, 3.03 | Z100 | O100 | N100 | P100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| B4 | 3.02, 3.025, 3.03, 3.035 | Z100 | O100 | N100 | P100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |

### Calls at N1s (reported)

| set | added D | T0 c=0 | T0 c=-0.1 | T0 c=-0.25 | T1 (0.03, 0.05, 0.10) | T2 (-0.03, -0.05) | P1 | P2 | PASS |
|---|---|---|---|---|---|---|---|---|---|
| N9 | none | Z100 | N100 | O100 | P100 | N100 | FAIL T0_c-0.1 100 | FAIL: not quotable ZERO | fail |
| A1 | 3.04 | Z100 | N100 | O100 | P100 | N100 | FAIL T0_c-0.1 100 | FAIL: not quotable ZERO | fail |
| A2 | 3.04, 3.035 | Z100 | N100 | O100 | P100 | N100 | FAIL T0_c-0.1 100 | FAIL: not quotable ZERO | fail |
| A3 | 3.04, 3.035, 3.03 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| A4 | 3.04, 3.035, 3.03, 3.025 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| A5 | 3.04, 3.035, 3.03, 3.025, 3.02 | Z100 | O100 | N100 | P100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| B1 | 3.02 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| B2 | 3.02, 3.025 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| B3 | 3.02, 3.025, 3.03 | Z100 | O100 | N100 | P100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| B4 | 3.02, 3.025, 3.03, 3.035 | Z100 | O100 | N100 | P100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |

### SEC (reported, not step 4's rule): the verdict from the 8 variants with eps_max 0.3 and 0.2 only, N1

| set | T0 c=0 | T0 c=-0.1 | T0 c=-0.25 | P1 | P2 | PASS |
|---|---|---|---|---|---|---|
| N9 | Z100 | N100 | N100 | FAIL T0_c-0.1 100, T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| A1 | Z100 | N100 | N100 | FAIL T0_c-0.1 100, T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| A2 | Z100 | N100 | N100 | FAIL T0_c-0.1 100, T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| A3 | Z100 | O100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| A4 | Z100 | O100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| A5 | Z100 | O100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| B1 | Z100 | O100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| B2 | Z100 | O100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| B3 | Z100 | O100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| B4 | Z100 | O100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |

### T0 c = -0.1 at N1: median OFF gamma0 over the draws, by window (least negative to most negative)

tau is 0.02: a ZERO call needs every window's range inside [-0.02, +0.02]. 'emax >= 0.5' are the 8 wide windows, 'emax <= 0.3' the 8 narrow ones (SEC).

| set | all 16 | emax >= 0.5 | emax <= 0.3 |
|---|---|---|---|
| N9 | [-0.1802, -0.0232] | [-0.1802, -0.0541] | [-0.0388, -0.0232] |
| A1 | [-0.1593, -0.0218] | [-0.1593, -0.0490] | [-0.0350, -0.0218] |
| A2 | [-0.1442, -0.0201] | [-0.1442, -0.0439] | [-0.0324, -0.0201] |
| A3 | [-0.1303, -0.0181] | [-0.1303, -0.0387] | [-0.0297, -0.0181] |
| A4 | [-0.1165, -0.0161] | [-0.1165, -0.0336] | [-0.0270, -0.0161] |
| A5 | [-0.1025, -0.0139] | [-0.1025, -0.0285] | [-0.0241, -0.0139] |
| B1 | [-0.1593, -0.0141] | [-0.1593, -0.0287] | [-0.0350, -0.0141] |
| B2 | [-0.1094, -0.0143] | [-0.1094, -0.0287] | [-0.0242, -0.0143] |
| B3 | [-0.1031, -0.0143] | [-0.1031, -0.0289] | [-0.0240, -0.0143] |
| B4 | [-0.1022, -0.0141] | [-0.1022, -0.0288] | [-0.0241, -0.0141] |

### Run 1 (not scored: failed its baseline control) against run 2, N1: calls that differ

None: every N1 cell has the same counts in both runs.

| set | run 1 PASS | run 2 PASS |
|---|---|---|
| N9 | False | False |
| A1 | False | False |
| A2 | False | False |
| A3 | False | False |
| A4 | False | False |
| A5 | False | False |
| B1 | False | False |
| B2 | False | False |
| B3 | False | False |
| B4 | False | False |

## Run 1 and why it is not scored

Run 1 (`run1_*`, 00:57 to 01:14 UTC) failed control 2 (N9 must repeat step 4's `planted.json` to 1e-12): counts equal in all 16 cells, median γ0 ranges different in the 3rd to 5th digit. Cause, mine: 14 normals a draw against step 4's 9, so the streams matched only in draw 1 (criteria.md section 3 said otherwise). The study stopped; `criteria_amendment1.md` (written 01:17, before the rerun) fixes it: the nine keep step 4's stream, the candidates get a second one. I had read run 1's whole output before launching run 2, and the amendment says so.
Run 2 changes only the random draws. Its counts equal run 1's in 239 of 240 cells over the three levels, and in all 80 N1 cells that are scored (the one exception is A2's T0 c = −0.1 at N2, N 63 and O 37 in run 1, N 50 and O 50 in run 2). Run 2's baseline control passes: N9's counts and median γ0 ranges equal step 4's in all 16 cells (`design.txt`, last line).
Clock note: criteria.md's header says "Written 2026-12-06 00:58 UTC"; its push was at 00:57 by the clock. The stamp is one minute ahead, and I left it as written.

## Controls (each must fire)

| control | result |
|---|---|
| `selftest` (`selftest.txt`) | rc 0 |
| `selftest --mutate=lowenv`, envelope × 0.1 (`selftest_mutate_lowenv.txt`) | rc 1: "envelope below a measured change" at four of the seven ε. Fired for the intended reason |
| baseline: N9 against step 4's `planted.json` (last line of `design.txt`) | passes in run 2: counts and median γ0 ranges identical in all 16 cells at N1 and N2. **Failed in run 1** (rc 2; amendment 1) |
| the added points move the result (`design.txt`) | True for all nine added sets (some N1 cell differs from N9's) |
| `--sets=A5 --mutate=tau0` (`mutate_tau0.txt`) | rc 1: T0 c = 0 called wrong in 35 of 100 draws at N1 (a γ0 of either sign is no longer ZERO), ZERO power 0.00. Fired for the intended reason |
| `--sets=A5 --mutate=noneg` (`mutate_noneg.txt`) | rc 1: T2 (γ0 = −0.03, −0.05) called ZERO in 100 of 100. Fired for the intended reason |
| `--sets=N9,A5 --mutate=ignorenew` (`mutate_ignorenew.txt`) | rc 1: with the added points dropped from every fit, A5 gives N9's result in every N1 cell (the control fires when no set differs) |

tau0 and noneg ran on A5, the largest set, because no set passes (criteria.md section 6). Exit codes: `run_rc.txt` (run 2), `controls_rc.txt`. The three mutation runs were on 2 processes, 2026-12-08 19:34 to 20:28 UTC by the clock, beside the #1231 jobs.

## Files

| file | what |
|---|---|
| `criteria.md`, `criteria_amendment1.md` | the rules, written before the runs; the amendment before run 2 |
| `design_fit.py`, `design_fit_run1.py` | the code of run 2, and run 1's |
| `noise.txt`, `selftest.txt`, `selftest_mutate_lowenv.txt` | the noise basis; the selftest (rc 0) and its envelope mutation (rc 1) |
| `design.txt`, `design.json`, `run_rc.txt`, `launch.txt`, `run_design.sh` | run 2 (scored) |
| `run1_*` | run 1 (not scored) |
| `mutate_*.txt`, `mutate_*.json`, `controls_rc.txt`, `run_controls.sh` | the mutation controls |
| `bound_check.py`, `bound_check.txt` | noise-free fits of T0 c = −0.25: which variants sit at a bound, per set |
| `make_tables.py`, `tables.md` | the tables in this README, made from the JSON (reads, fits nothing) |

Reproduce, from this folder: `~/venv-i1157/bin/python -B -I design_fit.py run ../fits/table_gamma.csv design.json --procs=15 --step4=../fits/planted.json` (about 17 min on 15 processes; exits 0 only if the baseline control passes), then `python -B -I make_tables.py design.json run1_design.json > tables.md`.

## Open

Step 4's rule cannot return ZERO for a curved power law through zero at these curvatures, whatever points are added. Any other test of γ → 0 (a law with a curvature term, a rule that uses only small ε, a different tau) would be a new design, written down before it runs with its planted truths, and it would say that this study was seen first. t5 decides.
