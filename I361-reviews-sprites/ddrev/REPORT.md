# REPORT: independent review of the `--dd` path of `nk_second.py` (#361, P2)

Started 2026-12-25 07:26 UTC, report written 09:05 UTC (`date -u`). Branch `wip/i361-second-nkdd-review` (worktree
`~/w361ddrev`), patches in `~/out361ddrev/patches/`.

## Verdict

**No defect that makes the block class too small was found.** A second DF, formed in arb at 400 bits from the equations
of A_all.md section 2 with none of `nk_second.py`'s code, agrees with the program's R on every column compared, and the
program's R norm plus its bound is at or above mine in every one, by at most its rounding part. The paper derivation of
the rounding bound finds every constant of the code at or above mine except one (finding 2, size 10⁻¹⁵). The real form
carries the column norms with no factor. What is not done: the full block (n = 16464) was not run (not for a sprite).
Evidence is *numerical evidence* at n = 1334 (all 683 columns), 1979 and 3844 (samples), plus hand proofs for the sizes.

Findings (full text in proof/A_all_second_nk_review.md):

1. **Medium.** `check_dd` samples 3 random columns (seed 1) and the worst. At the full block those are c, Y, c
   (reps 4238, 3918, 6255 of 8283): not the omega column, not the gauge row Y(0,1), no ν = 0 column. A DF with the omega
   column of the wrong sign, and one with the gauge row 1 for 2, pass `block` and `check_dd` at (30, 21, 20). The class of the
   omega column would then be wrong by |A| ≈ 10¹⁴. The code of §8 has neither fault (`compare`: all three blocks).
   Fix (diff in the review; makes both faults fail `check_dd`, baseline still passes: `fixed/block.log`, exit 0).
2. **Info.** The two-sum term is 16U² where the worst case is 32U² (|Z part| ≤ 2|D_h| on a coarse grid). Below 10⁻¹⁵.
3. **Info.** §8 says the path "has had no independent review". Replacement text below.
4. **Info.** No check shows a rounding constant wrong by less than 10³: the bound exceeds the measured error of R by
   6×10³ to 1.5×10⁴. The verdict does not depend on these constants: the measured error is 10⁻¹² against a margin of 0.37.

## The branch's commits

```
dca7e84d1 review_second_dd: split check and a second DF in arb
b9ede1e95 review_second_dd: compare, chunks and faults commands
e26d54c4a review_second_dd: md, rounding and stress checks; more faults
e8a01768a review_second_dd: sampler fix option for the fault runs
8f9c03bae proof: review of the double-double block of nk_second.py (#361)
6d60dab54 review_second_dd: norm loops over the compared columns only
```
Files: `proof/A_all_second_nk_review.md` (150 lines), `solver/inner_conv/review_second_dd.py`, and `SOFTWARE.md` /
`notes/README.md` from `make_doc_index.py write`. `nk_second.py` is untouched.

## Commands and results

Centre of every run: `~/in361b/centre48_ns.json` (ρ 1/48, J 131, M 121), the §7 centre, not `centre48_full.json` (not
supplied). ρ 1/36: `centre_36_m131.json` through `second_361_run.py centre ... --steps=0` (its c is the iterate, not a zero:
DF is checked at that point whatever it is). Run from `solver/inner_conv`, python `~/venv/bin/python` (python-flint 0.9.0,
FLINT 3.6.0, numpy 2.5.4, scipy 1.18.1, OpenBLAS 0.3.34).

