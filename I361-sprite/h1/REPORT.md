# Report: #361, a crude bound on the tuned order's late level (hypothesis H1)

Started 2026-12-23 02:15 UTC (`start.txt`), report written 03:45 UTC. Branch `wip/i361-h1` in `~/w361m`, rebased on origin/main 40cc4247; patches in `~/out361m/patches/`.

## Verdict

H1 is **not proved for every ν**, and no ν-uniform crude bound is proved. What is new, all in the model of 10.10.4 and nothing else assumed:

- **An explicit crude bound** on sup_l |u_ν(l)|, u = x_ν/T¹, in every constant (10.17.2). It uses the backward form u_l = r_l(u_{l+1} + β_l) of the plain recursion and the known limit q_ν, so no E_k and no (E2) envelope enters; the near end and the
  de-mixing of 10.10.4's last paragraph become one closed-form constant Ψ_ν. It is certified in arb to ν = 251 and dominates the exact tables (gates, controls below).
- **The majorant table needs no H1 to ν = 251.** With the bound at L0 = 300 as the late level, the arb majorant table from x₁ alone is ≤ 0.0092288 per step for odd ν = 21 to 251 (the bar is 0.0373; the levels are ≤ 1.1×10⁻⁴ of X_ν(0)). So
  |f_ν| ≤ ½X_ν(0) is proved for every odd ν ≤ 251. Above 251 H1 and the template of 10.15 and 10.16 stay conditional.
- **Exact tables** of the tuned orders to ν = 151, in 526 s, by the model itself (no PDE fit): they equal the dump (K = 17) to 5×10⁻²¹; H1 holds on them with slack Ymax/|u| ≥ 93 (L0 = 25) and ≥ 204 (L0 = 100).
- **The inequality that fails** is X^bd_ν(L0) ≤ Ymax_ν(L0): at L0 = 25 first at ν = 25 (7.7×), at L0 = 100 first at ν = 99 (4.1×), at L0 = ν at every ν (6.9× to 91×). At L0 = ⌈1.5ν⌉ it closes for every odd ν from 7 to 99
  (0.90 at ν = 7, 2×10⁻²⁵ at 99). The bound grows ×2.82 to 2.92 per unit of ν (to 151), the truth ×0.18 to 0.146.
- **Why fixed L0 cannot work for every ν:** Ymax_ν(L0) ~ ν^{2L0}·0.0961^ν while |u_ν(L0)| ~ 0.0925^ν, so a proof at fixed L0 needs a rate in (0.0925, 0.0961). Past l ≈ νω/2 the amplification 1/|ρ_{L0}| saturates at e^{πνω/2}, so with L0 ≥ 1.5ν Ymax is about 39^ν
  against the bound's 2.9^ν. L0 has to grow with ν. Lemma Z does not survive that as written (3 places, 10.17.3).

Status words used in 10.17: exact tables *numerical evidence* (an extrapolation, not a theorem); the bound *proved* by hand and *certified* in arb, *conditional* on the model and on 10.10.2's sups.

## Branch

```
748117fe notes: 10.17, H1 on exact tables and a crude induction (#361)
c0ba7776 route3_super: tuned tables to nu = 151 and a crude bound on u_nu
```

