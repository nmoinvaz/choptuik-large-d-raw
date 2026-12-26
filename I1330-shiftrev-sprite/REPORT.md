# REPORT: independent review of the shift by two and of the tensor rule at D = infinity (#1330, P13)

Written 2026-12-26 on the sprite, branch `wip/i1330-shift-review` (from e677f89bc). Start 09:19 UTC (`start.txt`).

## Verdict

| claim | stands? |
|---|---|
| 1. proposition | **Yes**: the identity holds by a second route (series in t and s, exact modulo 2^61 - 1, no jets). The rate statement needs test rate not congruent to -1 (mod i omega): there the gauge integral has a pole (F5) |
| 2. converse | **Formal series: yes. Convergent series (modes): not proved.** "Proved" overreaches. Every lambda has a formal solution, so convergence decides the spectrum (F1). A compact-perturbation (analytic Fredholm) sketch closes Re lambda > 0; the forward direction is not closed (F2) |
| 3. tensor rule | **Yes at D = infinity, fixed l, tensor-type.** Not for l of order D (the limit operator changes), not "every gravitational wave" (vector and scalar types are not treated) |

Ranked findings (W wrong statement, G gap in the argument, T wording). Details in `proof/A_all_modes_shift_review.md`.

| # | rank | finding |
|---|---|---|
| F6 | W | "The two coordinates of the curve give the shift of t": they map to zero up to the shift; the shift comes from the free constant of a. Image of the test eigenvector at -1 is proportional to kappa to 9e-7 |
| F1 | G | converse has no spectral content for formal series; convergence in \|u\| < rho is the content and is "not examined" |
| F2 | G | converse closes for Re lambda > 0 by analytic Fredholm (sketch); forward direction loses a derivative |
| F3 | G | the tensor note's "each lambda_t is a spherical rate minus 2" uses the forward direction and ignores multiplicity |
| F4 | G | the map has a kernel (constant, two translations), so multiplicities agree only off rates 1, 2; test spectrum has 0 and -1 twice mod i omega |
| F5 | G | gauge integral a0 = -sigma int kappa f dt resonates at test rate -1 (pole in the self-similar model; the zero harmonic of kappa f is 2e-6 against 4.3 on solution 2) |
| F7 | T | "This is proved below" |
| F8 | T | "every gravitational wave decays" covers tensor-type waves only |
| F9 | T | footnote [^KI] of the tensor note: Eq. (5.3) of hep-th/0305147 is stated in vacuum |

Also, from step 2: with R_mn = k0 d_m phi d_n phi and phi = nu P the limit is c_s = sigma kappa^2 c, sigma = k0 nu^2, and P_s = D^2 P, no rescaling of phi
with n. The dropped 1/n terms are listed in the note, section 1; they contain 2 s P_ss/n, so the limit is a singular perturbation at the light cone and is not
uniform in the power j. A rate of order 1 does not change that. Linearize-first and limit-first give the same formal linear equations.

## Proposed diffs for the author's files (not applied)

```diff
--- proof/A_all_modes_shift.md
-two units up (#361, #1330)
+two units up, for formal series (#361, #1330)
-Let φ be an echoing solution ... and every spherical mode arises this way, apart from the rates 1 and 2 (mod iω). This is *proved* below.
+... every spherical mode that is a formal power series in s arises this way, apart from the rates 1 and 2 (mod iω). This is *proved* below
+for formal series; for convergent series (the modes) it is a sketch for Re λ > 0 ([A_all_modes_shift_review.md](A_all_modes_shift_review.md)).
-The two coordinates of the curve in its plane are test fields of rate −1 and give the shift of t, λ = 1.
+The two coordinates of the curve in its plane are test fields of rate −1 and map to zero up to the shift of t, which comes from the free constant of a.
-## 3. Gravitational waves on the higher solutions
+## 3. Tensor-type gravitational waves on the higher solutions
-- **Solutions 1 to 5** (*numerical evidence*): every gravitational wave decays at D = ∞.
+- **Solutions 1 to 5** (*numerical evidence*): every tensor-type wave (l ≥ 2) decays at D = ∞. Vector and scalar types are not treated.
--- proof/A_all_modes_tensor.md
-Their tensor equation is for a vacuum or matter background with no tensor source; this note re-derives the form it needs.
+Their Eq. (5.3) is stated in vacuum; for a scalar-field background the equation is the brute-force check of section 1 (also
+`mode_shift_review.py tensor`, tori n = 3, 4, 5 and S³).
```

## Branch commits (`git format-patch e677f89bc..HEAD` in `patches/`)

    6f34ae9f0  mode_shift_review: check the shift by two, the limit and the tensor rule   (script + SOFTWARE.md folder list from make_doc_index.py write)
    9da27a165  proof: review of the shift by two and of the tensor rule                     (proof/A_all_modes_shift_review.md, 160 lines)

