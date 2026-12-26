# Report: #1330 / #361 P13, why 1, 3, 5, 7, 9 growing modes (finished 2026-12-26 10:28 UTC, started 09:04)

**First line: the proposition of proof/A_all_modes_shift.md rederived by hand; no step fails.**

## Verdict

- The count 2k − 1 appears in the test field's spectrum for solutions 1 to 3 (*numerical evidence*): growing spherical modes
  are the rates above 0 except the symmetries 0 and 1 (the data file's "above −0.1" lists 2k + 1). In the test field: φ
  itself (rate 0) and k − 1 complex pairs. Pairs equal the spherical rates minus 2 to 3×10⁻⁹ (solution 2), 5×10⁻⁵ (3).
- Zero counts do not explain the count. Per echo: φ 2, the constant 0, a pair 2 + 2 Im λ/ω (2.54, 3.00, 2.50 measured; the
  formula is a count of the carrier harmonic's frequency). Real modes φ, −1, −2 tie at 2. More zeros go with a larger Re λ,
  the reverse of Sturm's order. "Fewer zeros than φ" gives 1.
- The Sturm step that holds gives only "zeros per echo at u ≤ zeros at the center" (table: equal at 0 to 75 % of the radius).
  Leading-mode dominance and self-adjointness fail (note section 5). No bound on the number of modes follows.
- Solution 3 is reachable, not by `conv.py zero`. State: raw-data `s3_Dinf_M21_J140.npz` converted and polished.
- Forecast, written 10:10 UTC before any run on solutions 4 to 7: top test pair of solution 6 at Re 2.33, Im 5.42 (Im/ω 1.009;
  the gap ω − Im of the top pair falls 3.013, 2.255, 1.493, 0.725 and reaches 0 at k ≈ 5.9); solution 7 at 2.84 + 6.44 i. Not
  tested: float64 does not resolve solutions 4 to 7.

## Branch wip/i1330-mode-zeros (base 6ed19fb85); patches in ~/outmodeheat/patches/

    72f1dc8c3 mode_zeros: add the state converter, the direct-product background and the zero counter
    75c8d32d3 mode_zeros: add the checks, the planted counter and the scaled background
    f251590da mode_zeros: add the fixed-s counter and the ladder forecast
    f98c41c51 mode_zeros: add carrier columns, loosen the real-class test
    e22917d9f mode_zeros: add the table of solutions 1 to 3 and the high-solution command
    9ce686cf6 mode_zeros: add the ladder table and the full docstring
    8692ef284 notes: add MODE_ZEROS, the zero counts of the test field's modes   (also notes/README.md, SOFTWARE.md by make_doc_index.py write)
    5345891d4 notes: refresh the MODE_ZEROS table from the final run
    ac695df47 notes: wrap one line of MODE_ZEROS

Files: notes/MODE_ZEROS.md (150 lines), solver/inner_conv/mode_zeros.py, data/mode_zeros.csv, data/mode_zeros_ladder.csv.
The sprite restarted once (09:47, memory); work resumed from the copy, nothing lost.

## Commands (exit code, decisive line)

| command | exit | decisive line |
|---|---|---|
| `conv.py zero first 46 0.05 3,7,13,17` / `zero second 46 0.0361 5,...,21` | 0 / 0 | Δ 1.6438937451 / 1.4960227814 |
| `conv.py zero third 40 0.02 3,5,7,...` | 1 | M 5: \|R\| 3e-3, ω/ω₀ 0.952 (another solution); M 3 stops at Δ 1.45961; M 3,7: Δ 2.15086 |
| `mode_zeros.py convert s3_Dinf_M21_J140.npz ... 60 0.0222222222` | 0 | \|R\| in u 8.0e-6 |
| `conv.py go third_u... 21:60:0.0222222222:inf,31:60:...` | 0 | M 31: \|R\| 2e-15, Δ 1.3852986369 (known 1.38529861768) |
| `mode_zeros.py table --states=...` (final.log) | 0 | PASS; 3 solutions, every check ok |
| same, `--mutate=shift`, `drop` (second), `y3` (first), `size` (second), `period` (first) | 1 each | mut.log |
| `mode_zeros.py ladder --csv=... --table=data/mode_zeros.csv` | 0 | PASS; `--mutate=formula` exit 1 |
| `mode_zeros.py control` / `--mutate=period` | 0 / 1 | planted 2k zeros found |
| `mode_zeros.py convert ... --mutate=scale` | 1 | \|R\| 1.5 |
| `mode_shift_check.py` / `--mutate=sign\|gauge\|coef` | 0 / 1,1,1 | both residuals 0 |
| `wrap_prose.py --since 6ed19fb85`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_csv_makers.py`, `check_la_sites.py` (solver/proof) | 0 each | |

Runs: table 4 min on 3 threads. Forecast scored: solutions 1 to 3 as written (pairs found; φ 2 zeros; constant 0);
−2 of solution 2 was not stable between sizes (forecast listed it).

## Not done

- Solutions 4 to 7: test-field spectra from the converted raw states (residual 1e-6 to 1e-5, M 17 to 25) move by 1e-2 or more
  between sizes in float64 (solution 5's top pair 1.8215 + 4.3866 i against 1.8145 + 4.3907 i; solutions 6 and 7 only the
  constant). Needs double-double in the test-field program. The forecast stands untested.
- Rates −1 and −2 of solution 3, −2 of solution 2: unstable between sizes, not listed.
- No explanation of why rung k − 1 is the last. No radial-node count of φ (a scratch run over v < 0.97 gave 0 or 1 sign
  changes for solutions 3 to 7, unscripted, not quoted).
- Fixed-s zero counts are windows of two echoes ending where u reaches 25, 50 and 75 % of an estimated radius (`report`'s
  ratio estimate), not up to a light cone: at D = ∞ the series' radius is the only limit.

## Anything wrong in the notes

- A_all_modes_shift.md: the forward map u → δφ has a kernel (u = 1; and the "copy" rows −1 + iω, −2 + iω, whose images are
  not in modes_by_solution.csv). "Every test mode gives a spherical mode" needs "nonzero image". The odd class (modulo 2iω)
  contains the even class shifted by iω; say which eigenvalues it counts.
- `mode_tensor.py` `Bg` forms products by FFT: cE has errors of 3×10⁻⁶, which loses the real modes of solution 3. `DBg` in
  mode_zeros.py builds them by direct convolution. Not edited in mode_tensor.py.
- `conv.py zero third` is documented as reaching the third solution in the task; it does not (M 3 stored zero only).
- Results are not bit-reproducible across BLAS thread counts: the third's first pair differs by 7×10⁻⁵ between a 4-thread
  and a 3-thread run (both inside the 10⁻³ stability rule).
- Matano 1982 and Sturm 1836 entries are *(unverified)*; Angenent 1988 checked on EuDML and De Gruyter records only.

## Proposed findings row

`data/mode_zeros.csv`: test-field spectra of solutions 1 to 3 at D = ∞; zeros per echo of Re u are 2 (φ, −1, −2), 0 (constant), 2 + 2 Im λ/ω (pairs). *Numerical evidence*: the count 2k − 1 is φ plus k − 1 pairs; zero counts follow Im λ and do not order or bound the modes. Forecast for solution 6 untested. (≈400 characters)

## Proposed issue comment

Test-field modes at D = ∞ for solutions 1 to 3 (notes/MODE_ZEROS.md, branch wip/i1330-mode-zeros). The proposition of A_all_modes_shift.md was redone by hand and holds. The count 2k − 1 is φ (rate 0) plus k − 1 complex pairs, matching the spherical rates minus 2 to 5×10⁻⁵ (*numerical evidence*). Zeros of Re u per echo do not explain it: φ has 2, the constant 0, a pair 2 + 2 Im λ/ω, and more zeros go with a larger real part. The zero-number step of the Sturm argument holds and gives only an upper bound on zeros; leading-mode dominance and self-adjointness fail. The top pair's gap ω − Im falls by 0.76 per solution and reaches 0 at solution 6, which forecasts Re 2.33, Im 5.42 there and 11 growing modes. Solutions 4 to 7 were not resolved in float64.
