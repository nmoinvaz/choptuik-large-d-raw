# Report: #361, independent review of Lemma Z for every order (10.20)

Branch `wip/i361-zreview` in `~/w361q` (from c91af6f88), patches in `~/out361q/patches/`. Started 12:22 UTC (`start.txt`). Raw folder proposed:
`I361-sprite-review/` (`~/out361q/`: `tab/` tables, `runs/` final logs, `cmds.log`, `lemma_*.log`, `direct_*.log`, `env_*.log`).

## Verdict

10.20 holds as written, for the model of 10.10.4, H1 and Crude's levels. I found no error in items 1 to 6 and no counterexample to any number. One step it
inherits from 10.19.1 is false as written (smallest example below), and nothing I ran violates the bound that step serves.

- **B2' (Part 1).** From 10.16 and 10.19: n >= 2 tails of orders m_i >= 101, M = sum m_i = nu - s; the largest is >= M/n, so w <= n^2 w_M; n places;
  the others <= W each; so sum_comp prod w <= n^3 W^(n-1) w_M, with w_M = w_nu (nu/M)^2. The exact part enters as rho^-s agg_s, and sum_s agg_s f(s) <= max_s f * sum_s agg_s,
  so the maximum over s is needed (<= 1.0000 for odd nu <= 6000, M >= 202; the note says <= 4), not a sum. Item 5 is right. No tail below 101 occurs.
  `--weights`: worst sum/(n^3 W^(n-1) w_M) = 0.333, 0.173, 0.108, 0.075, 0.055 (n = 2..6); the old B2/D' on l = ceil(1.81 nu) - 1 grows like nu^2.
  B2'/D' = 1.59e-24 (553), 1.53e-24 (1437, 1501), 1.52e-24 (3001), 1.51e-24 (1e4+1), 1.50e-24 (1e5+1): flat, below 3.866e-24 (the note, 2.4 to 2.6 above mine).
- **B1 (Part 2).** My direct B1/D' (whole recursion, no kernels) 0.19986 at (1501, 2714..2716), 0.098987 at (3001, 5429..5431, N0 = 21): the note's numbers. Refined
  (kernels) 0.27713, 0.27711, 0.27708 and 0.13710: the note's. Closed bound at nu = 1437: 0.29057 (note 0.2906).
- **Envelope (Part 3).** Convexity, convolution lemma (m >= 2N + 1) and recursion lemma hold by hand. My own lemma code gives constants from [500, 1002] that hold on
  (1002, 5980) for N0 = 21 and 41 (worst derived ratio 0.306 and 0.160, Sa 0.983) and N0 = 99 (0.33). A planted sequence on the envelope gives 1.0000.
- **Monotone (Part 4).** Every factor of B1 and B2' is nonincreasing in nu along 1.81(nu - 2) <= l < 1.81 nu (reasons in the write-up); my closed bound is nonincreasing on 1289
  odd nu in [1437, 1e6 + 1]; no sampled (nu, l) in the band exceeds 0.2906; at fixed l the direct B1/D' and B2'/D' fall in nu. The join at nu = 1435, l = 2598 is exact.
- **The step that is false as written (10.19.1, inherited by 10.20).** "A cut tail U_m t_l' is below the slot C q^(m/2) w_m u~ (kappa0 e^g m^2)^l'/l'! for L0(m) <= l' < L0(nu)."
  It is below the slot of order nu (`--cut_slots`: cut/slot_nu = 10^-432 at l' = L0(101) = 183 to 10^-2113 at 2600, nu = 1437), which is what `(l'+1)|a_l'| <= kappa0 nu^2` proves, and
  that serves B1. It is not below the slot of order m, which the multinomial identity of two or more tails (sum m_i^2 <= nu^2, no 2^l) needs: **smallest example m = 101,
  l' = 251** (L0(m) = 183; cut/slot_m = 10^-9.7 at 183, 10^+51.8 at 366, 10^+3883 at 2600; first l' is 251, 258, 418, 580, 902, 1063 for m = 101, 103, 151, 201, 301, 351). With the
  slot of order nu for the cut tail, a group has sum a_i = nu^2 + m_u^2 up to 2 nu^2 and 2^L returns (`--mutate=cut`: ln +694 at L = 1001). The group statement the step serves
  (a group with cut tails is below the group slot with nu^2) holds numerically: `--cut_groups` (pairs on a grid, triples on a coarse grid, every L < L0(nu), nu = 553 and 1437):
  max ln(group/slot) = -0.39, -0.14 (pairs) and -0.98, -0.97 (triples) for L >= 1, and the order-resolved runs with the cut (`--direct_cut`, nu = 205, 303, 409, 553) never exceed B2.
  So the conclusion is not refuted; the step needs a lemma (Lemma C on the cut tails, or cut/slot_nu = 10^-432 and falling beating k^L) that I did not prove, for every nu and n.