(The first draft had four commits; squashed to two so that every title is at most 72 characters.)

## Commands, exit codes, decisive lines

All from `solver/inner_conv`, under `ulimit -v 3000000`, `nice -n 10`, final run on commit 9da27a165's script (`run_all.sh`, `exits.txt`, `log_*.log`).
STATE files were regenerated with `conv.py zero second 46 0.0361 5,7,9,11,13,15,17,19,21`, `zero first 46 0.05 3,7,13,17` and
`zero third 64 0.03 3,5,...,15`: the stored centers are not on the sprite, and the raw-data clone there holds no `.npz` of them.

| command | exit | decisive line |
|---|---|---|
| `mode_shift_review.py limit` | 0 | `[ok] limit of tt at e = 0 is c c_s = sigma P_t^2, sigma = k0 nu^2`; wave `P_s = D^2 P`; ts, ss follow; linearize-first = limit-first |
| `limit --mutate=sigma` | 1 | `[FAIL] limit of tt ... difference -k0*nu**2*P_t**2/2` |
| `limit --mutate=w` | 1 | `[FAIL] limit of ang ... difference 1` |
| `prop` | 0 | `d_s dphi = D dkappa - g D kappa (0 nonzero coefficients)`, `d_s g = ...` 0, free constant = shift of t, converse step 2 literally: 0 |
| `prop --mutate=sign` / `sigma` / `coef` / `gauge` / `shift` | 1 each | `[FAIL] d_s dphi = D dkappa - g D kappa (36 nonzero coefficients)` |
| `selfsim` | 0 | W delta phi = -(3 + 2) delta phi at test rate 3; kappa f has a t^-1 term at test rate -1 (pole of a0) |
| `selfsim --mutate=shift` | 1 | `[FAIL] test rate 3: W delta phi = -(3 + 1) delta phi` |
| `tensor` | 0 | torus n = 3, 4, 5 and S^3 (l = 2): `delta R_ij = r^2 T_ij (-W/2 + psi R^th_th)`; fixed l: `chi_s = D^2 chi`; l = l~ n: not |
| `tensor --mutate=angular` | 1 | `[FAIL] n = 3, torus ...` (4 FAILED) |
| `tensor --mutate=l` | 1 | `[FAIL] n = 3, S^3, l = 2 ... L = 4` |
| `modes second_inf.npz` | 0 | pair 2.2069764859 -+ 1.1873818809i: distance 7.7e-10 and 1.2e-8 (limit 1e-6); 2: 1.2e-8; 1: 3.7e-7; 0: 3.4e-6; zero harmonic of kappa f at -1: 2.2e-6 of 4.3; image at -1 proportional to kappa: 9.4e-7 |
| `modes second_inf.npz --mutate=shift` | 1 | `[FAIL] ... minus 1 ... (distance 1.0e+00)` |
| `modes second_inf.npz --mutate=res` | 1 | `[FAIL] test rate -1: the zero harmonic of kappa f vanishes ...` |
| `modes first_inf.npz --solution=1 --M=17` | 0 | rates 2, 1, 0: 2.6e-12, 9.9e-11, 1.0e-9; complex pairs at Re -1.27, -1.38: 7.7e-6 to 1.1e-5 |
| `modes first_inf.npz --solution=1 --M=17 --mutate=shift` | 1 | `[FAIL] ... solution 1 minus 1 ... (distance 1.0e+00)` |
| `modes third_inf.npz --solution=3 --J=64 --M=15 --tol=1e-4` | 0 | 2.7578 +- 2.2804i: 1.4e-5, 1.3e-5; 2.1670 +- 1.1495i: 1.1e-5, 1.9e-5; rate 2: 6.1e-6; rates 1, 0: 5.2e-4, 4.3e-3 |
| `modes third_inf.npz ... --mutate=shift` | 1 | `[FAIL] ... solution 3 minus 1 ... (distance 1.0e+00)` |
| `wrap_prose.py --since e677f89bc` | 0 | `0 of 296 files gained prose lines over 120` |
| `proof_status_lint.py` | 0 | `0 lines listed, 53 results in the reference` |
| `check_links.py` | 0 | `2565 links checked, 0 broken` |
| `make_doc_index.py check` (after `write`) | 0 | `check: pass` |
| `check_la_sites.py` (solver/proof) | 0 | `3081 sites ... 0 left, 0 stale exemptions` |
| `check_csv_makers.py` | 0 | `641 tracked CSVs: 566 named by a script ...` (no CSV added) |

