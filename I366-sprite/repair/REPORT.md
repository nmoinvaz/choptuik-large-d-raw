# Report: repair and tighten the certified threshold of Theorem B(1) (#366)

Branch `wip/i366-repair` in `~/w366s`, patches in `~/out366s/patches/`. Started 2026-12-22 23:00 UTC (`start.txt`).

## Verdict

**The repair holds and the threshold tightens.** With B5(1) run at the working radius Z′ = z₀/cos κ, rounded up to 0.0020936,
the chain at u\* = 0.00850084 gives, on the quadrature of pieces 0.1 in U and 0.002 rad (8.3 min):

| quantity | before the repair | after (this branch) |
|---|---|---|
| Σ x_Φ/u\* | 9579.66 | **8605.13** (pieces 0.5, 0.01: 9616.29) |
| ln C_E | 71.8642 | **71.7570** (coarse pieces: 71.8681) |
| n₀, grid 0.25 | e^{84.75} | e^{84.75} |
| n₀, grid 0.05 | not computed | **e^{84.60}** (coarse pieces: e^{84.70}) |
| C₇ | e^{62.82} | **1.7136×10²⁷ = e^{62.708}** (coarse: e^{62.819}) |

Status of section 16: *certified, conditional on Braaksma's theorem*, reviewed (notes/B_chain_review16.md). Assumption R is now a lemma
(B5_inner.md §4, fixed outer edge). Lemma J at u\* = 0.00850084 is PROVED (θ = 0.18783). The code after the repair is not
reviewed again, and the review's "not done" items stay open: no second computation of R_Φ, R_C, T_F; Lemma 3's residual not
rederived; no Lean.

Two things differ from the task's text:
1. Z′ = 0.0020935 is not enough. z₀/cos κ = 0.00209350320…, and 0.0020935 · cos κ = 0.00199999694 < z₀. The check refuses it;
   I used 0.0020936 (the next 7-decimal value up).
2. The review lists items (a) to (f) in finding 2, not (a) to (g). I wrote seven: (a) to (f) as the review has them, and (g) the
   inner-arc data (H8)(ii), which do not involve the edge.

## Branch commits (on top of c7df3f43)

| hash | title |
|---|---|
| 27374982 | b5_flow: run B5(1) at Z' = z0/cos kappa, check the Jacobian, add controls |
| 4290674a | proof: B5(1) with a fixed outer edge; u* options for lemma J and the label check |
| 923cc1ee | b5_flow: records at Z' = 0.0020936, finer quadrature, B7 grid option |
| 3e360e2f | proof: B_chain.md section 16 after the review's repairs (#366) |
| 9c74e413 | proof: B_chain.md section 16, eps-part figure and records |

Files: `solver/proof/b5_flow.py`, `b5_label.py`, `b8m_lcj.py`, `hj_probe.py`, `b7_ift.py` (options only; stored commands' output
unchanged); `proof/B5_inner.md` (§4, new lemma), `proof/B_chain.md` (§16); new records
`b5_bounds_k0.3_Z0.0020936.json`, `b5_bounds_k0.3_Z0.0020936_L85.json`, `b8m_lc_K4_zb0.0089.json`,
`b8m_lcj_zb0.0089_u0.0085.json`, `b5_flow_check_u0.0085.json`, `b5_flow_u0.0085_coarse.json`; replaced records
`b5_flow_u0.0085.json`, `b5_flow_u0.0081.json`, `b5_jump_flow_u0.0085.json`, `b5_jump_flow.json`, `b7_ift_flow_u0.0085.json`,
`b7_ift_flow.json`; `data/b5_flow.csv` (columns node, nodearc, Zp added; the three old rows kept with Zp = 0.002, ok = False).
`notes/README.md` and `SOFTWARE.md` are rewritten by `make_doc_index.py write` (no change in the tree: check passes).

## Findings, one by one

1. **Finding 1 (working radius).** `b5_flow.py` runs B5(1) at Z′ = ceil₇(z₀/cos κ) = 0.0020936 inside the script (`--b5p` stores the
   record), `zp_ok` = Z′ cos κ ≥ z₀ in ball arithmetic (margin 9.2×10⁻⁸), and `zb_ok` = Z_B cos κ ≥ u\* (margin 1.7×10⁻⁶ at
   0.0085; 2.0×10⁻⁵ at 0.0081). Either failing raises, exit 1. `--mutate=oldradius` (Z′ = z₀) exits 1 at once (0.00191 < 0.002).
   Λ at Z′ is 0.4117; x′_P at z₀ moves 2.758 → 2.912 (+5.6%, as the review said). The whole chain was rerun (below).
