# REPORT: the constants under Lemma U, every l and j, and an interval of omega (#361)

Branch `wip/i361-const` of `~/w361w`, from 081a1de59. Started 2026-12-23 19:16 UTC (`start.txt`). All numbers below are
printed by the commands in the table; logs in `~/out361w/logs/`.

## Verdict

- **Every sup of 10.10.2 is finite, and the table is right.** My second implementation, with my own tail bound, gives the same
  ten numbers (none above the table's) for every l and j. No counterexample. Each sup sits at a small index (j = 10 for the
  three Theta; l = 5 and 4 for B_a, B_b; i = 4 for c_S) and falls after it; my tail bound for n >= 500 is at most 0.66 of the
  sup (Theta_s: 10.388 against 15.741).
- **Lemma C holds for every n.** Proof: n - 1 interior terms, each at most t_1 t_{n-1} by the convexity of log t, and n - 1 <=
  r_{n-1}, so the interior is below t_1 t_n. *Proved*.
- **The constants hold as balls** for omega = 2 pi/1.64389375 (1 +- r) up to r = 0.028 (where r_m increasing for m >= 1 fails).
- **Lemma U's closing step closes at K = 4.2 up to r = 0.02074** (it does not close at 0.02077; 16 pieces, so this is a lower
  bound on the largest r). It covers |omega_M/omega_inf - 1| for M = 3, 5, 7, 9: 1.56e-2, 7.7e-4, 2.6e-5, 5.7e-7. This is for
  my constants (kappa and Psi in closed form), not the note's (note's smallest K at r = 0 is 4.189, mine 4.049).
- **Not proved on the interval:** Lemma Z, the cut-tail bound, the level gate G and the exact tables under them. The cut-tail
  theorem's hypothesis c^2 < kappa_0 (c = 1.81, xi = 0.998346) breaks at r = 1.66e-3.

Blind part, honestly: my first read of the notes (a Read of lines 1252 to 1410) also showed B5's grouping and the prose under the
10.10.2 table. So "near end, far end, middle" was not blind. What is mine: Lemma C, the middle bound `t_a t_{K-a} <= t_M t_{K-M}`
(same convexity, a different use), the tail evaluation by shift domination (no dyadic ranges), and the proof of r_m increasing
for c <= 3.859. `derivation.md` was committed at 79386e2 (in `~/out361w`, its own repository) before I opened `route3_rest.py`.

## Branch commits (`~/out361w/patches/`)

