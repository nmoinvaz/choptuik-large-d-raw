
## 18. The Stokes derivative in multiprecision, and the rows at M = 5 (#1128)

**Verdict.** The law of §17 is not established at either M (numerical evidence).

- D_k is now known at both M: its rows agree between radii to 1.4·10⁻³¹ at M = 3 and 1.3·10⁻²³ at M = 5.
- A planted S of §17's form, with a constant W, comes back within 2.5·10⁻⁴ at both M.
- On the join's S the pass criterion fails for every pair at both M.
- At M = 3 the slow pair's two-point rows still approach D_k's like 1/n, as §17 found. Against the second zero's D_k
  they stay near sine 0.22. A fit over all points does not approach D_k's row.
- At M = 5 nothing is shown. The slow pair's sine falls from 0.45 to 0.08 at D 400 → 500, not like 1/n. On eight of the
  nine windows it is smaller against the second zero's D_k, so D ≤ 400 does not tell the two zeros apart.
- The faster pairs' own rows do not approach D_k's. So W was not computed, and no uniform statement follows.

**D_k.** `stokes_mp.py` takes DJ from the variational equations along the certificate's path and M(ξ₁) from the same
Taylor integrator on the real axis, at 256 bits with a local tolerance of 10⁻³⁶. The zero is the certificate's, refined
by one Newton step. The fast solutions start at ξ = 0.075 from their asymptotic series. With y = y* + δ, D = ξP, S = zQ,
z = ξ², and s = iμw, a fast solution is (ξ u_P, z u_Q, u_C) e^(−1/(2z)), u = z^λ Σ c_j z^j, and

```math
2z^2u_P'+u_P=z\,d\Phi,\qquad 2z^2u_C'+u_C=z^2\,dCE,\qquad 2z^2u_Q'+u_Q=d[C\Phi]+z\,\big(d[CE\,P]-(2+s)u_Q\big),
```

with Φ = [C Q] − (1 + s)P, E = [P P]/2 and CE = [C E]. (λ, c_Q0) is an eigenpair of G. At ξ = 0.075 the series solves
the integrator's linearized equations to 4.3·10⁻³² at M = 3 and 3.6·10⁻²⁸ at M = 5, relative. Nothing is taken from
`join2_weak.py`'s linear algebra. The rows at ξ₁ = 0.2, 0.25 and 0.3 are compared as directions. `stokes_mp.csv` holds
them.

The start point matters at M = 5. The background is integrated forward from the series of y* at the start, and its error
grows like the fast solutions. From ξ = 0.063 the slow row at ξ₁ = 0.2 and 0.3 differed by 2.5·10⁻⁷, over the bar of
10⁻¹⁰.

Against `join2_weak.py`'s double precision at ξ₁ = 0.2 (M = 3), the slow rows are at sine 2.1·10⁻⁴ and the second
pair's at 4.1·10⁻⁹. So §17's target was right to the accuracy it claimed.

**Planted truth.** S = E n⁻¹ Q n^−G (1 + R/n) D_k, with seeded random Q and R, goes through the code that reads the real
blocks, at their D. Two estimators of a row are used, and neither reads D_k to form it.

- Two points: the left eigenvectors of the transfer between them, as in §17. The window for an upper D takes the nearest
  lower D at which every (Im λ_i − Im λ_j) ln(n2/n1) stays 0.5 rad or more from 0 mod 2π. The phases alone choose it.
  Every pair has windows up to D 500, so no D was added. Its error is of order 1/n, so it cannot reach 10⁻³ here.
- All points (D ≥ 80): the p for which n^λ p (nS/E) is closest to a + c/n + d/n². The row is a.

The second estimator was chosen before the planted and the real runs. With (1 + R/n) its form is exact, so the test
with terms in 1/n² and 1/n³ is the one that can fail:

| pair | M = 3, sine | M = 5, sine |
|---|---|---|
| slow | 1.5·10⁻⁴ | 1.6·10⁻⁴ |
| second | 1.4·10⁻⁴ | 1.8·10⁻⁴ |
| third | | 2.5·10⁻⁴ |

The bar of 10⁻³ is met at both M. §17's planted row missed it because its windows held D 200 → 300, where two modes'
phases nearly coincide.

This truth is kinder than the data. With a correction W (1 + L/n) of the outer factor, L random, the all-point fit
misses at 6.4·10⁻² at M = 3 and 0.20 at M = 5 (`--left=1 --second=1`). §17 allows such a term.

**The comparison.** The slow pair, sine of the two-point row to D_k's:

| M = 3 window | sine | sine × n | M = 5 window | sine | sine × n |
|---|---|---|---|---|---|
| 30 → 50 | 0.507 | 18.6 | | | |
| 50 → 63 | 0.153 | 8.3 | 50 → 63 | 0.447 | 24 |
| 63 → 80 | 0.136 | 9.4 | 63 → 80 | 0.679 | 47 |
| 80 → 93 | 0.083 | 7.0 | 80 → 92 | 0.379 | 32 |
| 93 → 108 | 0.076 | 7.5 | 63 → 120 | 0.522 | 44 |
| 108 → 120 | 0.068 | 7.6 | 120 → 200 | 0.362 | 55 |
| 120 → 200 | 0.058 | 8.9 | 200 → 250 | 0.323 | 72 |
| 120 → 300 | 0.213 | 40 | 250 → 320 | 0.177 | 50 |
| 300 → 400 | 0.025 | 8.5 | 320 → 400 | 0.241 | 86 |
| 400 → 500 | 0.018 | 8.2 | 400 → 500 | 0.082 | 36 |

