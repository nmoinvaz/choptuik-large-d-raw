# Report #1326, M = 5: growing modes of the second echoing solution

Start 2026-12-22 23:01 UTC (`start.txt`), end about 01:40 on 2026-12-23, inside the 3 h cap. Raw output:
`~/raw1326/r/I1326-sprite-m5/` (committed locally as 38ad0f9 on branch `raw-i1326`; also `~/out1326h/I1326-sprite-m5.tar.gz`).
I could not push.

## Verdict
**At M = 5 the second zero has the same growing modes as at M = 3, so the pair is not an M = 3 artifact.** Besides the exact
rate 1, the solution's parity class has a real rate λ = 2.0108570875 and a pair 2.1780439223 ± 1.2093403035i (M = 3: 1.9783673,
2.4376084 ± 1.1750907i). The count over 0.5 < Re λ < 4, |Im λ| < 1.81 is exactly 4 (1, the real rate, the pair); the opposite
parity has 0 over 0.5 < Re λ < 3.5. The known zero has one growth rate, so this solution has three. Status: *numerical
evidence*, truncated: M = 3 and 5, ξ₁ 0.2, the box above only (the whole box of the M = 3 part needs about 2.5 h of
core time more), M = 7 not tried.

Double precision fails because the integration to ξ₁ amplifies every rounding by about 10¹⁰ (max |Y| 10¹¹·⁹ on the path),
and S's condition is 10²⁵. The repair is in the jets only: python-flint acb at 128 bits with a Taylor stepper
(`solver/inner_pert/growth_mp.py`); 128 bits are enough (S good to 1×10⁻²⁸, det to 7×10⁻²⁵ against 160 bits).