| commit | title |
|---|---|
| 3a130c2b | route3_const_second: the 10.10.2 constants for every l and j |
| d7c7191a | route3_const_interval: Lemma U's closing step with omega a ball |
| 6542e7a3 | route3_const_interval: containment check against MyCrude, mutation |
| 6d519744 | route3_const_second: powers as products, n = 1 for c_S |
| 898be3b3 | proof: constants under Lemma U for every l, j and an interval of omega (the review, the CSV, SOFTWARE.md's index) |
| 57115b0e | proof: route3_const_review, fixed point at the edge of the interval |


## Commands (from `solver/proof` unless said; all under `nice -n 10`, `~/venv/bin/python`)

| command | exit | decisive line |
|---|---|---|
| `route3_const_second.py --N 500` | 0 | all ten constants <= table; "all checks passed"; 1.3 s |
| same `--mutate=tau2` | 1 | FAIL Lemma C (tau = 2) |
| same `--mutate=nomid` | 1 | FAIL tail T(n) >= exact S(n): ('cS', 10, 'mid') |
| same `--mutate=nofar` | 1 | FAIL ... ('Vp', 10, 'far'); exact/T 1.47 at large n |
| `route3_const_second.py --N 400 --rel 1e-3 --split 8` | 0 | the table with omega a ball |
| `route3_rest.py --consts` | 0 | same ten numbers; Lemma C worst 0.672657 (mine 0.6727) |
| `route3_const_interval.py --check` | 0 | ball recursion = MyCrude to 3.55e-15; contains MyCrude at omega' = lower, middle, upper (r = 1e-2) |
| same `--mutate=ball_mid` | 1 | FAIL contains MyCrude (omega' lower: ('Q', 3)) |
| same `--mutate=ball_ba_half` | 1 | FAIL equals MyCrude: 2.08e-01 |
| `route3_const_interval.py --close 0.02074 4.2 --split 16` | 0 | closes; (x_h, v_h, e_h) = (0.2895, 0.2078, 1.532) |
| `--close 0.02077 4.2 --split 16`, `--close 0.0208 ...` | 1 | does not close |
| `--close 0 4.0` | 1 | K below the smallest K (4.0486): does not close |
| `--close 0.03 4.2 --split 16` | 1 | FAIL (R2) c upper 3.8746 > 3.8593 |
| `route3_const_interval.py --scan 4.2 data/route3_const_interval.csv` | 0 | rows r = 0 to 1e-2 and M = 3, 5, 7, 9 all close; bisection 0.02074 / 0.02077 (about 10 min); rerun on the final code writes an identical CSV (diff) |
| `route3_const_interval.py --crude_sens` | 0 | Crude X_m x1.22, 1.35, 1.64, 2.0 at m = 101, 151, 251, 351 for r = 1e-3 |
| `wrap_prose.py --since 081a1de59` | 0 | 0 of 181 files gained over-long lines |
| `proof_status_lint.py`, `check_links.py` (root) | 0, 0 | 0 broken links |
| `make_doc_index.py check` (after `write`), `check_csv_makers.py` | 0, 0 | 250 CSVs named |
| `check_la_sites.py` | 0 | 0 left, 0 stale (no exemption needed) |

Forecast and score: `forecast.md` (scan: forecast 15 min, took about 10; bisection in the forecast range).

## Not done

- (d) is a list from reading 10.16, 10.19, 10.20, lemmaZ_cut_group.md; no code, as asked. I did not read `route3_cut_group.py`
  (arb Lemma E) nor `route3_super.py`; the claims on x_99 and the 2910 tables rest on the notes' description.
- I did not run the exact tables (x_{99,0}) at other omega, so there is no number for how fast the level of the template moves.
- The interval statements assume the model of 10.10.4 at each omega of the interval (a parametric family) and the L1 to L5 of
  10.17.2 as reviewed in lemmaU_review.md. Neither was checked at omega != omega_0.
- The ball is centered at 2 pi/1.64389375 and contains omega_inf (2.7e-9 away, added as 1e-8). A ball centered between omega_inf
  and omega_M needs half the radius; not run.
- r_max (0.1932) and r_t = 0.09253 are readings at one omega: no ball statement.
- The step closes at the largest r in 16 pieces; a finer cut would give a slightly larger r.
- The sups are proved for the first-order model with kappa = 2, J_0 = 10 as in the table; I did not derive kappa and J_0.

## Wrong in the notes

- Nothing in the numbers of 10.10.2. Two points of wording: (1) 10.10.2 and 10.10.1 check Lemma C for n <= 3000 only; it holds for
  every n by the convexity argument above. (2) The cut-tail theorem's hypothesis c^2 < kappa_0 has 0.33% of room (xi = 0.998346) and
  the notes do not list it among the places that depend on omega_0.
- 10.18.1's note-mode constants (kappa 0.5068, Psi 18.10 nu) are numbers at omega_0; they are not valid on an interval. Mine are
  closed forms.

## Proposed findings row (<= 400 characters)

`#361 | the sups of 10.10.2 (c_S, B_a, B_b, Theta_s, Theta_v, Theta_d, Lemma C) | *certified* for every l, j by a second program with its own tail bound (tail proved by hand); Lemma U's closing step at K = 4.2 closes for omega in 2 pi/1.64389375 (1 +- 0.0207), covering omega_M, M = 3 to 9 (*certified*, my constants; Lemma Z and the gate G are not extended)`

## Proposed issue comment (#361)

Two things under Lemma U checked. (1) The ten constants of 10.10.2 hold for every l and j: a second program with its own tail
bound (`route3_const_second.py`) equals the table, each sup is at its small index and falls; Lemma C holds for every n (interior
<= t_1 t_n, by convexity of log t and n - 1 <= r_{n-1}). Controls tau = 2, middle group dropped, far-end terms dropped exit 1.
(2) With omega a ball of relative radius r, the constants rise by 0.17% (t_1) to 0.35% (Theta_s) per 1e-3 of r (table in
`proof/route3_const_review.md`), and Lemma U's closing step (my constants, Crude's table to nu = 149 redone in balls)
closes at K = 4.2 up to r = 0.02074. That covers omega_M for M = 3, 5, 7, 9 (needed 1.6e-2, 7.7e-4, 2.6e-5, 5.7e-7). Not extended:
Lemma Z, the cut-tail bound and the level gate G. Their tables (x_99, the 2910 table, the kernels) are at one omega and need
recomputing; the cut-tail theorem's c^2 < kappa_0 (c = 1.81) fails at r = 1.7e-3, so c must drop for a ball. Derivative bounds for
the tables do not exist; the r_max reading is numerical evidence at one omega.
