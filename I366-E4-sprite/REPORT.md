# REPORT: second reader of Theorem B(1)'s lowest chain E4, and what sets e^{63.65} (#366)

Branch `wip/i366-e4-review` (worktree `~/w366p`, from 2afa13e05). Started 2026-12-23 18:13 UTC, finished 2026-12-23 20:25 UTC. Write-up: `proof/B1_ustar_E4_review.md` (≤ 90 lines).

## Verdict

**Part 3. The statement "for every n ≥ e^{63.7} exactly one p_n in X satisfies the outer selection condition, and |p_n − p*| ≤ e^{42.35}/n" is
certified on chain C's terms** (python-flint balls, Braaksma assumed; conditional on Claim 1, Lemma C, the split of G5, J1's inputs: as for C).
No link fails. What E4 had that C did not: (M) was never run at E4 — I ran both programs, both close (G 24.81 / 30.45; ln(bound/ball) at e^{63.7}
−23.40 / −19.82); J1's inputs were not enclosed at E4 — `j1_inputs.py` does, exit 0 (|P|∞ ≤ A + 10⁻⁶ misses by 5×10⁻¹⁰, as at C). The full chain
rerun here (55 min, one core, `b1_ustar_chain.sh`, controls included) gives every record equal to the coordinator's to 10⁻¹²; B8's (H8) at
L₀ = 63.7 rerun too (equal). The thin link is lemma S's real edge: u*/edge 0.99514 (6.6×10⁻⁵ absolute), the cells' corners 0.99713; both
tested in ball arithmetic by the programs and recomputed by me. **The lowest threshold that holds for E4 as it stands is e^{63.7}**
(B7's degree test 63.627 → grid 63.65; L₀ = 63.7; H2's pad closes to 63.46; J1 from 61.5).