2. **Finding 2.** B5_inner.md §4, "Lemma B5(1) with a fixed outer edge (proved)", with items (a) to (g) as its proof. B_chain.md
   §16.2 step (5) now cites it; §16.1 no longer lists R.
3. **Finding 3.** `jac_check` in `b5_flow.py`: the flow's matrix (each panel's series at σ = 0, h/2, h in turn, and the cell matrix of the
   sup bound) against central differences (step 10⁻²⁰) of the field built from `b5_formulas.zG0`, P′ = Φ/(2z), C′ = [C E₀]/2, at 20
   path points, block by block. Worst relative error 1.3×10⁻²⁰ (bar 10⁻¹²). The 10⁻²⁰ comes from ball-arithmetic midpoints at second
   order in the box width: 3×10⁻³⁶ with a box of 10⁻³⁰, and unchanged with 140 series terms instead of 80. Controls: `dropCC`,
   `dropPF`, `rcf09`, all exit 1 (below). `--rcf` ≤ 1 is refused, and a series disc that does not contain its panel raises.
4. **Finding 4 (quadrature).** `--node=0.1 --nodearc=0.002` took 499 s: sum 8605.13, ln C_E 71.7570, n₀ = e^{84.60} on the grid of
   0.05 (forecast 84.60; `forecast.md`). `b7_ift.py` gets `--step=5`. The grid 0.25 still gives e^{84.75}.
5. **Finding 5 (u\* fixed in code).** `--ustar` for `b8m_lcj.py` (record carries it) and `hj_probe.py`; `b5_label.py check` now reads `--ZL`.
   At 0.00850084: Lemma J PROVED θ = 0.18783; label check passes (numerical 0.0565 ≤ certified 0.3744). Defaults stay at 0.0081.
6. **Finding 6 (LC record).** Rerun `b8m_lc.py 4 73.89 --rA=2e-6 --rW=2e-6 --zb=0.0089 --lip`: closes at 0.990, θ = 0.78699,
   d₀ = 3.586×10⁶; the Lipschitz matrix equals the stored file byte for byte. Stored as `b8m_lc_K4_zb0.0089.json` (a .json, because
   `raw_type_files.py` refuses a new tracked .log). §16.4 now names `b8m_lc.py` and `b8m_lcj.py`, not `hj_probe.py` alone.
7. **Finding 7 (κ₁).** Said in §16.4.
8. **Finding 8 (defaults).** The defaults of `b5_flow.py` are now §16.7's command (L0 84, u\* 0.00850084, rY 0.2, L 80, rcf 1.5, pp 640,
   B5 at Z = 0.0089, its (H8) log); the header describes B5 and B5′. The B5′ record is stored. `noeps` takes `--base`.

## Commands, exit codes, decisive lines

| command (from `solver/proof`, under `nice -n 10`) | exit | decisive line |
|---|---|---|
| `b5_flow.py --b5p=… --json=…` (pieces 0.5, 0.01), run A | 0 | `sum x_Phi/u* = 9616.29 … checks: PASS`, 139 s |
| `b5_flow.py --node=0.1 --nodearc=0.002 --flowcsv=data/n0_flow_u0.0085.csv …`, run B (the record) | 0 | `sum x_Phi/u* = 8605.13 … checks: PASS`, 499 s |
| `b5_flow.py --L0=85 --ustar=0.0081 --b5=…Z0.0085.json --h8log=…L73.89_d0_1e7.log --flowcsv=data/n0_flow.csv` | 0 | `sum x_Phi/u* = 9384.95`, 139 s |
| `b5_jump.py … --flow=b5_flow_u0.0085.json` | 0 | `C_E = 1.457638e+31 = e^71.7570`, `all checks: PASS` |
| `b7_ift.py … --step=5` (and without) | 0 | `n0 = e^84.60 … C7 = 1.7136e+27 = e^62.708` (grid 0.25: e^84.75) |
| same chain at 0.0081 (`b5_jump.py --flow`, `b7_ift.py --step=5`) | 0 | `C_E = e^74.7897`, `n0 = e^87.50`, `C7 = e^65.687` |
| `b8m_lc.py 4 73.89 … --zb=0.0089 --lip` | 0 | closes 0.99, `certified theta = 0.7870 (< 1: True)` |
| `b8m_lcj.py --log=b8m_lc_K4_zb0.0089.json --L0=73.89 --zb=0.0089 --ustar=0.00850084` | 0 | `(H-J): PROVED`, θ = 1.8783e-01 |
| `b8m_lcj.py … --ustar=0.0090 --mutate=ustar` | 1 | `u* = 0.009 is not below Z_B = 0.0089` |
| `b5_label.py check --ZL=0.00850084` | 0 | `certified eps_L dominates … PASS` |
| `hj_probe.py check` (default u\*) | 0 | last line `exit 0` of its log |
| `b5_flow.py --jaconly` | 0 | worst 1.3e-20 over 18 block/matrix pairs |
| `b5_flow.py --mutate=oldradius` | **1** | `outside the region B5(1) at Z' = 0.002 certifies … (|z| <= 0.00191067)` |
| `--mutate=dropCC` | **1** | `Jacobian differs … 1 at series:C<-C` |
| `--mutate=dropPF` | **1** | `1 at series:P<-F` |
| `--mutate=rcf09` | **1** | `--rcf = 0.9 … rcf > 1` |
| `--mutate=fastsign`, `noC`, `q10`, `droppanel` | **1** each | `MUTATION …: caught (exit 1)` |
| `--mutate=noeps --base=b5_flow_u0.0085_coarse.json` | 0 (by design) | relative change 8.3×10⁻¹³ (bar 10⁻⁶) |
| `b5_flow_check.py --out=…` on the new record | 0 | chain 8374.99, exact flow 5535.70, both below 8605.13; record/chain 1.027, halving 2.7×10⁻⁹ |
| `b5_flow_check.py --mutate=fastsign\|noforce\|dropP\|hole --nohalf` | **1** each | `dropP`: record is 1.2118 × the chain value (bar 1.20) |
| `wrap_prose.py --since origin/main` | 0 | `0 of 156 files gained prose lines over 120` |
| `proof_status_lint.py` | 0 | `0 lines listed` |
| `check_links.py` | 0 | `1667 links checked, 0 broken` |
| `make_doc_index.py check` (after `write`) | 0 | `check: pass` |
| `check_la_sites.py` (in solver/proof) | 0 | `0 left` (one `__import__` I had added was removed) |
| `check_csv_makers.py` | 0 | `237 tracked CSVs: 184 named by a script …` |
| `check_numbers.py --selftest` | 0 | `33 of 33 input mutations rejected … 0 items differ from the natural run` (log line `exit 0`) |