| command | exit | decisive line |
|---|---|---|
| `nk_second.py block --centre centre48_ns.json --blk=30,21,20` | 0 | `block passes (rounding part 1.078e-07 against 0.01)`, class 1.215819, 85 s, 1.15 GB |
| `review_second_dd.py split` | 0 | beta 18 at n = 16464; 2β + ⌈log2 n⌉ = 51 against 53; products not exact: 0 of 15 |
| `review_second_dd.py split --mutate=beta` | 1 | beta 22; 59 against 53; not exact: 1 of 15 |
| `review_second_dd.py md` | 0 | two_sum/two_prod inexact 0; dd_add 1.41·2⁻¹⁰⁶; mul2 3.33·2⁻¹⁰⁶; dd_matvec 2.6e-32 |
| `review_second_dd.py md --mutate=eps` | 1 | limit lowered to 3e-33 |
| `review_second_dd.py rounding --n=200` | 0 | largest error/bound 1.6e-2 (a report; its two mutations do not fire, see below) |
| `compare ... --blk=30,21,20 --cols=all` | 0 | 683 columns, program − mine ≤ 1.078e-07, mine − program ≤ 0; class 1.215818621 / 1.215818580; slack 6.2e3; 604 s |
| `compare ... --blk=45,21,20 --cols=100` | 0 | 113 columns; class 0.843659717 / 0.843659667; slack 6.8e3 |
| `compare ... --blk=60,31,30 --cols=60` | 0 | 78 columns; class 0.644886161 / 0.644885882; slack 1.6e4; 320 s, peak about 2.6 GB |
| `compare` ρ 1/36 `--blk=30,21,20 --cols=60` | 0 | 73 columns; class 2.423289434 both; slack 1.5e4 |
| `compare ... --mutate=dfentry` / `omegacol` / `kappa` (30,21,20, 40 reps) | 1, 1, 1 | `compare FAILS` (`controls.log`) |
| `compare ... --stress=39` (30,21,20) | 1 | by design: err 8.6 against a measured 3.5e-5; bound held (slack 1.9e5) |
| `chunks ... --blk=30,21,20` | 0 | DF hi + lo agrees to 4.7e-27 of the column maximum (limit 2⁻⁸⁵ = 2.6e-26); colR to 4.4e-12 |
| `faults ... --blk=30,21,20` (16 faults) | 0 | table in the review, section 4; logs `faults/run1..4.log` |
| `faults ... --only=omega_sign,gauge --fixsample` | 0 | both: `check_dd FAILS` (1.1e9, 5.9e8) |
| fixed sampler, no fault: `nk_second.py block` | 0 | `dd check passes (largest difference/bound 2.419e-04)`, 7 columns |
| `wrap_prose.py --since 5536c82bf`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_la_sites.py` | 0 each | |
| `check_csv_makers.py` | 0 | no CSV added; `make_doc_index.py write` run |

Forecasts (`forecast.md`) scored there: the compares and the fault table as forecast, except that I expected `check_dd` to see
the gauge row (it does not: finding 1). Memory never above 2.6 GB for one process, at most 4 processes, longest run 604 s.

Mutations that do **not** fire, so are not controls of the constants: `rounding --mutate=gam1` (gam(1 + 8)) and `noXr`
(error/bound 0.38 and 2.0e-2). Random positive data errs 1/60 of the bound. The faults table says the same of the program's own checks.

## Not done

- The full block at n = 16464 (t5's fleet run). `compare` at that size will take a long time as written (arb products of
  250 rows at a time, python loops over the columns compared); use `--cols=24` or so, with `--keep` of the full run. Its memory
  is the program's (about 35 GB) because `compare` re-forms DF through `Bounds`. Not tried.
- The probe, window, far, Y0 and the join; `nk_point.py` at 160 bits.
- `beta_nolog` fault (β without the log term) is silent at n = 1334 and I did not find out why; the exact-products
  claim is proved by the bit count and tested by `split`, but nothing at run time guards it.
- A rigorous bound on |R_exact − R_computed| for the full block was not derived beyond the constants; I show
  the code's constants are at or above mine.

## Anything wrong in the notes

- §8: "The `--dd` path has had no independent review." (to replace).
- §8's table of small blocks: "R, float64 inverse" is 1.204 / 0.776 / 0.703 and "R, A as used" 6.1×10⁻¹⁰ / 1.1×10⁻⁹ / 1.2×10⁻⁹
  for (30, 21, 20), (60, 31, 30), (90, 31, 30). Here the same commands give 0.631 and 0.583 for the first two blocks (0.748 at
  (45, 21, 20)) and 1.1×10⁻¹¹, 2.4×10⁻¹¹ for "as used". The rounding parts (1.1×10⁻⁷, 7.8×10⁻⁷) and the classes (1.2158, 0.6449)
  agree. The float64 inverse comes from LAPACK (Accelerate there, OpenBLAS here), so those two columns are platform values;
  say so or drop them. (90, 31, 30) was not run (4.3 GB). I did not edit the note.
- §8: "`check_dd` recomputes three sampled columns of R and the worst one": true, and finding 1 is that those need not include the three classes above.

## Text changes for section 8 (proof/A_all_second_nk.md)

1. Replace "The `--dd` path has had no independent review." with: "The `--dd` path was reviewed independently
   ([A_all_second_nk_review.md](A_all_second_nk_review.md)): DF rebuilt in ball arithmetic from A_all.md section 2 gives the program's R
   norms on every column of block (30, 21, 20) and on samples of (45, 21, 20) and (60, 31, 30), the real form and the rounding
   bound were derived separately, and the review lists what `check_dd` does not see."
2. After the sentence on `check_dd`: "Its sample is three random columns and the worst; the review's `compare` also reads the omega
   column, the gauge row and the ν = 0 columns." Once finding 1's fix is in, say instead that the sample holds Y(0,1), a ν = 0 column and omega.
3. In the table of small blocks mark the "R, float64 inverse" and "R, A as used" columns as platform values.
4. In the bound's description: "two-sum errors" term 16U² → 32U² (code: `16 * U * U * (sum(sums) @ np.abs(Dh))`).
5. In "What stays trusted": the BLAS may use FMA, wider accumulation or any summation tree for the exact products
   (every partial sum is a multiple of one power of two below 2⁵³ when 2β + ⌈log2 n⌉ ≤ 53; β 18, 51 at n = 16464), and any tree for the
   rounded ones (γ(n + 8)); it may not use Strassen or a reduced-precision kernel.

## Proposed findings row (at most 400 characters)

`F1004 | #361 | numerical evidence | The --dd block of nk_second.py (rho 1/48) agrees with a second DF built in arb from A_all.md s.2: R norms match on all 683 columns of (30,21,20) and samples of (45,21,20), (60,31,30); rounding constants at or above the reviewer's (one 2x low, 1e-15). check_dd's sample misses the omega column, gauge row and nu = 0 columns; fix in review. Full block not run.`