Not run to success: a first `modes`-style Chebyshev collocation in u without a boundary condition (scratch, not in the repository) gave spurious
eigenvalues up to Re 9 and was dropped. A conv.py run for solution 3 at M up to 21 was stopped at M = 19 (tail 4e-4, worse than at M = 15).
One shell command was declined by the permission check (a lint run that redirected its output into /tmp). I stopped that line, did not
retry it in another form, and ran the lints again with their output in `~/outshiftrev` as I had run them before; the results are above.
The script needs no 80-bit `np.longdouble`: float64 only, so it runs on ARM Macs.

## Forecast score

Forecast (`forecast.md`): the converse's convergence, and the tensor scope with l of order D and the word "gravitational wave". Both right (F1, F2, F8, F9).
Not forecast: the kernel of the forward map and its multiplicity effect (F4), the false statement about the coordinates (F6), and that the first
discretization (Chebyshev collocation) would fail. The test eigenvalues matched to 1e-8 as forecast (1e-6 asked).

## What is not done

- The finite-D system of `A_all.md` section 1 (Y, Z, E with e) was not re-derived from the covariant equations; only the e^0 limit and the e^1 terms of
  the covariant system, and the e^0 limit was matched to the stored state.
- F2's sketch is not a proof: compactness of K on the Banach algebra, the kernel of I + K, and the converse for generalized eigenvectors are argued, not
  written out. The forward direction (u to delta phi) in the convergent class is open.
- Vector-type (l >= 1) and scalar-type (l >= 2) perturbations and l = 1 are not treated; l of order D is shown to change the limit equation, with no spectra.
- Solutions 4 and 5: no test-field numerics (centers not regenerated). Solution 3 uses a coarse center (tail 1e-4).
- Kodama-Ishibashi Eq. (5.3), Colding-Minicozzi Theorem 5.2 and Baldauf-Sun Theorem 5.5 were read through a page summarizer (ar5iv), not in full; the
  PDF of Baldauf-Sun was downloaded but could not be read here (no pdftotext). Mantegazza's book was not opened.
- Resonance of the gauge integral (F5) was tested for the one eigenvector at test rate -1 and on a self-similar model, not for every rate.

## Anything wrong in the notes

- `A_all_modes_shift.md`: "give the shift of t, lambda = 1" (F6); "This is *proved* below" for a statement about modes (F7, F1, F2); the exceptional set is {1, 2} only for
  Re lambda > 0 in the convergent class (for formal series {1, 2}; for convergent series {1 - 2j, 2 - 2j}); §3 "every gravitational wave" (F8).
- `A_all_modes_tensor.md`: footnote [^KI] says Kodama-Ishibashi's equation covers matter with no tensor source; the equation I read (Eq. (5.3), hep-th/0305147) is in vacuum (F9).
  Its section 4 passes from tensor rates to spherical rates through the forward map (F3).
- No numerical error found: the table of the shift note (solutions 1 to 5, fastest rates, the l = 2 column) reproduces from `data/modes_by_solution.csv`
  (fastest rates 2.2070, 2.7578, 3.2904, 3.8145, each minus 2 minus l = 2).


## Proposed findings row (status: *conditional*)

F-new | 2026-12-26 | #1330 review of the shift by two: the identity holds by a second route (*checked*, exact modular arithmetic); the converse holds for formal series and is only sketched for convergent ones (*conditional*); test eigenvalues + 2 = spherical rates to 1e-8 (solution 2), 1e-5 (solution 3) (*numerical evidence*); the tensor rule holds for tensor-type waves at fixed l.

## Proposed issue comment

Review of the shift by two and the tensor rule at D = infinity (P13), branch `wip/i1330-shift-review`, files `proof/A_all_modes_shift_review.md` and `solver/inner_conv/mode_shift_review.py`.

The proposition stands: its identity holds by a second route, series in t and s with random exact data, with no jets along the curve. The converse is proved for formal power series. For convergent series, which is what a mode is, it is not proved: every lambda has a formal solution, so convergence decides the spectrum. A compactness argument closes Re lambda > 0 for the direction from the spherical mode to the test field; the other direction is open. The tensor rule holds at D = infinity for tensor-type waves at fixed l, and fails to be the test field's rule for l of order D.

| item | result |
|---|---|
| limit | c_s = sigma kappa^2 c, P_s = D^2 P; the 1/n terms include 2 s P_ss/n, a singular perturbation at the light cone |
| rate shift | test-field eigenvalue + 2 equals the spherical rate to 1.2e-8 (solution 2), 1e-5 (solution 3), 1e-9 (solution 1) |
| exceptional rates | 1, 2 for Re lambda > 0; the map has a kernel (constant, two translations) and a pole at test rate -1 |
| wrong statement | the coordinates of the curve do not give the shift of t; they map to zero up to it |
| scope | "every gravitational wave" covers tensor type only; vector and scalar types are open |

Planted faults (sign of a, sigma halved, shift by 1, others): each exits 1. Proposed diffs for the author's files are in the report.