The review's numbers reproduce on the new data: `b5_flow_check.py` gives chain 8374.99 and exact flow 5535.70, where the review
predicted 8374.9 and 5535.7. The two sums are below the certified 8605.13.

## What the numbers say about where n₀ moved

Coarse pieces: 84.75 (grid 0.25) → 84.70 (0.05) at ln C_E 71.8681. Finer pieces lower ln C_E by 0.111 and n₀ by 0.10, as the review
forecast (84.58 before the repair, +0.004 after). The old text said "e^{84.75}, C₇ = e^{62.82}"; those hold only on the coarse
pieces and the grid 0.25.

## Not done

- The review's open items: second computation of R_Φ, R_C, T_F; Lemma 3 not rederived; no Lean. The repaired code is not reviewed again.
- No run with finer pieces than 0.1/0.002 (16.6 says so). The next gain on ln C_E would be small: 0.5 → 0.1 moved it by 0.11.
- §15, README, the papers and `check_numbers.py` still carry e^{89.75}: not edited (instructions).
- The quoted margins Z′ cos κ − z₀ and Z_B cos κ − u\* in §16.3 are arithmetic on the record's `Zp`, `ZB`, `ustar`; the record stores only the flags.

## Anything wrong in the notes (reported, not fixed)

- notes/B_chain_review16.md finding 2 lists (a) to (f); the task says (a) to (g).
- The review (and the task) give Z′ = 0.0020935; it must be 0.0020936.
- `b5_flow_check.py`'s bar "record/chain ≤ 1.20" was set when the ratio was 1.149. It is 1.027 now. A tighter bar (1.10) would still pass and would catch more.
- `data/b5_flow.csv` had an `ok = True` row for the run whose B5′ radius was wrong. I marked the old rows `ok = False`, `Zp = 0.002`.
- B5_inner.md §5 still describes B5(1) at Z = 0.0085 (the older chain); only §4 was edited.

## Where Theorem B(1)'s constants are quoted (not edited; the new text for each)

New statement: *for every n ≥ n₀ = e^{84.60}, exactly one p_n in X ... |p_n − p\*| ≤ e^{62.71}/n* (C₇ = 1.71×10²⁷; B5(2)'s
C_E = e^{71.76} instead of e^{76.94}; u\* = 0.00850084 instead of 0.0081; status "certified, conditional on Braaksma's theorem").
`git grep` for 89.75 and 67.84 (88.75 occurs nowhere):