At M = 3 the window D 120 → 300 has a phase separation of 0.56 rad, barely over the rule. Without it sine × n stays
between 7.0 and 9.4 from D 50 → 63 to D 400 → 500. The last two windows, taken linearly in 1/n, give 4.3·10⁻³.

The all-point fit (D ≥ 80, three terms) is at sine 0.16 to D_k's row at M = 3, with a relative residual of 0.11, against
2·10⁻⁵ on the planted S. At M = 5 it is at 3.9·10⁻², residual 2.5·10⁻². Other choices of D and terms give 2.3·10⁻² to
0.19 at M = 3 and 3.9·10⁻² to 0.12 at M = 5, a range over fit choices. A fit of all modes at once, with general
matrices, does not do better on the slow row at M = 3 (6.8·10⁻² to 0.41). None of the planted forms reproduces both of
M = 3's results. So the data hold a term that the model of these fits does not.

**The faster pairs.** Their own rows stay far from D_k's: 0.35 at the best window at M = 3, 0.98 or more at M = 5. A 1/n
term of W would put the slow mode, the largest part of nS/E, on top of a faster one. So the parts of the rows orthogonal
to the slower pairs' rows were compared too. This measure was chosen after seeing the data.

- M = 3, second pair: 0.073, 0.056, 0.052, 0.027 and 0.0047 on the windows from D 63 to 200, 0.019 at 200 → 400 and
  0.0024 at 400 → 500. The window D 120 → 300 gives 0.98. It is not a clean 1/n.
- M = 5: the second pair's is 0.08 to 0.76 from D 63, with 0.71 at the last window. The third's is 0.71 to 0.92.

At M = 5 the slow pair's sine × n is 36 at the last window, against 8 at M = 3. §17's powers at M = 5 approach
their limit with a coefficient several times M = 3's too. So D ≤ 500 may be before the asymptotic range there. That
is not tested.

**Controls.** Each must fail (exit 1).

| command | what is changed | what fires |
|---|---|---|
| `rows 3 --mutate=coupling` | one coupling's sign | max \|J\| = 36 at ξ₁ = 0.2: p is not a zero |
| `rows 3 --mutate=second` | DJ at the second zero, (3.7706, 1.1286) | the rows change with ξ₁, by up to 0.15 |
| `double --mutate=second` | each row against its pair's other mode | the slow rows' sine, 0.88 |
| `compare 3 --planted --mutate=lambda` | the slow pair's Re λ up by 0.5 | the fit, 5.4·10⁻³ (7.9·10⁻³ at M = 5) |
| `compare 3 --planted --mutate=second` | D_k of the second zero | the fit, 0.25 (0.17 at M = 5) |

On the join's S the pass criterion already fails, so a control's exit code says nothing there. The values do.

- M = 3, D_k of the second zero: the slow pair's two-point sine stays between 0.20 and 0.25 from D 50 to 500, against
  0.018 at D 400 → 500 with the right D_k. The second pair's row modulo the slow one ends at 5.7·10⁻² instead of
  2.4·10⁻³.
- M = 5, D_k of the second zero: the slow pair's two-point sine is smaller than with the right D_k on every window but
  the last, where it is 0.17 against 0.08. The all-point fit prefers the right one, 3.9·10⁻² against 0.15, but misses
  its bar with both.
- λ moved (`--mutate=lambda`): the two-point rows do not use λ, and the all-point fit at M = 5 barely changes, from
  3.9·10⁻² to 3.6·10⁻². So that fit does not test λ on the real data.

**Two runs that hung.** `rows 5` at the second zero and `rows 3 5 --mutate=coupling` ran for five hours without
returning and were stopped. They had no time limit, and the integrator has no step limit. The coupling control went on
past ξ₁ = 0.2, where p is already not a zero; it now stops there. The second zero was started at ξ₁ = 0.2 from its
stored 9 digits, and its Newton now starts at ξ₁ = 0.12. That a path blew up in each is inferred: the runs kept no log of
their steps. Run the controls and the second zero under `gtimeout`.

**Not done.** The outer factor W (step 5 of the task), since the comparison does not pass at either M.

**Checks and commands.** From `solver/factored_s/`, with DIR for the output and BLOCKS the `--out` folder of §17's
`join2_weak.py block`:

    python3 stokes_mp.py rows 3 5 --csv --json=DIR
    python3 stokes_mp.py rows 3 5 --at=second --json=DIR
    python3 stokes_mp.py double --json=DIR
    python3 stokes_mp.py compare 3 --blocks=BLOCKS --json=DIR
    python3 stokes_mp.py compare 3 --blocks=BLOCKS --json=DIR --planted --second=1
    python3 stokes_mp.py compare 3 --blocks=BLOCKS --json=DIR --mutate=second

and the same for `compare 5`. `compare` on the join's S exits 1, and the planted one exits 0.
