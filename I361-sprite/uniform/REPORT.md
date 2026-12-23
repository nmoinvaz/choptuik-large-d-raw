# Report: H1 for every nu by a nu-uniform crude bound (#361)

Written 2026-12-23 (sprite clock; start 04:07 UTC, `start.txt`). Branch `wip/i361-uniform` of `~/w361n`, from 748117fe. Patches in `~/out361n/patches/`.
Logs: `~/out361n/logs/` (one per command, exit codes in `~/out361n/cmds.txt`), `~/out361n/hi/` (exact tables), `~/out361n/forecast.md`.
Proposed folder in the raw-data repository: `I361-sprite/uniform/` (logs, cmds.txt, the two exact CSVs, forecast.md).

## Verdict

**Part A closes. Part B does not. H1 for every nu is not proved; Conjecture C stays open.**

- **Lemma U (Part A, new, *proved* by hand to finite conditions that are *certified* in arb; *conditional* on the model of 10.10.4, 10.10.2's sups and L1 to L5 of 10.17.2).**
  For every odd nu, X_nu <= 0.27017 * 4.2^nu / nu^2, vs_nu <= 0.1593 * 4.2^nu / nu, eps_nu <= 1.486 * 4.2^nu / nu, so sup_l |u_nu(l)| <= 0.27 * 4.2^nu / nu^2.
  K = 4.5, 5, 6 close too; K <= 4.15 does not (closed constants), K = 2.9 runs away. A float64 direct sum (second evaluation) closes at 4.0 and not at 3.8.
- **Part B, the first step that fails is one 10.17.3 did not list: the template level.** H1 in the template route is |x_{nu,L0}| <= T_nu(L0).
  max over L0 of T_nu(L0)/t_L0 grows like (q^{1/2} e^{omega sqrt(mu)})^nu. For 10.16's template (mu = 0.54, q = 1/50) that is 2.35^nu, below even Crude's computed 2.953^nu.
  The level is under Lemma U by 10^60 (nu = 101) to 10^541 (nu = 2001) at its best L0 = 1.40 nu. The "factor 13 per unit" of 10.17.3 is for the Ymax test only.
  A level above the bound at every nu >= 251 needs (mu, q) = (0.9, 0.035) or (0.99, 0.02) (K = 4.2).
- **Lemma Z at L0 = c nu**, the three places of 10.17.3: (1) counting: not needed, B0/D falls with l (1e-15 to 1e-466). (2) fixed degree: for each l, B1 and B2 are
  nonincreasing in nu (proved), so it becomes a check at nu_min(l) = ceil(l/c) for every l, an infinite family. (3) shape beyond l = 25: with mu = 0.9 the B2 (two-tail) part
  reaches 1 at l = 132 (q = 1/50) and l = 174 (q = 0.035), for every nu (value at nu = 1e5 + 1), growing x2^l; B1/D at q = 0.035 is 0.93, 0.22, 0.055 at nu = 501, 1001, 2001.
  The 2^l comes from replacing m^{2l'} by nu^{2l'} for each tail; the multinomial identity would remove it, carrying it needs the tail index apart from l: not done.
  The lower bound on X_nu(0) at rate 0.0961 is not needed in the template route (only the Ymax test needs it).
- A direct template run with the late level at L0 = 200 closes for every odd nu in (99, 301] (worst 0.804), so the B2 failure is of the bound. A fixed L0 = 460 fails at nu = 101.
- **Finite range extended:** the majorant table from x_1 alone with Lemma U's level closes to nu = 351 (L0 = 420), 0.0092292 per step, level share <= 9e-5. So
  |f_nu| <= (1/2) X_nu(0) <= C 0.00923^{(nu-1)/2} is *certified* for every odd nu <= 351 (10.17: 251). The model is the one of 10.10.4.

```
 Lemma U (A, proved)               level (B)                                  Lemma Z at L0 = c nu (B)
 sup|u| <= 0.27 4.2^nu / nu^2  -->  H1 needs T_nu(L0)/t_L0 >= bound     -->    X_nu <= T_nu on l < L0
                                    10.16 template: 2.35^nu  FAILS            B2 >= 1 from l = 132 to 174  FAILS
                                    needs mu >= 0.9, q >= 0.02
```

## Branch commits (748117fe..HEAD)

See `git log --oneline 748117fe..HEAD` (11 commits: `--exact_hi`, `--uniform`, `--uniform_direct`, `--uniform_at`, `--levelscan`, `--lemmaz_big`, `--lemmaz_cross`,
`--template_big`, the gates and controls, and `notes: 10.18`). Only `solver/proof/route3_super.py` and `notes/P6_route3.md` were edited. Note 10.18 is 100 lines.

## Commands, exit codes, decisive lines

Run from `solver/proof` with `nice -n 10`; the full list with exit codes is `cmds.txt`. The decisive ones:

| command | exit | decisive line |
|---|---|---|
| `--uniform 151 600 6,5,4.5,4.2` | 0 | K = 4.2 closes: x_h 0.270170, v_h 0.159327, e_h 1.48584; theta 0.522728; kappa 0.5068, 0.0934, 0.5072, 0.0948; Psi <= 18.0954 nu |
| `--uniform 151 600 4.15,4,3.5,2.9` | 1 | none closes (control: K below the computed growth fails) |
| `--mutate=uni_kappa / uni_w1 / uni_psi / uni_theta / uni_gb / uni_pair --uniform 151 600 5` | 1 each | kappa gate 6.4; weights <= 1 x_h = 5998; the others fail their gates |
| `--uniform_direct 4.2 151 400` / `4.0` / `3.8` / `2.9` | 0 / 0 / 1 / 1 | second evaluation: closes at 4.0, runs away at 3.8 |
| `--uniform_at 4.2 41,101,151,251,253,301,501 CSV` | 0 | bound above Crude X_nu by 10^36.7 (253), 10^44.0 (301), 10^74.3 (501); above the exact sup by 10^353 (253), 10^425 (301) |
| `--exact_hi 900 3200 301` (run A) | 0 | 5535 s; nu = 253 at 3924 s; rows to 151 equal 10.17's table (`--exact_cmp`: 0.0) |
| `--exact_cmp A 10.17 csv` / `--mutate=cmp_perturb` | 0 / 1 | worst relative difference 0.0 / 1e-9 planted, caught |
| `--levelscan 4.2 …`, `5 …` / `6 …` / control mu 0.54 | 0 / 1 / 1 | (0.9, 0.035) +3.9 at nu = 251; (0.54, 0.02) -98.1 at 251, -541.2 at 2001 |
| `--lemmaz_big 25 1/2 501,1001` | 0 | reproduces 10.16: 0.6126, 0.1441 |
| `--lemmaz_big 300 {1/2,4/5,9/10} 501,1001` (+ `7/200`, 5001) | 1 | B2/D 1.5e50 (mu 1/2), 1e38 (mu 0.9, q 1/50), 7e22 (mu 0.9, q 0.035) at l = 249, equal at nu = 501 and 1001 to 10% |
| `--lemmaz_big 1000 9/10 10001 7/200` | 1 | B1/D 0.0075 at l < 1000, B2/D 1e515 |
| `--lemmaz_cross 300 9/10 100001 7/200` (and 1/50, 1/2) | 1 | B2/D >= 1 first at l = 174 (132, 113) |
| `--mutate=lzb_mu1 --lemmaz_big 90 1/2 1001` | 1 | D_l < 0 caught (the unmutated run exits 0) |
| `--template_big 200 9/10 99 301` (q = 1/50, 7/200) | 0 | worst X/T 0.804 at l = 199 |
| `--template_big 460 9/10 99 301 7/200` | 1 | X/T = 1.8e32 at nu = 101, l = 459 |
| `--table_crude 351 420 0` | 0 (log says ok; nohup, exit not captured) | 0.0092292 per step, level share 9.02e-5 |
| `--rho 41/61/82/123/4100 41` | 0 | 57.0 / 67.6 / 74.8 / 83.1 / 102.8: 10.17's numbers confirmed |

## Not done

- A proof of Lemma Z at L0 = c nu, a template with mu >= 0.9, a repair of the B2 estimate (multinomial identity with a two-index state), a template cut at L0(m) = c m.
- The exact table at nu = 501 (needs N about 1400, 5000 bits, about 15 h at the measured rate; not run). nu = 253 and 301 were run.
- Lemma U below nu_0 = 151 is from the table (arb), not by induction. The pair-sum and kernel constants have one float second evaluation (`--uniform_direct`) that shares the recursions.
- A lower bound on |f_nu| and theta_nu -> theta_inf (untouched).

## Anything wrong in the notes

- 10.17.3: "so there is a factor of 13 per unit to spend" and "H1 at L0 = ceil(1.5 nu) follows from |u| <= K^nu, K < 39" are right for the Ymax test and wrong for the template of 10.16, whose level
  rate is 2.35 at best (below 2.953). No number in 10.17 is wrong (its 57.0, 74.8, 102.8 reproduced); I did not edit 10.17.
- 10.17.3 lists "a lower bound on X_nu(0) at the rate 0.0961" as needed. The template route does not need it.
- notes/P6_route3_review.md has an (H1) and (H2) that are the envelope hypotheses of 10.4, not this H1.
- Not a note error: in my `--exact_hi` run A the `spread_rel` column is 0.0 from nu = 91 (float64 underflow of the absolute spread, code fixed after the launch; run B divides in arb
  but a ball centred on 0 also prints 0.0). So the extrapolation error of run A is judged only by the bit-equality with 10.17's table to nu = 151 and by run B (below).

## Proposed findings row (<= 400 characters)

F869 | 2026-12-23 | #361: the crude bound on sup_l |u_nu(l)| of 10.17 is <= 0.27017 * 4.2^nu / nu^2 for every odd nu (closed pair-sum, kernel and Psi constants, arb, induction from nu = 151); K <= 4.15 does not close. The template of 10.16 has level rate 2.35 < 4.2, so H1 above nu = 351 is open; Lemma Z at L0 = c nu fails (two-tail part, from l = 113 to 174). | certified | P6 route 3

## Proposed issue comment (#361)

Part A closes. Lemma U: in the model of 10.10.4, for every odd nu, sup_l |u_nu(l)| <= X_nu <= 0.27017 * 4.2^nu / nu^2 (vs, eps likewise), by an induction from nu = 151 with closed constants (pair sums, weights |rho_{j+1}/rho_j| <= 0.5228, kernels, Psi <= 18.1 nu), certified in arb; K <= 4.15 fails, K = 2.9 fails. A float second evaluation agrees (closes at 4.0, fails at 3.8). The majorant table with this level closes to nu = 351.
Part B does not. (1) The level of 10.16's template grows like 2.35^nu, under Lemma U for every L0 (10^98 at nu = 251, 10^541 at 2001); it needs mu >= 0.9 and q >= 0.02 to clear 4.2^nu. (2) With such a template, the two-tail part B2 of Lemma Z grows 2^l and reaches 1 at l = 113 to 174 for every nu, so L0 = c nu cannot be reached by the aggregated bound; B1/D is small from nu ~ 1000. A direct template run at L0 = 200 closes to nu = 301. The 10.17.3 factor 13 is for Ymax only; the template route needs no lower bound on X_nu(0).
Exact tables to nu = 301 (253: 3924 s, 301: 5535 s) agree with the bound (10^353, 10^425 above the exact peak); nu = 501 not run (about 15 h).
Open: B2 repair (multinomial identity with a tail index), template with mu >= 0.9, H1 above 351, lower bound on |f_nu|.