| place | what it says now | new text |
|---|---|---|
| README.md:54, 107, 502, 504 | e<sup>89.75</sup>, e<sup>67.84</sup> | e<sup>84.60</sup>, e<sup>62.71</sup>; cite B_chain.md §16 |
| paper/math/main.tex:75-76, 138, 167, 1018, 1391, 1393 | `e^{89.75}`, `e^{67.84}` | `e^{84.60}`, `e^{62.71}` |
| paper/physics/main.tex:645 | `e^{89.75}` | `e^{84.60}` |
| PROOF.md:335, 412 | e^{89.75}, e^{67.84} | e^{84.60}, e^{62.71}; "B_chain.md §16" |
| proof/B_chain.md:32, 34, 44, 45, 487-489, 497-508, 533, 818, 1025-1036 (§§0, 8.3, 8.4, 15) | e^{89.75}, e^{67.84}, C₇ = 2.90×10²⁹, C_E = e^{76.94}, u\* = 0.0081 | §15's statement and proof take §16's: n₀ = e^{84.60}, e^{62.71}, C₇ = 1.71×10²⁷, C_E = e^{71.76}, u\* = 0.00850084; Lemma J at 0.00850084 |
| proof/C_selection.md:74, 1019, 1025, 1028, 1051 | e^{89.75}, e^{67.84} | e^{84.60}, e^{62.71} |
| proof/B3_scope.md:33, 69, 123, 204-205, 224 | e^{89.75}, 2.90×10²⁹ | e^{84.60}, 1.71×10²⁷ (the 61.728 = 1/(2u\*) term becomes 58.82) |
| proof/HJ_scope.md:31, 33, 324, 442-451, 478-493 | 89.75, the lever of u\* | the lever is used: n₀ = 84.60 |
| notes/P7_scope.md:10, 19, 38, 39, 59, 170-235, 346, 460, 497, 505 | 89.75 (1/(2u\*) contributes 61.73) | 84.60 (58.82) |
| notes/PROOF_QUEUE.md:44, 57, 58 | n ≥ e^{89.75}, e^{67.84}/n | e^{84.60}, e^{62.71}/n |
| notes/REVIEW_GHMG25.md:202, SLAVING_REVIEW.md:179, 299, DIRECTION_REVIEW.md:61, README_PLAN.md:209, CONSISTENCY_AUDIT.md (several) | 89.75 | records of the time: leave, or add "(now 84.60)" |
| check_numbers.py:187-193 | pins 89.75, 2.90, 67.84 to `b7_ift.json` | repin to `b7_ift_flow_u0.0085.json`: ln_n0 84.60, C7 / 1e27 = 1.71, lnC7 62.71 |
| solver/proof/n0_levers.py:47, b5_numeric.py:296 | CERT_LN_N0 = 89.75 | the old chain's planted check: keep, or add the new chain |
| proof/P2_review.md, P2b_review.md | 89.75 | reviews of the old chain: leave |
| FINDINGS.md rows F711, F710, F819, F795 | history | leave; add the row below |

## Proposed findings row (≤ 400 characters)

#366: B5(1) at the outer working radius Z′ = z₀/cos κ = 0.0020936 (not z₀), the Jacobian checked against central differences, quadrature 0.1/0.002: Theorem B(1) at u\* = 0.00850084 gives n ≥ e^{84.60}, |p_n − p\*| ≤ e^{62.71}/n (was e^{84.75}, e^{62.82}); Lemma J PROVED there. *Certified, conditional on Braaksma's theorem*, reviewed (B_chain_review16.md); §15 not yet restated.

## Proposed issue comment

Repair of #366 pushed on `wip/i366-repair` (5 commits over c7df3f43; format-patch files in the report folder).
- Finding 1: `b5_flow.py` runs B5(1) at Z′ = z₀/cos κ = 0.0020936 (0.0020935 is below z₀/cos κ and fails the check), refuses a path whose start is outside the region (exit 1; `--mutate=oldradius` exits 1). Sum 9616.3 (0.5/0.01 pieces), 8605.1 (0.1/0.002 pieces, 8.3 min); ln C_E 71.757; n₀ = e^{84.60} on the grid 0.05 (e^{84.75} on 0.25), C₇ = e^{62.708}.
- Finding 2: B5_inner.md §4, B5(1) with a fixed outer edge, items (a)–(g); R is a lemma.
- Finding 3: Jacobian vs central differences, 20 points, block by block, worst 1.3×10⁻²⁰; `dropCC`, `dropPF`, `rcf09` exit 1.
- Findings 5–8 fixed (`--ustar` options, LC record stored, κ₁ note, defaults). Lemma J PROVED at 0.00850084.
- `b5_flow_check.py` on the new record: chain 8375.0, exact flow 5535.7, below 8605.1 (exit 0; its four controls exit 1).
- Not done: second computation of R_Φ, R_C, T_F; Lemma 3; Lean. §15, README and papers not restated: list of places in REPORT.md.
