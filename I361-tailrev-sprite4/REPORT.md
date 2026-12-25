# REPORT: review of the mode determinant's tail bound (#361, P13)

Branch `wip/i361-modes-tail-review` (worktree `~/w361tailrev`, from bb1c595f6). Start 2026-12-25 09:46 UTC. All numbers
come from files a script wrote: `solver/inner_conv/data/review_mode_tail_*.csv` and the logs in `~/out361tailrev/`.

## Verdict

The claim of proof/A_all_modes_tail.md does **not stand** for solution 2. The mathematics of the bound is right and the
bound is sound against every block I could measure. Its two inputs are wrong or unproved, and the head it asks for does
not exist in the stored data.

1. **The margin is 2.3e-11, not 2e-8.** The change of the quotient of the head monodromy (J = 80, |ν| ≤ 60, the five
   multipliers outside the line removed) that the weighted norm of A_all_modes_second.md §5 tolerates is
   δ = (1 − a₀)/(|C||C⁻¹|) = 2.29e-11 (ρ′ = 0.9; |C||C⁻¹| = 4.4e9, against 6.4e5 for solution 1). The most any norm could
   tolerate (the stability radius, min over |z| = 1 of σ_min(z − Mq)) is 5.5e-11 for the quotient by the three closed
   forms and 1.9e-10 by all five. The assumed 2e-8 is 870 times too large.
2. **(★) at J = 112, N = 101 is 2.8e-9: 120 times over.** With the stored 130 powers the exact block ends at 128 and the
   largest head the method evaluates is J = 126: (★) = 3.5e-11 (N = 121). It fails 2.3e-11. J = 128 is outside the method
   (ε_th = 4.6). For 2.3e-11 the number asks for J ≈ 128, N ≈ 121 and for the head in about 128-bit arithmetic.
3. **H3 (Q = 0.70) cannot be proved by a contraction.** The tail beyond power 130 closes to a weight ρ′ = 1/28.8, a decay
   of 0.80 per power (L_H = 0.78; 0.77 fails: L_H = 1.05): Σ_μ|Y_(j,μ)|ρ^j ≤ 6.1e-6 · 0.8^j for j > 130 (arb algebra on float64 norms;
   `data/review_mode_tail_tailh3.csv`, with the same envelope for c, W, Z, G). At Q ≥ 0.741 the note's weights e^(0.3 j) diverge; with Q = 0.80
   a_f ≤ 0.22 and (★) at J = 112 is 9.0e-6 (a_f = 0.2).
4. **H2 is unsupported beyond power 97 and not needed.** The 1/36 certificate (r = 1.37e-20) gives a relative 1e-4 to
   power 97; the 1/48 one (r = 5.31e-23) to power 63. Replacing κ = 1e-4 by the certificate's own radius lowers (★) at
   J = 112 from 2.35e-9 to 1.48e-9 (κ = 1e-4 was too large at low powers).
5. **Remaining of H1 to H4:** H1 (plus the unproved handling of the pair, F4), H3, H4 (not rechecked). The status word
   stays *conditional*; H3 is the condition that fails.

## Branch

Two commits on top of bb1c595f6 (`~/out361tailrev/patches/` has them as patches; the working history of nine commits was
squashed into these):

    3f0d390f5 review_mode_tail: check the tail bound of the mode monodromy
              solver/inner_conv/review_mode_tail.py (new, 546 lines) and solver/inner_conv/data/review_mode_tail_*.csv (8 tables)
    bb3bb1ec2 proof: review the mode determinant's tail bound (#361)
              proof/A_all_modes_tail_review.md (new, 159 lines) and SOFTWARE.md's folder list (make_doc_index.py write)

Final checks from the root, all exit 0: `wrap_prose.py --since bb1c595f6` (0 files gained long lines), `proof_status_lint.py`,
`check_links.py` (0 broken), `make_doc_index.py check`, `check_csv_makers.py`, `solver/proof/check_la_sites.py`.
The script is float64 only (no 80-bit longdouble), so it runs on an ARM Mac; `margin` and `tailh3` need python-flint.

## Commands, exit codes, decisive lines

Inputs `~/in361b/centre_36_m131.json` (sha256 59812453…) and `centre48_ns.json` (d3aaae27…). All under `nice -n 10`,
OMP_NUM_THREADS=1, at most 3 processes, longest single run about 12 minutes (`sens` at J = 120 to 126; `direct`, `margin`, `lognorm` 3 to 8).