**Part 2.** ln n = 36.78 (1/2u*) + 3.14 + 0.39 + 11.52 (ln Σx_Φ) + 0.61 (ln κ_V) − 13.39 (ln ‖l̃‖₁) + 24.36 (−ln min|J_D|) + 0.21 = 63.627.
Σx_Φ = 101 041 is 98.9 % F′'s forcing R_Φ = 218.2 (R_C 0.03 %, T_F 0.09 %), and R_Φ is one supremum over the 120 path cells (38.7 at the start,
218 in the last cells), of which about 186 is lemma S's tube (η = 0: 32). Two true improvements, both carried out:
(a) R_Φ, R_C read per panel (the largest over the cells its polar box meets; Claim 1 uses them at points): Σx_Φ 65 534, B7 63.65 → 63.20;
(b) lemma S's ball ρ = 1.05F/(1 − lip(ρ)) instead of 4F/(1 − lip₀) (one line of `b5_bounds._lemma_S`; the code's own test F + lip ρ < ρ stays):
R_Φ 218 → 78.6, Σx_Φ 37 013, B7 62.65. Both: Σx_Φ 29 381, B7 62.40, C₇ = e^{41.109}. Forecasts were written before each run and scored
(`forecast.md`): (a) 40 000 ± 20 000 → 65 534; (b) 37 000 ± 5 000 → 37 013; both 20 000–30 000 → 29 381.
**E7** (E4's u*, r_p, r₁; L₀ = 62.5; (a) + (b); pad 10⁻⁸): every record passes, B7 62.40, C₇ = e^{41.112}, r_tot 0.862, (M) closes (−22.20 / −18.62),
my checker exit 0, all controls fire (dropP, sign: label and flow; xgap, xb5; `scale`; `cellswap` with `--audit`: exit 1; `b7 --mutate=JD` 0 by convention). It is one reader (me) and one code change (lemma S's ball): not to be quoted before a second reader.

## Commits (git format-patch 2afa13e05..HEAD → `~/out366p/patches/`)

```
f2dc5896 proof: B1_ustar_E4_review, a second reader of chain E4 and what sets its threshold
6d951811 b1_ustar_E4_levers.py: per-cell R_Phi in F', a tighter lemma S ball      (also: check_la_sites.py exemptions for both new scripts)
40224668 b1_ustar_E4_check.py: the second reader's own numbers for chain E4
```
The generated `SOFTWARE.md` row (file count of `solver/proof/`) is in the third commit. Raw files: `~/raw/I366-E4-sprite/` (2.5 MB, not committed there: the clone is behind origin and I cannot push).

## Commands (cwd `solver/proof`, `~/venv/bin/python`, nice 10; times from `date -u`)

| command | exit | decisive line |
|---|---|---|
| `PYTHON=… bash b1_ustar_chain.sh chain_e4 0.01359556 0.1166 0.00888 63.7 h8_E4.json 0.139 1,1000,10,20 1e-9` (18:15–19:10) | each as `done.txt` (controls 1) | `ift`: n₀ = e^63.65, C₇ = 2.4535e+18 = e^42.344; `j1_as_written` exit 1 as stated; `b7 --mutate=JD` 0 (its convention) |
| `cmp_chain.py` (my records vs `chains/e4` of `I366-Msecond-sprite`) | 0 | files with differences: 0 (relative 10⁻¹², times and paths skipped) |
| `b8m_scan.py 4 63.7 --kappa1=0.5416089157799798 …` and `b1_ustar_table.py h8 …` | 0, 0 | record equal to `h8.json` |
| `b1_ustar_M_second.py --chains=E4` (records of E4 copied to `b1_ustar_E4_*`, in a folder of symlinks) | 0 | G 24.81, ln n₁ 40.30, ln(bound/ball) −23.40 at e^{63.7}, 29 s |
| `b1_ustar_M_rev.py --chains=E4` | 0 | G 30.451, ln n₁ 43.88, −19.82, 4 s |
| `j1_inputs.py --chains=E4` | 0 | every stated value holds (|C−δ| 3.9×10⁻¹¹; |P|∞ ≤ A + 10⁻⁶ False, real box 2.542149048) |
| `b1_ustar_E4_check.py chain_e4 --M2 --Mr` | 0 | 20 checks ok; mutations `edge`, `jd`, `xphi`, `G`, `pad`: exit 1 each |
| `b1_ustar_E4_levers.py cells` (1 min) | 0 | 120 cells, R_Φ from 38.72 to 218.2 |
| `b1_ustar_E4_levers.py flow --local=0` (K_f), the control | 0 | 74 240.6098 + 26 800.3696: the chain's, bit for bit |
| `… flow --local=1` (K_f; box 1.01e-6, 1e-6) | 0, 0 | Σx_Φ 65 534.0; 65 666.8; review ratio 1.12 |
| `… flow --local=1 --mutate=scale` (R ÷ 1000) | 1 | 1 055, review ratio 0.97 < 1: caught |
| `… flow --local=1 --mutate=cellswap` (R reversed), review's check only | 0 | 19 707, ratio 1.12: **not caught** |
| `… --audit=1` at tolerance 0.05, real and swapped | 1, 1 | real 1.0745, swap 5.51: tolerance raised to 0.25 from these two runs; the final code at E7: real 0 (1.0405), swap 1 (1.97) |
| `b5_jump.py --cont`, `b1_ustar_table.py b7` on those flows (`run_b7.sh`) | 0 | base 63.65 / C₇ e^{42.344}; local 63.20 / e^{41.911}; tight 62.65 / e^{41.340}; both 62.40 / e^{41.109} |
| `b1_ustar_E4_levers.py consts --tight=1.05`, `cells --tight`, `flow --tight` (folder of symlinks) | 0 | R_Φ 78.57, lemma S contraction 0.93263, Σx_Φ 37 013 (global) / 29 381 (per cell); `--tight=0.5` consts: exit 1 (ok False) |
| split of Σx_Φ: `b5_path_review.py flow` with R_Φ, R_C or T_F ÷ 1000 | 1 (R_Φ: ratio 0.98), 0, 0 | 1 119; 101 012; 100 954 |
| `eta_scale.py`, `kscan.py`, `series_tail.py` (scratch) | 0 | R_Φ of the last cell 218 / 104 / 49 / 32 at η × 1 / 0.4 / 0.1 / 0; k = 14 gives lip 0.977, k ≥ 16 fails; series terms at u*: 4×10⁻²² |
| E7: `bash chain_E7.sh E7/chain 0.01359556 0.1166 0.00888 62.5 h8.json 0.139 1,1000,10,20 1e-8` (19:05–20:19) | each as its `done.txt` | `ift`: e^62.40, C₇ e^41.112; `j1_split` r_tot 0.8622; flow audit 1.0405, 0 above 1.25 |
| `b1_ustar_M_second.py`, `b1_ustar_M_rev.py`, `j1_inputs.py`, `b1_ustar_E4_check.py` at E7 | 0, 0, 0, 0 | −22.20, −18.62, every stated value holds, 20 ok |

Lints, from the repository root (`solver/proof` for the last two): `wrap_prose.py --since 2afa13e05` 0 (0 of 178 files gained long lines); `proof_status_lint.py` 0;
`check_links.py` 0 (1774 links); `make_doc_index.py check` 0 (after `write`); `check_la_sites.py` 0 (0 left, two exemptions added); `check_csv_makers.py` 0 (no CSV added).

## Not done

Lemma S's contraction by my own code (a second `lipschitz_and_forcing` would need the field F_v's conventions derived from the model; the value is
shared code, equal for chains A to E at r_p = 0.139, and a rerun of `lemma_s_make` equals the stored η ball); E4 at L₀ = 63.65; a second reader of E7;
Theorem A at h = 10⁻⁸ (−2.30 in ln n; hours); the mathematics of Claim 1, Lemma C, Theorem A beyond reading.

## Wrong or stale in the notes and code (not fixed)

1. `b7_adjoint.py` prints "adjoint run 0.3 -> 0.09" for every ξ_L (the records differ: 130 steps at E4, 135 at C).
2. `b5_path_review.py flow` prints "bar [856, 34809]" next to 101 041: it is the default chain's; at another u* the check is `ball_ok`, row-wise ratio, |T|.
3. `j1_close.main` hard-codes x_B5 = 339088.7286 (u* = 0.0092); `b1_ustar_table.py j1` does not call it.
4. `b5_bounds.py` prints "domain condition ln n₀ ≥ κ₁/(Z cos κ)" with κ₁ = 0.6 (299.99 at the start edge, 70.57 at Z = 0.0089); B8's κ₁ = ρ_max cos κ L₀ = 0.54161 is matched by hand. The chain's `b5x` has `--rp=0.14` hard-coded.
5. `b5_flow_review.py flow` is run without `--rp`: its domain test is at r_p = 0.141 (edge 0.01406), looser than E4's 0.139; a control only.
6. `b8m3_lcj.py --outer=arc` prints "numerical evidence" for a record J1 uses as data (J1 §2 re-derives its contraction from the record's Γ).
7. B1_ustar_M_second.md §4 says every hypothesis closes in E1 to E5; (M) and `j1_inputs` had been run for chains A to D only (E4: this review).

## Proposed findings row (status word: *certified*)

A second reader of the lowest chain E4 (u* = 0.01359556) finds no failing link: Theorem B(1) holds for n >= e^63.7 with C7 = e^42.35 on chain C's terms; (M) is run at E4 for the first time and closes, and the rerun gives equal records. One path-wide constant, R_Phi, is 99% of the flow sum: read per cell and with a tighter lemma S ball it gives e^62.5 on one reader.

Status: *certified* (E4); the E7 clause is one reader.

## Proposed issue comment

E4 reread (branch `wip/i366-e4-review`, `proof/B1_ustar_E4_review.md`, raw `I366-E4-sprite/`).

**Verdict.** No link of E4 fails. "For every n >= e^63.7 exactly one p_n in X satisfies the outer selection condition, |p_n - p*| <= e^42.35/n" is *certified* on chain C's terms (python-flint balls, Braaksma assumed; conditional on Claim 1, Lemma C, the split of G5, J1's inputs). New at E4: (M) was never run there; both programs close it (G 24.81 / 30.45, ln(bound/ball) at e^63.7 -23.40 / -19.82). J1's inputs enclosed at E4 (|P|inf <= A + 1e-6 misses by 5e-10, as at C). The whole chain reran here in 55 min: every record equals the coordinator's to 1e-12, every control fires. The thin link is lemma S's edge: u*/edge 0.99514, cell corners 0.99713, tested in balls and recomputed by my own code (`b1_ustar_E4_check.py`: domain, (M)'s exponent, B7's inequality and Lemma P's norm, J1's r_tot). Lowest threshold that holds for E4 as it stands: e^63.7 (B7 63.65, L0 63.7, H2's pad 63.46).