## Branch `wip/i1326-modes5` (on origin/main ffd97f01)
The first two commits (5755d0e3, e43ce98e) are the M = 3 part, already in the base; mine are:
- 82f62f89 growth_mp: add multiprecision lateral jets of the first-order perturbations (#1326)
- 52dd9632 growth_mp: add smeas, check, count and root over the multiprecision jets (#1326)
- 744e1cb9 growth_mp: take the determinant at the precision that clears zero
- ca69d30f growth_mp: add the exact-rate and symmetry check; det of the midpoints
- 41e97fa3 growth_mp: add det and rows commands
- d95e3568 growth_mp: add stages, slope and rows; add the M = 5 rows at the second zero (#1326)
- adff0457 GAMMA: count the growth rates at the second echoing zero at M = 5 (#1326)
Patches: `~/out1326h/patches/`. Files: `solver/inner_pert/growth_mp.py` (new), `data/growth_count.csv` (+12 rows, source
`z2m5_*`; one row per file named in the docstring's `rows` command), GAMMA.md (36 lines after the M = 3 part), SOFTWARE.md and
notes/README.md (make_doc_index.py write).

## Commands (all `nice -n 10`, from solver/inner_pert; exit codes only where I captured them)
| step | command | exit | decisive line |
|---|---|---|---|
| 1 | `growth_mp.py compare 1` / `3` (odd, even) / `5`, known zero | 0 | mp against double 7.9e-16 (M = 1), 3.8e-13 / 5.8e-13 (M = 3), 2.8e-11 (M = 5): the double rtol |
| 1 | `compare 1 --mutate=conv` | 1 | mp against double 6.8 |
| 2 | `smeas 5 --zero=...zero.json` at λ 0 and 1, prec 128 and 192, `--xdouble`, `--round_start`, prec 96; `stages` | n/c | table below |
| 3 | `check 5 --zero=... --prec=128 --p=100 --procs=3` | 0 (prints pass) | \|det S\| at λ = 0, 1: 1.5e-21, 7.9e-22 of the size between (bar 1e-4) |
| 3 | `check 5 ... --mutate=reflect` | 1 | S(λ), S(conj λ) differ by 1.2e4 |
| 3 | `root 3 1.98,0` and `root 3 2.4376,1.1751` at the second zero's M = 3 x | n/c | 1.9783673220 (stored ...218); 2.4376084069 + 1.1750907439i (stored ...043 + ...423i) |
| 3 | `root 5 2.0,0 --real=1` at the known zero (stored double x) | n/c | 1.9996677188 (stored float64 1.9996671591 at ξ₁ 0.2, 1.9996689326 at 0.17) |
| 5 | `root 5 1.98,0`, `root 5 2.4376,1.1751` | n/c | 2.0108570875 (step 1.8e-11); 2.1780439223 + 1.2093403035i (step 1.8e-15) |
| 6 | `count 5 --box=0.5,4,0.43 --n=8 --dmax=0.8 --procs=2` | n/c | +4.000000 zeros, 32 points, step 0.74 rad (2897 s) |
| 6 | `count 5 --parity=even --box=0.5,3.5,0.43 --n=6 --dmax=1.0 --procs=2` | n/c | 0 zeros, 19 points, step 0.69 (2325 s) |
| 7 | the odd count with `--plant=3,0.7 --cache=...` | n/c | +6.000000 (4 to 6), 38 points |
| 7 | the even count with `--plant=3,0.7 --cache=...` | n/c | +2.000000 (0 to 2), 21 points |
| 7 | the odd count with `--mutate=coarse` | n/c (returns 1 when not ok) | 2 zeros, 7 points, step 3.08 rad NOT RESOLVED |
| 7 | `root 5 ... --xi1=0.17` (real with `--real=1`, pair) | n/c | 2.0108570875, 2.1780439223 + 1.2093403035i: differ from ξ₁ 0.2 by 4e-16 and 2e-16 |
| 8 | `det 5` at the root, root + 1e-5, and `--dA=1e-12`, `1e-15`; `slope` | 0 | dλ/dA = −2.7e12 (real), 9.9e11 (pair) |
| 9 | wrap_prose.py --since origin/main, proof_status_lint.py, check_links.py, make_doc_index.py check, check_csv_makers.py, check_la_sites.py | 0 each | |

## Where the digits are lost (λ = 0 unless said; `stage_table.txt`)
| step | measure |
|---|---|
| profile x (60 digits) | rounded to float64: S changes by 3.4e-9 of its largest entry (1.2e-8 entrywise) |
| start series (r₀) | truncation 1e-103; start data rounded to float64: S changes by 1.3e-9 |
| ray and arc to ξ₁ | max \|Y\| 10¹¹·⁹ (λ = 1: 10¹²·¹, known zero 10⁹·⁹); S at 96, 128 bits off by 4.1e-19, 9.8e-28 of 192 bits; float64's S off by 1.2e-7 (λ = 1: 1.7e-8; known zero 1.5e-10) |
| lateral values A and jump J | max \|A\| = max \|J\| = 7.8e11 (λ = 1: 1.3e12): J does not cancel |
| S after demixing and scaling | max entry 3.5e22; σ₁ to σ₆ = 3.6e22, 3.3e22, 5.0e10, 4.0e10, 2.6e-3, 1.9e-29 (the exact rate); float64 condition 4.2e25 |
| det S | at 128 bits agrees with 160 bits to 0 (λ = 0.5) and 6.6e-25 (λ = 1.5) |

So the step that loses the digits is the integration (rounding × 10¹⁰); float64 leaves S 10⁻⁷ off against a condition of 10²⁵.

## Forecast and score
`forecast.md`: count 5 (pair persists) 0.45 and 3 0.45; held (4 in the box = 1 + real + pair). Rates inside the stated
ranges; opposite parity 0 held; pilot passed; I forecast 192 bits, 128 sufficed.

## Not done
- The whole box of the M = 3 part (Re λ −0.5 to 8, |Im λ| < ω/2): not counted. Re λ outside 0.5 to 4 and the exact rate 0
  are not counted at M = 5. Reason: 5 min per complex λ, 32 points took 48 min on 2 processes.
- The stored M = 5 count at the known zero (3 zeros) was not repeated; only its real root and the known-good M = 3 roots.
- The even class box ends at Re λ 3.5 (the odd one at 4).
- M = 7, the exact-rate roots at M = 5 by `root`, `check 5` at the known zero, `check_numbers.py --selftest` ran (venv python): 33 of 33 input mutations rejected, 6 of 6 own precisions needed; its log also
  lists a `float64_audit_fresh` margin line that concerns none of my files (exit code not captured).
- Coarse and conv exit codes: the coarse count's shell exit was not captured (the program returns 1 when `ok` is false).
- Sensitivity at δ = 1e-12 is outside the linear range (moves λ by 1.6); the quoted slope is from δ = 1e-15.

## Wrong or out of date in the notes
- The task names `solver/inner_stokes/first_order_mp.py`; it does not exist (the multiprecision background is `inner_mp.py`,
  `value_mp.py`; there were no multiprecision perturbation jets before `growth_mp.py`).
- GAMMA.md's M = 3 part ends "*M = 5 is not counted.*" and "The pair is not confirmed at M = 5 or 7": true for float64 and
  now superseded by the new paragraph; I left that text unchanged.
- `smeas`'s first measurements printed "det cancels nan digits" at the exact rates (the ball of det contained 0 at 128 bits
  because the S entries carried radii); `detx` takes the midpoints, which fixed it. Earlier `smeas` JSON files keep that nan.

## Proposed findings row
F-: Second echoing zero, M = 5 in multiprecision (growth_mp.py, 128 bits): rates 2.0108571 and 2.1780439 ± 1.2093403i, count 4 in 0.5 < Re λ < 4, 0 in the opposite parity; the M = 3 pair persists. dλ/dA 2.7e12. *Numerical evidence*, truncated (M = 3, 5; this box). Float64 fails: rounding × 10¹⁰ in the jets.

## Proposed issue comment
At M = 5 the second echoing zero's growth modes are the M = 3 ones: real λ = 2.0108571 and a pair 2.1780439 ± 1.2093403i
(M = 3: 1.9783673, 2.4376084 ± 1.1750907i) besides the exact rate 1; count 4 over 0.5 < Re λ < 4, |Im λ| < 1.81, and 0 in the
opposite parity. So the pair persists at a second M; the known zero has one rate, this one has three. Method: the jets in
multiprecision (python-flint acb, 128 bits, Taylor stepper, det S whole) since float64's S is off by 1e-7 against a condition
of 1e25 (the integration to ξ₁ amplifies every rounding by 1e10). Pilot: the exact rates 0 and 1 are zeros to 1.5e-21 and
7.9e-22 of the size between them. Roots agree at ξ₁ 0.2 and 0.17 to 4e-16; planted pair raises the count by 2 (both classes);
`--mutate=coarse` NOT RESOLVED, `--mutate=reflect` fails check. dλ/dA = −2.7e12 (real) and 9.9e11 (pair), against 5e6 at M = 3.
*Numerical evidence*, truncated: M = 3 and 5, that box only; not done: the whole box, M = 7. Branch `wip/i1326-modes5`
(growth_mp.py, GAMMA.md, 12 rows of growth_count.csv); raw `I1326-sprite-m5/`.