Files: `solver/proof/route3_super.py` (modes `--exact_check`, `--exact`, `--exact_cmp`, `--crude_consts`, `--crude_check`, `--crude`, `--l0window`, `--table_crude`), `solver/proof/data/route3_h1_exact.csv` and
`route3_h1_crude.csv` (makers named in the script's docstring; `check_csv_makers.py` passes), `notes/P6_route3.md` 10.17 (80 lines). No edit to `check_la_sites.py` was needed (it passes). The branch was squashed from 9 working commits; patches were written after each of them.

## Commands (from `solver/proof`, `nice -n 10`, logs `final_*.log` in `~/out361m/`; to go to folder `I361-sprite/h1/` of the raw-data repository)

| command | exit | decisive line |
|---|---|---|
| `--exact_check F17.json 340 700 17` | 0 | x_{ν,0} model − dump, relative: 1.09×10⁻²¹ (ν = 3) to 5.12×10⁻²¹ (17) |
| same with `--mutate=ex_notune` / `ex_plainfit` | 1 / 1 | c = 0: relative difference 1; plain series in 1/J: 6.9×10⁻⁴ at ν = 3 |
| `--peak F17.json`, `--h1scan F17.json 99 25 50 100` | 0, 0 | 10.15.3's numbers reproduced: Ymax/X_b 10 (3), 6.91×10⁸ (9), 2.16×10¹⁵ (17), 1.15×10²³ (41) |
| `--exact 420 2200 151 data/route3_h1_exact.csv 10 20` | 0 | 526 s; spread of the fit 3×10⁻³⁴ (ν = 3), ≤ 10⁻⁸⁴ from 21; backward check at l = 0: 2×10⁻⁷ (3), ≤ 2×10⁻²⁰ from 9 |
| `--exact 600 2600 151 exactB3.csv 14 22`, then `--exact_cmp` | 0, 0 | 796 s; every column equal to double precision, ν ≤ 151 (the first `--exact_cmp` in `final_exit_codes.txt` exit 1 ran before this file existed) |
| `--exact_cmp … --mutate=cmp_perturb` | 1 | a planted 10⁻⁹ in one column found (ν = 133) |
| `--crude_consts` | 0 | the constants of 10.10.2; Ψ = 83.407, 372.74, 1775.4 at ν = 5, 21, 99 |
| `--crude_check 340 700 61` | 0 | worst actual/bound: B8 0.57, B8s 0.25, \|u(l)\| ≤ X(l) 0.26, ζ_j ≤ ZB_j 0.87, j²ζ_j ≤ C₂ 0.033, (E1) 0.0025, Λ 8.3×10⁻⁴, Ψ 0.56; two equalities at ν = 3 (\|g₁\| = γ, \|q\| = Q); identities 5×10⁻⁶² and 3×10⁻¹⁹² |
| `--crude_check 340 700 31 --mutate=` `crude_notune` / `crude_gam` / `crude_t1` / `crude_lam` | 1 each | 7.66 at ZB₀ / 10 gates (1.2×10⁵ at \|g₁\| ≤ γ) / 1.89 at ZB₄ / 2.62 at Λ (ν = 5) |
| `--crude 151 data/route3_h1_exact.csv data/route3_h1_crude.csv` | 0 | first ν with X^bd > Ymax: 3 (L0 = ν), 25 (L0 = 25), 99 (L0 = 100); bound ≥ exact by 24.9, 6.41, 4.56 (min) at L0 = 25, 100, ν |
| `--l0window 99 3,5,…,99 1.5` | 0 | L0 = ⌈1.5ν⌉: ratio ≤ 1 for ν ≥ 7 (17.7 at 3, 3.4 at 5; 0.90 at 7; 2.1×10⁻²⁵ at 99) |
| `--table_crude 99 148 41` | 0 | 0.0092281 per step (ν = 21 to 99), level share ≤ 2.1×10⁻⁴, X_ν(l)/\|x_{ν,l}\| ≥ 1.076 (ν ≤ 41) |
| `--table_crude 151 240 0` | 0 | 0.0092286, share ≤ 1.35×10⁻⁴ |
| `--table_crude 251 300 0` | 0 | 0.0092288 (ν = 21), share ≤ 1.13×10⁻⁴; X_251(0) = 4.31×10⁻²⁵⁵ |
| `--table_crude 21 60 21 --mutate=tc_nolevel` | 1 | level 0: X_ν(l) < \|x\| at ν = 5 (0.24) and 9 (0.99) |
| `wrap_prose.py --since origin/main`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_csv_makers.py`, `check_la_sites.py` (solver/proof) | 0 each | `0 of 158 files gained prose lines`; `0 lines listed`; `0 broken`; `check: pass`; `229 named by a script`; `0 left` |
| `check_numbers.py --selftest` | 0 | run in the background, about 4 min (a 115 s attempt timed out) |

The literal control "T^ν replaced by T¹" (weights |ρ_j/ρ_l| → 1) is conservative and exits 0, so it is not a control; the one that fires is `crude_t1` (β over T^ν where T¹ belongs). `crude_lam` (Λ/1000) first exited 0 (the 30× slack of C₂ absorbs it); it fires on the gate j²|rest| ≤ Λ, added after that run (2.62 at ν = 5, j ≤ 149).

## Forecast scored (`forecast.md`)

Tables to ν = 41 to 61 in an hour: got 151 in 9 min (the cost is ν², nothing limits it). Law C r^ν with r ≈ 0.55: wrong, the local rate falls 0.32 → 0.146 (r_t + c/√ν, c = 0.51 to 0.66). Bound closes for every ν: 10%, did not. Dominates at every ν computed: 70%, did.

## Not done

- A ν-uniform proof that X_ν, ε_ν, C₂(ν) of the crude induction grow like K^ν. The recursion is explicit and its rate is ×2.82 → 2.92 per unit (rising by 0.007 per 20 units of ν); nothing proves it stays below 39.
- Lemma Z at L0(ν) = ⌈1.5ν⌉, which needs (1) the counting step over l < L0, (2) fixed-degree polynomials in 1/ν, (3) a template shape u_l for every l, and a lower bound on X_ν(0) at the rate 0.0961.
- H1 and the template above ν = 251; `--table_crude` to 251 costs 10 min, to 501 would be about 2.5 h.
- Sharper bounds (pointwise envelopes instead of sup X_m, which lose 30 to 100 per step of 2 in ν; B9's Λ is 1200× loose on the tables).
- A second implementation of the bound. The gates compare it with the exact tables of `Model`, which share only ω, T¹ and the recursion of 10.10.1 with it.
- The exact tables are an extrapolation (*numerical evidence*): two runs with other length, points and precision agree to double precision, the dump agrees to 5×10⁻²¹, and the recursion run down from the top (no c) agrees, but there is no proof that θ_J is a series in 1/J.

## Anything wrong in the notes

1. The premise of the task (10.15.3, 10.16.3): "|u_ν(100)| ≤ 2.5^ν would do". True at ν = 99 only. Ymax(100) peaks near ν = 71 (3.8×10⁴³) and falls ×0.64 per unit at ν = 91 to 101, to 5×10³⁴ at ν = 121 (2.5^121 = 1.7×10⁴⁸). At a fixed L0 no crude exponential bound works for every ν.
2. 10.15.3: the peak of |u_ν| at l* ≈ ν/2 + 1.5 holds to ν ≈ 17. It is at 0.24ν beyond (10 at ν = 21, 16 at 41, 36 at 151).
3. 10.12 (c) and 10.7: the fit error of f as 5×10⁻²⁹. The model and the dump differ by 1×10⁻²¹ (ν = 3) to 5×10⁻²¹ (17), the model's own spread is 10⁻³⁴ and another run agrees to double precision. Either the dump's fit error is 10⁻²¹ or the model is not the physical series at that level. Not resolved.
4. 10.13.4 Lemma G1 (B_ν ≥ ((ν − 3)/8)B_{ν−2}, factorial growth) is a property of the E_k form with (E2). The backward form of 10.17 has no E_k, so G1 does not apply to it. "No absolute-value induction closes" holds for the sharp rate r_max only.
5. `--h1scan` still forms Π|a^ν_l| in float64: it overflows at L0 = 100 from ν ≈ 113 (Ymax = inf). The new `ymax_at` sums logs. `--h1scan` at N = 99 is unaffected.

## Proposed findings row (status word: *certified* for the bound, *numerical evidence* for the tables)

`F869 | #361 | The tuned tables of the model of 10.10.4 from x₁ to ν = 151 (numerical evidence; dump to 5e-21), H1 holds on them (slack ≥ 93). An explicit crude bound on sup|x_ν/T¹| (certified, model only) as late level gives the majorant table ≤ 0.0092288 per step to ν = 251: |f_ν| ≤ ½X_ν(0) there without H1. Open: ν > 251, ν-uniform bound.` (the row number is for t5 to set)

## Proposed issue comment

> #361, H1, branch `wip/i361-h1` (2 commits, notes 10.17). Verdict: H1 is not proved for every ν; a crude bound on sup|u_ν|, u = x_ν/T¹, is now explicit in every constant and certified in arb, and it removes H1 for ν ≤ 251.
> 1. Exact tables: the model rebuilds the tuned tables from x₁ alone to ν = 151 in 9 min; they match the dump to 5×10⁻²¹ (ν ≤ 17), H1 holds with slack ≥ 93 at L0 = 25 and ≥ 204 at 100 (CSV `route3_h1_exact.csv`). Peaks follow r_t + 0.6/√ν per unit, not C r^ν; they sit at l* ≈ 0.24ν.
> 2. Bound: the backward form u_l = r_l(u_{l+1} + β_l) with the known limit q_ν has no E_k and no (E2); the near end and de-mixing become one closed-form Ψ_ν. Gates against the exact tables pass (worst 0.87), four controls exit 1.
> 3. With the bound at L0 = 300 as the late level the arb majorant table is ≤ 0.0092288 per step for odd ν = 21 to 251, so |f_ν| ≤ ½X_ν(0) holds there with no H1.
> 4. First failing inequality: X^bd_ν(L0) ≤ Ymax_ν(L0) at fixed L0 (ν = 25 at L0 = 25, ν = 99 at L0 = 100): Ymax falls with ν at fixed L0, so H1 for all ν there needs a rate in (0.0925, 0.0961). L0 must grow with ν (⌈1.5ν⌉ closes for ν = 7 to 99); Lemma Z does not survive that as written (counting step, fixed-degree polynomials in 1/ν, the template shape).
> 5. Open: a ν-uniform growth bound for the induction (×2.9 per unit to 151), Lemma Z at L0(ν), H1 above 251, B9's Λ is 1200× loose.