**What sets it.** ln n = 36.78 + 3.14 + 0.39 + 11.52 (ln sum x_Phi) + 0.61 - 13.39 (ln |l|) + 24.36 (-ln min|J_D|) + 0.21 = 63.63. 98.9 % of sum x_Phi = 101 041 is F' forcing R_Phi = 218, one supremum over the 120 path cells (39 at the start); about 186 of it is lemma S's tube, whose ball rho = 4F/(1 - lip0) is 3.8x larger than the code's own test needs.

**Two true improvements, run.** (a) R_Phi and R_C per panel (the largest over the cells its polar box meets; Claim 1 uses them at points): B7 63.65 -> 63.20. (b) rho = 1.05 F/(1 - lip(rho)), one line of `b5_bounds._lemma_S`: B7 62.65. Both: 62.40, C7 = e^41.109. Controls: `--local=0` bit for bit; `scale` exit 1; `cellswap` passes the review's flow check, so an `--audit` was added (1.07 vs 5.5); `--tight=0.5` refused. Forecasts were written first and scored.

**E7** (E4's u*, r_p, r1; L0 = 62.5; (a) + (b); pad 1e-8): every record passes, B7 62.40, C7 = e^41.112, r_tot 0.862, (M) closes, all controls fire. That is one reader (me) and one code change in lemma S: do not quote e^62.5 before a second reader reruns `E7/chain_E7.sh` with `E7/b5_bounds_tight.py`. Not done: lemma S's contraction by my own code (shared code, equal for all chains at r_p = 0.139), E4 at L0 = 63.65, Theorem A at h = 1e-8 (would gain 2.30).