Status words as the note's. My B-values are midpoints, not enclosures.

## Commits

- bb8bc48d proof: lemmaZ_review, independent review of Lemma Z for every order
- 7146b57a route3_lemmaz_rev: second implementation of Lemma Z for every order (also: `check_la_sites.py` one exemption line; `SOFTWARE.md` folder count from `make_doc_index.py write`)

Patches: `~/out361q/patches/0001-*.patch`, `0002-*.patch` (`git format-patch c91af6f88..HEAD`). Earlier work commits were squashed into these two.

## Commands (from `solver/proof`, `nice -n 10`; logs in `~/out361q/`)

| command | exit | decisive line |
|---|---|---|
| `--rebuild 99 2910 crude351.pkl t99_2910.pkl --crude53` (background) | not captured; file complete | 596 s; `cmp` with exf99_2910.pkl: identical bytes |
| `--rebuild 21 6000 ...`, `--rebuild 41 6000 ...` (background) | not captured; files complete | 21: identical bytes with exf21_6000.pkl |
| `--rebuild 21 120 crude351.pkl` (without `--crude53`) | 0 | differs from the author's table by 2.7e-16 at order 13 (53-bit levels, upward) |
| `--cmp_table t99_2910.pkl exf99_2910.pkl`, `t21_6000.pkl exf21_6000.pkl` | 0, 0 | worst relative difference 0 |
| `--check_series exf99_2910.pkl`; `--mutate=lapse` | 0; 1 | overlap True; midpoints 1.3e+01 apart |
| `--weights`; `--mutate=order`; `--mutate=weight` | 0; 1; 1 | 0.333 ... 0.055; double loop 1.0 off; 9.9e-3 off |
| `--lemma t99_2910.pkl 553,1437,1501 99` | 0 | B1 direct 0.199861 (1501, 2714), refined 0.277127; B2' 1.53e-24 |
| `--lemma t21_6000.pkl 3001 21` | 0 | direct 0.098987, refined 0.137098 |
| `--lemma t99_2910.pkl 3001,10001,100001 99` | 0 | refined 0.137107, 0.0408364, 0.00407235; B2' 1.52e-24, 1.51e-24, 1.50e-24 |
| `--lemma ... 1501 99 --mutate=lapse` | 1 | reference values off |
| `--direct exf99_2910.pkl 303 24` | 0 | composition sum = run to 3e-155; direct/weighted <= 0.035 (n = 2), 3e-5 (n = 3) |
| `--direct ... 405 30` | 0 | n up to 4; composition sum = run |
| `--direct t21_6000.pkl 203 8 21` | 0 | n up to 8: <= 0.047 |
| `--direct_l0 exf99_2910.pkl 303,405,505,705,1001` | 0 | n = 2 at l = 0: 0.035, 0.044, 0.047, 0.048, 0.048; n = 3: 0.043 at 1001 |
| `--direct ... --mutate=order`, `--mutate=weight` | 1, 1 | classes 8.8e-2, 6.4e-4 off; composition sum 4.8e-2 off |
| `--env t99_2910.pkl 99`, `t21_6000.pkl 21`, `t41_6000.pkl 41` | 0 each | worst derived ratio 0.33, 0.31, 0.16; contractions 2.06e-5, 0.0203 |
| `--env t21_6000.pkl 21 --mutate=env` | 1 | planted lemma 68.9; R 1.61, Sa 48, kSL 732 |
| `--monotone t99_2910.pkl` | 0 | closed bound 0.29057, nonincreasing on 1289 nu; join 1435 / 2598 |
| `--cut_slots t99_2910.pkl crude351.pkl` | 0 | first l' = 251 (m = 101) ... 1063 (m = 351) |
| `--direct_cut ... 205 372` | 0 | direct/B2 <= 3.5e-4 at l = 0, <= 1e-21 beyond l = 50 |
| `--direct_cut ... 303 549` | 0 | n = 1..3, no EXCEEDS; direct/B2 0.0593 (n = 1, l = 0), 0.0024 (n = 2, l = 0), 7.3e-6 (n = 3, l = 0); n >= 2 <= 1e-103 past l = 366 |
| `--direct_cut ... 409 741` | 0 | n = 1..4, no EXCEEDS; 1.7e-3 (n = 2, l = 0), <= 6e-17 past l = 50 |
| `--direct_cut ... 553 1001` | CUT553 | |
| `--all T99 T21 T41 A99 A21 CRUDE` (final) | 0 | 14 steps PASS (weights, series, tables, B1/B2' at 553, 1437, 1501 and 3001, direct 303, cut 205, cut slots, cut groups, envelope x3, monotone); 7 min |
| `--all ... --mutate=order` | 1 | FAIL: weights, direct composition run |
| `--all ... --mutate=weight` | 1 | FAIL: weights, direct composition run |
| `--all ... --mutate=lapse` | 1 | FAIL: series against loops, B1/B2' at 553..1501, B1/B2' at 3001 |
| `--all ... --mutate=cut` | 1 | FAIL: pairs with cut tails against the group slot (order-nu slot for a cut tail: ln +694 at L = 1001) |
| `--cut_groups t99_2910.pkl crude351.pkl 553`, `1437` | 0, 0 | pairs: max ln(group/slot) = -0.39, -0.14 (L >= 1); triples -0.98, -0.97; 5 s, 2 min |
| `wrap_prose.py --since c91af6f88`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_la_sites.py`, `check_csv_makers.py` | 0 each | `make_doc_index.py write` changed SOFTWARE.md's folder count; check_la_sites.py needed one exemption line for the new file |

Forecasts and scores: `~/out361q/forecast.md`.

## Not done

- H1, Lemma U and Crude's levels (read, not reviewed); the model of 10.10.4 and the aggregation of 10.16.1 (shared by both codes); arb enclosures (my B-values are midpoints).
- The order-resolved run with the cut reaches nu = 553 (l < 1001); it does not reach l near 1.81 nu for nu >= 1437, where only the aggregated bound is available.
- No proof of the group bound with cut tails (the false step above); the j' > 1200 tail of B1 is checked by its ratio (0.2494) and 10^593 of room, not by an independent run.

## Anything wrong in the notes

1. 10.19.1 (inherited by 10.20.1 item 5, which reuses the unit world): the cut-tail sentence above.
2. 10.20.2, N0 = 21 out-of-sample: "constants from below 1003 only". `tk_envelope` takes H and Sb from the table maximum over the whole range
   (`T.put("H", K["H"], L - 1, HY/(Lmax+1))`) and Crude's level; only E ... bH come from [500, 1002].
3. `exact_fast` calls `load_crude` before `FM` sets ctx.prec = 200, so Crude's levels are 53-bit values (each 1e-16 above Crude's: sound). My table at 200 bits differs from the
   pickle by 3e-16; with `--crude53` it is the same bytes.
4. 10.20.1 item 5 constants are slack: "<= 4" is <= 1.0000, n^3 is about n, W = 49.003 (not 49.5), S_w = 5.797 against the exact one-tail sum 1.46.
5. 10.19's c = 1.81 sits 0.18% below sqrt(kappa0) = 1.8131 (kappa0 = 0.9 omega^2/4): B0's monotone-in-l step and the cut-slot check (l'+1)|a_l'| <= kappa0 nu^2 fail beyond it.
   The check at l = L0(nu) - 1 fails for 17 odd nu in [103, 221] and holds for every odd nu from 223 to 2e5 (float64); the note's polynomial 0.0112 nu^2 - 7.24 nu - 7.7 is negative at 553 (the arb check to 801 covers it).

## Proposed findings row

PROPOSED_ROW

## Proposed issue comment

PROPOSED_COMMENT