(Number and column layout to be fitted to the findings table by t5.)

## Proposed issue comment

> Independent review of the `--dd` path of `nk_second.py` (P2): proof/A_all_second_nk_review.md, script
> `solver/inner_conv/review_second_dd.py`, branch `wip/i361-second-nkdd-review`.
>
> No defect that makes the block class too small. A second DF in arb (400 bits, own code, from A_all.md section 2) gives the
> program's R on every column of (30, 21, 20) and samples of (45, 21, 20), (60, 31, 30) and ρ 1/36; the program is at or above it
> by its rounding part (1.1e-7 at (30, 21, 20); measured difference 1.7e-12, 6e3 times smaller). The real form carries the norms
> with no factor, and the rounding bound's constants on paper are at or above the reviewer's, except the two-sum term (16U² for 32U², 1e-15).
> Finding 1 (medium): `check_dd` samples 3 random columns and the worst, which at the full block are c, Y, c. A wrong-sign omega column
> or a gauge row 1 for 2 passes it. The code has neither, but a fix (diff in the review) makes both fail. Full block not run:
> t5's fleet run should repeat `compare` there with a small `--cols`. 16 planted faults: see the review, section 4. Controls: `split --mutate=beta`,
> `md --mutate=eps`, `compare --mutate=dfentry|omegacol|kappa`, each exit 1.