| command | exit | decisive line |
|---|---|---|
| `mode_tail.py CENTRE bound --Js=112 --Ns=inf,101 …` (reproduction) | 0 | `J=112 N=101: … (*) 2.79e-09`, I0 = 8.761, I1 = 11.27, I2 = 14.06 |
| `mode_tail.py selftest`; `--mutate=halve`; `--mutate=noschur` | 0; 1; 1 | `PASS selftest`; `FAIL … (mutation halve)`; `bound 1.0000 FAIL` |
| `review_mode_tail.py selftest` (5 planted checks); `--mutate=halve`, `delta`, `noproduct` | 0; 1; 1; 1 | planted 1: e^I = 4268.024 = \|exp(πA)\|; (★) sharp at e² = 0.1 |
| `h2 CENTRE_36 CENTRE_48`; `--mutate=radius` | 0; 1 | `largest j with a relative 0.0001: 63 … 97` |
| `own CENTRE_36`; `--mutate=drop` | 0; 1 | `largest relative difference 1.7e-15` (drop: 9.7e-1) |
| `oblique CENTRE_36 --J=112`; `--J=48 --mutate=omega` | 0; 1 | residuals 6.9e-13, 4.1e-13, 2.4e-13; share × \|T12\| 1.8e-10 (J = 80), 6e-16 (112) |
| `lognorm CENTRE_36 --Js=80,112 --sec=200`; `--Js=80 --mutate=halve` | 0; 1 | own I0 8.716, 8.722; section I1 10.563 below 11.271 |
| `direct CENTRE_36` (J = 120, 64 steps); `--mutate=bound` (small config) | 0; 1 | E_ht, E_th as the note's; E_hh 1.8e-5, 7.8e-7, 3.4e-8, 1.4e-9 |
| `margin CENTRE_36 --J=80 --N=60 --prec=700`; `--J=48 --mutate=delta` | 0; 1 | `delta 2.286e-11`; stability radius 5.46e-11 (3), 1.86e-10 (5) |
| `tailh3 CENTRE_36`; `--planted --J=100`; `--planted --J=100 --mutate=nosource` | 0; 0; 1 | `largest x that closes: 1.250 … Q' = 0.8000`; planted R ≥ actual by 4, 5, 12 |
| `sens CENTRE_36 …` (9 scenarios, J = 112, N = ∞) | 0 | see the table below |

(★) at J = 112, N = ∞ under changed hypotheses (`data/review_mode_tail_sens.csv`):

| scenario | (★) |
|---|---|
| the note (κ = 1e-4, Q = 0.70, a_f = 0.3) | 2.35e-9 |
| H2 = the 1/36 certificate (r = 1.37e-20 per power) | 1.48e-9 |
| Q = 0.74, a_f = 0.3 | 2.35e-9 |
| Q = 0.77, a_f = 0.3 | inf (Gershgorin d = 8.8e8) |
| Q = 0.77, a_f = 0.25 | 1.03e-7 |
| Q = 0.77 or 0.80, a_f = 0.2 | 1.04e-5 |
| H2 certificate, Q = 0.80, tail × 2e4, a_f = 0.2 / 0.15 | 9.0e-6 / 1.4e-3 |

By J, N = ∞: 104: 2.6e-8; 112: 2.35e-9; 120: 2.10e-10; 124: 6.26e-11; 126: 3.42e-11; 128: ε_hh² 1.87e-11 but ε_th = 4.6.

## Not done

- H3 is not proved at 0.70 and I found no route to it (the contraction closes only to 0.80; a centre with more than 130
  powers, or a norm-free argument, would be needed). No rigorous version of any number here: float64 sums and
  eigenvalues; arb only for the scalar algebra of `tailh3` and the Lyapunov solve of `margin` on float64 inputs.
- δ_allowed is an estimate from a float64 monodromy (floor 1.3e-12, 6% of 2.3e-11). The 5-split weighted norm treats the
  pair as an invariant subspace of the head; the perturbation of that subspace by E is not bounded (F4).
- The oblique term is estimated as (share of the closed forms beyond J) × |T12|, not as the note's |R⁺||RᴴMW|.
- J = 128 and above were not evaluated (the method needs the exact block beyond J + 1). No 128-bit head monodromy.
- Weighted sums of H2 (e^(σ|μ|)) and harmonics beyond 131: not examined. Solution 3 not examined.
- I read mode_tail.py in full before deriving the lemmas (the task asked for the reverse); the independence of the
  review is the second implementation, not the derivations.
- A sharper bound for E_hh (F8) was not attempted.

## Anything wrong in the notes

- A_all_modes_tail.md §2 says the ε are "times the line's scale 1.08"; `mode_tail.py` does not apply it (F7). Diff:

```diff
--- a/solver/inner_conv/mode_tail.py
+++ b/solver/inner_conv/mode_tail.py
@@ -239,14 +239,15 @@
         ehh2 = float((F1 * F2).sum() * h)
-        eth = math.exp(-af * (J + 1) + I1); eht = math.exp(-B * (J + 1) + I2); ett = eth
+        sc = math.exp(0.1 * math.pi / om)                      # Re lambda = -0.1 put on the unit circle
+        eth = sc * math.exp(-af * (J + 1) + I1); eht = sc * math.exp(-B * (J + 1) + I2); ett = eth
         I0J = np.cumsum(mu0J[J]) * h; I0rev = (np.cumsum(mu0J[J][::-1]) * h)[::-1]
@@
-            ehh = ehh2 + ed; comb = ehh + eht * eth / (1 - ett) if ett < 1 else float("inf")
+            ehh = sc * (ehh2 + ed); comb = ehh + eht * eth / (1 - ett) if ett < 1 else float("inf")
```

  The effect is a factor 1.078 on ε_hh and 1.16 on the product term: not enough to change any verdict.
- §1 H2 ("only the ρ-norm radius 2e-15 of A_all.md §6 (solution 1) supports it") is out of date: the second solution has
  its own radii, 1.37e-20 at 1/36 and 5.31e-23 at 1/48 (A_all_second_nk.md §8).
- §7 table, "ε_hh² is 17 times ε_th at every J", and the J = 112, N = 101 entry 2.8e-9 reproduce. Its remark "the bound
  loses the difference over J" is right but E_hh is the loosest block (6e5 to 4e6), not E_th (4e3 to 2e5).
- `mode_tail.py` defines `remainder` (the powers beyond JE = 800) and never calls it; the docstring says REM.
- The 1/48 file `centre48_ns.json` is not the polished centre of A_all_second_nk.md §8: it is noisy at 1e-19 beyond power
  50 (its sums differ from the 1/36 centre's by up to 1.6e7 relative at j = 90). Read H2 numbers from the 1/36 centre.

## Text changes (not made)

1. A_all_modes_tail.md, Verdict: replace "first passes at J = 112, N = 101 (2.8e-9 …)" by: for solution 2 the margin is
   2.3e-11 (5.5e-11 at most), (★) is 6.3e-11 at J = 124 and 3.5e-11 at J = 126 (N = 121), the stored centre allows no
   larger head, so the count of solution 2 is not shown; the 120 times is at J = 112.
2. §1 H2: replace κ = 1e-4 by the certificate radius, 1.37e-20 per power at 1/36 (relative 1e-4 only to power 97). H3:
   Q = 0.70 is not provable; the contraction at ρ′ = 1/28.8 proves 0.80 (review §4).
3. §2: delete "the value 2e-8 used here is assumed" and give 2.3e-11 (weighted norm, J = 80, N = 60) and 5.5e-11 (stability
   radius); add the oblique term and the pair (F4, F6).
4. A_all_modes_second.md §7 item 1 and its second-solution section: the pointer to "113 powers and 101 harmonics" should
   read "not shown with 130 stored powers".

## Proposed findings row (numerical evidence)

F1018, 2026-12-25: "Review of the tail bound of the modes' monodromy at D = infinity (proof/A_all_modes_tail_review.md):
for the second solution the change of the monodromy the count tolerates is 2.3e-11 (weighted norm; 5.5e-11 at most), not
the assumed 2e-8, so (*) at J 112, N 101 (2.8e-9) is 120 times over and no head the 130 stored powers allow passes (J 126:
3.5e-11). H3 is provable only at 0.80, not 0.70. The tail's constants and the lemmas are right." status *numerical
evidence*.

## Proposed issue comment (#361)

> Review of the tail bound (proof/A_all_modes_tail.md, P13), branch `wip/i361-modes-tail-review`. **The claim does not
> stand for solution 2**, though the lemmas and constants do. (1) The margin: the quotient of the head's monodromy
> (J = 80, |ν| ≤ 60) tolerates a change of 2.3e-11 in the weighted norm, 5.5e-11 at most by any norm, not the assumed
> 2e-8. (★) at J = 112, N = 101 is 2.8e-9, 120 times over; the stored 130 powers allow J = 126 at most, with (★) =
> 3.5e-11. (2) H3 at Q = 0.70 is not provable: a contraction at a larger weight closes to a decay of 0.80, and then the
> weights e^(0.3 j) diverge (a_f ≤ 0.22, (★) = 9e-6 at J = 112). (3) H2 holds to power 97 (1/36 certificate) and 63 (1/48),
> but replacing it by the certificate's radius lowers (★) to 1.5e-9. A second implementation (own C(θ), own log norm,
> the J = 120 monodromy against the heads) agrees with the note's constants and measured blocks; |E_hh| is 6e5 to 4e6
> below its bound. Needed to go on: a centre with about 175 powers (my extrapolation, for H3 at 0.80) and a head near J = 128 in about
> 128-bit arithmetic, or a sharper bound for E_hh and a proof for the pair of modes. Details, the controls and 10 findings
> are in the review note.
