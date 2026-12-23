# REPORT (#366): Theorem B(1) at one harmonic with a larger u*

Written 2026-12-23 11:16 UTC (start 07:35 UTC, `start.txt`; cap 12:35). Branch `wip/i366-ustar` in `~/w366x`, base 3cf955eba. Patches in `~/out366x/patches/`.
Note: `proof/B1_ustar.md` (verdict first, table of step 1). Raw output: `~/out366x/` (to be copied to `I366-ustar-sprite/` of the raw-data repository).

## Verdict

**The chain closes at a much larger u*, conditional on (M) below. Lowest thresholds found (n₀ and C₇ of Theorem B(1), M = 1, python-flint, conditional as below):**

| chain | u* | r_p | n₀ | C₇ | G5 of J1_lemma |
|---|---|---|---|---|---|
| 17.6 (record; the review) | 0.00919681 | 0.141 | e^79.55 (e^79.40) | e^58.281 (e^58.103) | as written |
| D (largest u* that B8's full mode covers: no Lemma C, no (M)) | 0.00929296 | 0.139 | **e^78.5** (B7: 78.10) | **e^56.833** | as written |
| A (step 2, notes as written) | 0.01050625 | 0.139 | **e^73.0** | **e^50.853** | as written |
| B (step 2, u* = 0.01199025 ≈ 0.0120) | 0.01199025 | 0.139 | **e^67.10** | **e^45.819** | split at s₀ |
| C (past the list) | 0.012996 | 0.139 | e^65 (B7 alone: 64.80) | e^43.477 | split at s₀ |

What stops u* (the three caps of 17.4), and what lifts them:
1. **Lemma S's discs.** B5(1)'s constants are used by F′ as pointwise bounds at points of the path, so the supremum over cells that cover the path suffices (Claim 1, by hand).
   `b1_ustar_table.py consts` builds the cells, tests each in D in ball arithmetic and runs `b5_bounds.run` unchanged. The path's R_Φ at u* = 0.0092 is 55.9, the sector's 110.6.
2. **LC and J in full mode, B8's full mode.** J1 needs the arc mode only (`b8m3_lc_arc_M1_L45.json`, n ≥ e^45). B8's full mode closes to Z_B = 0.0093 only (0.00935: no
   closure; 0.0094: relative change 0.29 after 120 iterations; from 0.0095 "c lower bound"). F′ does not need it beyond its start: **Lemma C** (continuation, by hand) gives analyticity of
   Y⁺ along γ′ from the bound itself.
3. **(H8)(ii).** The reference 200 is a **choice**: B5(1) and `b5_jump.py` take any δ by superposition. δ_Φ at ρ_max = 0.0092 is 187 (L₀ = 73.89), 209 (73), 318 (70), 516 (67), 733 (65), 878 (64).
   The limit is B8's own bootstrap (closes down to L₀ = 64 at ρ_max = 0.0092 when `--kappa1` is given).
Two costs remain. **r_p** (a free choice below 0.143): R_Φ of the path cells is 278, 85, 55, 51 at r_p = 0.142 … 0.139 (u* = 0.0105), and the flow sum is proportional to it: 37 991 against 8 978.
**J1's G5 as written** uses the largest amplitude of the gap over z₁: J1 closes only from ln n = 61, 63.5, 68, 72.5, 76.5, 83.5 at u* = 0.0092 … 0.0120; split at s₀ (new, §2 of the note)
from 55.5 to 57.5. Nothing else fails before lemma S's domain ends on the real axis (r_p²/√2 = 0.01366); (M) is the one open item.

**Conditional on:** Braaksma's theorem; Claim 1 (all chains), Lemma C (A, B, C) and the G5 split (B, C), all by hand and unreviewed; D needs nothing else than Claim 1 and J1_lemma §8; **(M)** (A, B, C), which I did not prove: F′ continues Y⁺ along γ′ and J1's H2 along the real segment, and the two must end at one value Y⁺(u*), which needs Y⁺ analytic on the region R between them (B8's full mode gave this for u* ≤ 0.0093; a Groenwall bound along rays in R fails because |z^Λ| costs e^{9.3} in the mixing terms, so it needs an F′-type exact flow for a family of paths); J1_lemma §8's stated-not-enclosed inputs (|C|, |C⁻¹| ≤ 1.001, the harmonic count).
Double precision only, as controls and not inputs: `b5_flow_review.py` (true flow) and `n0_inner.py` (εZ¹ of H2).
Forecasts (`forecast.md`): ln n₀ at r_p = 0.142 78.1, 76.0, 73.9, 72.2, 69.4 against 77.65, 75.45, 73.60, 72.00, 69.35; at best r_p 72.3, 67.5 against 72.15, 67.10 (all high by ≤ 0.55); flow sums too high by up to 1.4×;
B8's full mode "fails near 0.0100 to 0.0105": failed at 0.0094; J1 H2 and r_tot "close to 0.012": only with G5 split.

## Commits (`git log 3cf955eba..HEAD`)

724bb9ba proof: B1_ustar, Theorem B(1) at a larger u* (#366)
b97d5b7b proof: records of the chains A, B, C, D of B1_ustar (#366)
62937fdf b1_ustar_table: path cells, J1 closing, B7 scan, table; chain script
6e985a92 b5_path_review: take u*, r_p, kappa, c and the records as options

`git format-patch 3cf955eba..HEAD -o ~/out366x/patches/` was run after the last commit (4 patches).

## Commands (exit code, decisive line; all from `solver/proof`, `nice -n 10`, venv python)

| command | exit | decisive line |
|---|---|---|
| `b8m_scan.py 4 L0 --d0=1e7 --rA=2e-6 --rW=2e-6 --kappa1=… --log=…` at Z_B = 0.0093, 0.00935, 0.0094, 0.0095…0.0105 (L₀ 73.89, 79) | 0 | closes: 0.0093 only (`"closes": 1.5`); 0.0094 `None`, ≥ 0.0095 `fail: c lower bound` |
| same, L₀ = 73, 72.5, 70, 69, 68, 67, 65, 64, 60, 58 at ρ_max 0.0092, 0.0089, 0.0085, 0.0080 | 0 | `"closes": 1.1` every time |
| `b1_ustar_table.py h8 --dref=1,3000,10,20 4 L0 --log=… --kappa1=…` (same grid) | 0 | `P(h) < h: True`; δ_Φ = 209 … 878 |
| `b1_ustar_table.py geom --rp=… --margin=0.985` | 0 | c = .0133, .0407, .0668, .0917, .1382 (r_p = 0.142), … |
| `b1_ustar_table.py consts` at 6 u* × r_p 0.136 … 0.142 | 0 | R_Φ 48 to 4846 (table in the note §4) |
| `b5_labelflow.py --ustar=U --rp=…` (5 + 3 chains) | 0 | check (a), (b), (c): PASS |
| `b5_path_review.py label`/`flow` (rows, chains A, B, C, with `--rvlabel --rvflow --rvT`) | 0 | D, A, B, C: x ≥ review's true flow, min ratio 1.78, 1.25, 1.16, 1.14; |T| to 7×10⁻⁴ |
| `b5_jump.py --cont` (K_f and box) | 0 | `all checks: PASS`; C_E = e^66.4462 (D), e^60.4203, e^55.3418, e^52.9786 |
| `b1_ustar_table.py b7 --lnmin=55` | 0 | n₀ = e^78.10 (D, L₀ 78.5), e^72.15 (A), e^67.10 (B), e^64.80 (C) |
| `b1_ustar_table.py j1`, `jscan` | 0 / 1 | split closes (r_tot .494 at A's 73, .616 at B's 67, .708 at C's 65); as written: A closes at 73 (.857), B and C exit 1 (r_tot inf) |
| controls in `b1_ustar_chain.sh` (exit 1 = caught), D, A, B, C | 1 | domain below, ray out, consts out, label and flow dropP and sign (ε_flow .117, .130, .145, .155; \|T\| off by .196, .213, .232, .244), j1 xgap and xb5; `b7 --mutate=JD` 0 (its convention); by hand: `h8 --dref=1,100,10,20` at L₀ = 67 1 |
| the default path again: `label`, `flow`, `flow --box` with their chains, `reviewT`, `series`, `planted`, `domain` | 0 | the six stored `b5_path_review_*` records and `_rvT` equal except `sec`; `--mutate=dropP\|sign` of label and flow exit 1 |
| `bash b1_ustar_chain.sh OUT …` for D, A, B, C (their records are the committed ones); B again with a relative OUT | 0 | ift: n₀ e^72.15, e^67.10, e^64.80; every control caught; B's hand-run records differ in the 5th digit (Σ 22 329.4 against 22 332.8: cells through la.py); the relative-path rerun of B equals the committed B except times |

## Not done

- A chain at u* beyond 0.013 (D ends at 0.01366 with r_p = 0.139; 0.01386 with 0.140): the flow sum doubles per 0.001, ln n₀ flattens near e^64.
- κ ≠ 0.3 was costed (flow sum) but B8 and the starts were not redone; r_p above 0.142 and k (lemma S's order) untouched; the controls of the new commands are those of `b1_ustar_chain.sh` (no test of `consts --real` against a planted cell).
- A second implementation of the J1 closing (`j1_close.py` is a single implementation; the split and Lemma C have no code beyond the closing arithmetic).
- (M), the single value of Y⁺(u*) from γ′ and from the real segment (above): not proved, not computed. This is the one gap that the old full-mode B8 closed by itself and the new route does not.
- No review of Claim 1, Lemma C or the G5 split by a person; no Lean.

## Wrong or loose in the notes (not edited)

1. `b8m_h8.py` commands of the zb records (b5_labelflow.py header, B_chain 16.4) omit `--kappa1`: the bootstrap is re-verified at κ₁ = 0.6, not Z_B. With it the 0.0092 record still passes (P(S) = 2.870×10⁸ < 2.901×10⁸), δ unchanged.
2. `b7_ift.py` scans from ln n = 74.00 only (literal): any n₀ below shows as 74.00. `j1_h2.py` divides by 0.0092 in its cross-check and reads a raw-repository file.
3. J1_lemma §4's G5 uses the gap's amplitude for the whole of [z₁, u*] (see above); B_chain 17.6's sector R_Φ is 2× the path's even at 0.0092 (stored n₀ = e^79.55 not tight; path constants alone give e^78.80).
4. B_chain 17.1 "ε_L no longer limits u*": right, but B7 uses the Groenwall ε_L only in |DR| ≤ ε_L/r (16.4's "u* ≤ 0.0115" is the old use; ‖V‖‖V⁻¹‖ε_G = 1.04 at 0.012 is harmless).
5. First run of `b5_path_review.py label --mutate=sign` at a non-default u* exited 0 (ε_flow = inf passed `inf ≤ inf`): fixed here; the record of the miss is in `b1_ustar_controls.json`.

## Proposed changes (not made)

- B_chain 17.1/17.6, README, PROOF.md, C_selection.md, B3_scope.md, FINDINGS.md F859, check_numbers.py, data/float64_audit.csv (the list of 17.5): quote the new n₀ only after review of Claim 1, Lemma C and the G5 split.
- B_chain 17.3: Lemma C after Theorem F′ (the (c) hypothesis becomes "(H8)(i) at the start"); 17.6: "constants over the path's cells" in place of the sector; 17.4: the (H8)(ii) 200 is a choice.
- J1_lemma §4/§6: G5 split at s₀; §8: say that H2's pad is a choice (4×10⁻¹¹ needs 10⁻⁹ at u* = 0.013, L₀ = 65).
- b5_labelflow.py header and B_chain 16.4: add `--kappa1` to the `b8m_h8.py` commands. b7_ift.py: option for the lower end of its scan.
- `check_numbers.py`: a check for `b1_ustar_table.json` (n₀, C₇ of A, B, C) once the numbers are quoted.

## Proposed findings row

F-: Theorem B(1), M = 1: n₀ = e^67.10, |p_n − p*| ≤ e^45.819/n at u* = 0.01199025 (r_p = 0.139; before e^79.55 at 0.00919681). *Conditional* on Braaksma, on three unreviewed hand proofs (constants over the path's cells, a continuation lemma for (H8)(i), J1's G5 split) and on (M), one value of Y⁺(u*) from the path and the real segment, unproved. With G5 as written: e^73.0 at u* = 0.01050625.

## Proposed issue comment

Step 1 (table in `proof/B1_ustar.md`): with B5(1)'s constants read on cells that cover the path (Claim 1), r_p = 0.139 instead of 0.141, and a continuation lemma (C) in place of B8's full mode (which closes only to Z_B = 0.0093), no hypothesis of the chain fails up to u* = 0.0130; the reference 200 of (H8)(ii) is a choice, not a limit. Step 2 (ball arithmetic, `b5_path_review.py`, checked against the review's numerical flow, every control exit 1): u* = 0.00929296: n₀ = e^78.5 (B7 78.10), C₇ = e^56.833, needing only Claim 1; u* = 0.01050625: e^73.0, e^50.853 (J1's G5 as written); u* = 0.01199025: e^67.10, e^45.819 (G5 split at s₀); u* = 0.012996: e^65, e^43.477. Before: e^79.55, e^58.281. The last three are conditional on Lemma C, on (M) (the values of Y⁺(u*) along γ′ and along the real segment agree: not proved), and for the last two on the G5 split. Step 3: r_p matters most (flow sum ÷4 to ÷10), then c as small as D allows; κ = 0.2 would give −0.3 in ln n₀. Branch `wip/i366-ustar`.
