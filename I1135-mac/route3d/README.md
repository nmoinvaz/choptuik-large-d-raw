# I1135-mac/route3d: route 3's hC, §10.2's six remaining sups, in Lean (row 21), build timing, independent check and review logs

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python 3.14.7 from venv-314 with
mpmath 1.3.0, sympy 1.14.0 and numpy 2.5.4.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135 (stop rule: issuecomment-7352893304; component 0 and
the pilot: `I1135-mac/route3c/`)

Code: `lean/DSS/Route3SupG.lean` at cfa6bf1e; `Route3SupMinus.lean`, `Route3SupZero.lean` and `Route3SupPlus.lean`
at dcb12e9e (one commit each, ceb8f237, 6368bd02, dcb12e9e); `Route3SupCtl.lean` at a593a086;
`lean/review/Axioms1135zk.lean` and `MustFail1135zk.lean` to `MustFail1135zo.lean` at cd8de3fd; proof/FORMAL.md and
lean/README.md at 81b5a227; all of choptuik-large-d, branch wip/i1135-lean-paper, rebased on main bb86e193
(the commits were made on main 91f9170b as fbd6795b..0d964572).

The families, in s = 1/ν and u = ν/j: μ = ν − 2 with labels ν − 2 (m2) and +1 (m0), μ = ν with labels −1 (z1) and +1
(z0), μ = ν + 2 with labels ν + 2 (p2) and −1 (p1).

| file | command (from lean/ unless noted) | exit |
| --- | --- | --- |
| `G0.lean`, `F2test.lean` | drafts of `Route3SupG.lean` and of one family's F2 step (exits not recorded) | |
| `NMinus.lean`, `NZero.lean`, `NPlus.lean`; `NMinus.log`, `NZero.log`, `NPlus.log` | `lake env lean scratch1135/route3d/N<group>.lean`: each group's statements with `sorry` proofs, to check that they elaborate (two "declaration uses `sorry`" warnings each; exits not recorded) | |
| `Fm0.lean`, `Fm0p.lean`, `Fm0p.log` | family m0 alone, profiled: 13 rows at 1.2 to 15.2 s of kernel type checking each, then 2 errors (`ω_ge` ambiguous between `Route3Sup.ω_ge` and `Route3.ω_ge`, and the goal it left), fixed in the proof (22.8 s user, 49.9 s wall) | 1 |
| `build_minus.log` | `lake build DSS.Route3SupMinus` (103.71 s user, 2:06.52 wall) | 0 |
| `build_Zero.log` | `lake build DSS.Route3SupZero` (144.11 s user, 2:50.64 wall) | 0 |
| `build_Plus.log` | `lake build DSS.Route3SupPlus` (378.83 s user, 7:10.26 wall) | 0 |
| `Ctl.lean`, `Ctl.log` | draft of `Route3SupCtl.lean` (`Ctl.log` is empty; exit not recorded) | |
| `build_ctl.log` | `lake build DSS.Route3SupCtl` (51 s) | 0 |
| `check_pre.log` | `python3 check_fam_pre.py` (from this folder), first run, when `gen_fam.json` held four families (m2, z1, p2, p1); it prints and has no failing exit | |
| `check_pre6.log` | `python3 check_fam_pre.py` (from this folder), all six families: gen_fam.json against `fams.pkl` at 50 random points, the float sup on a 601 × 901 grid, and the bad boxes of the n- and (n − 4)-grids in exact fractions; it prints and has no failing exit | 0 |
| `check_d_first.log` | `python3 check_d.py` (from this folder), first run: part 1 fails (transcription gap up to 8.97×10⁻²⁹, bound 10⁻³⁰), parts 2–4 pass | 1 |
| `diag_prec.log` | `python3 diag_prec.py` (from this folder): the transcription gap at 40 and 80 digits | 0 |
| `check_d.log` | `python3 check_d.py` (from this folder), with the transcription at 80 digits: parts (1)–(4) pass (2:52 wall) | 0 |
| `check_d_defs.log` | `python3 check_d.py --mutate=defs` (ψ term doubled in the transcription; (1) must fail) | 1 |
| `check_d_ident.log` | `python3 check_d.py --mutate=ident` (z1's P_R coefficient 60 → 61; (1) must fail) | 1 |
| `check_d_S.log` | `python3 check_d.py --mutate=S` (S′ in place of S; (2) must fail) | 1 |
| `check_d_K.log` | `python3 check_d.py --mutate=K` (S′ in place of S in the mirror's n-grids; (3) must fail) | 1 |
| `check_d_wit.log` | `python3 check_d.py --mutate=wit` (each mutated statement judged by its true statement's test; (4) must fail) | 1 |
| `run_mut.log` | `run_mut.sh`: the five mutations in turn, with each one's exit and failing parts | 0 |
| `run_review.log`, `run_review.sh` | the review files in turn (start 18:03:21, end 18:15:21 UTC) | |
| `ax_zk.log` | `lake env lean review/Axioms1135zk.lean` (279 theorems) | 0 |
| `axcheck.log` | `python3 scratch1135/route3d/axcheck.py review/Axioms1135zk.lean scratch1135/route3d/ax_zk.log` (every theorem shows only propext, Classical.choice and Quot.sound; 279 lines for 279 `#print`s; no error) | 0 |
| `ax_zk_mut.log`, `axcheck_mut.log` | the control: `ax_zk.log` with sorryAx added to `norm_id`'s axioms (`mk_controls.py`); axcheck must fail | 1 |
| `mf_zk.log` .. `mf_zo.log` | `lake env lean review/MustFail1135zk.lean` .. `zo.lean`: 42, 52, 42, 54 and 78 errors, as each header requires (real 14.96, 24.40, 124.08, 166.87 and 380.09 s) | 1 |
| `perbreak_zk.log` .. `perbreak_zo.log` | `python3 scratch1135/rj/perbreak.py <s> scratch1135/route3d/mf_<s>.log`: 41, 52, 42, 54 and 78 breaks, each with an error; no name error, timeout or error outside a break | 0 |
| `mf_zo_drop.log`, `perbreak_zo_drop.log` | the control: `mf_zo.log` without the error line of the break `wrong_famP2_row0` (`mk_controls.py`); perbreak must fail | 1 |
| `build_ci.log` | `lake build DSS` at 95ef9938, before the rebase (its lean/ differs from 81b5a227's only in lean/README.md, which `ci_review.py` does not read), before `ci_review.py` | 0 |
| `ci.log` | `python3 review/ci_review.py` at 95ef9938, before the rebase (its lean/ differs from 81b5a227's only in lean/README.md, which `ci_review.py` does not read) (85 review files PASS, 171 controls caught; `ci.time`: 3294 s) | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (repository root; 2262 of 2262 checks pass and reject a shifted value) | 0 |

`check_d.py` runs no Lean. Part 1 computes C for each family at 84 points (ν from 3 to 101, j from 2ν to 10⁷, p = 1
and −2; 504 in all) three ways: from `route3_bound.families` (`route3_cancel.tail()`, sympy) at 40 digits, from a
transcription of the Lean definitions (near, far, single, Cg with the inputs M3) at 80 digits, and as
p(P_R + iP_I)/(K₀Pr) with the P_R, P_I it parses from the Lean files; and it compares ‖C‖²·c₀j⁴∏F with
p²ν^{2d}(n_R² + n_I²), with the families' lists parsed from the Lean files. Part 2 takes the sup of j²|C|/(|p|ν^d)
from `tail()`'s rational functions alone: every integer j in [2ν, 4000], 200 values of j up to 10⁹ and j = ∞, for
ν = 3..400, and a 401 × 601 grid of the region s ∈ [0, 1/3], u ∈ [0, 1/2]. Part 3 mirrors the Lean box checks in
exact fractions: each family's grid passes, the grid with four fewer boxes per side fails first at the control's row,
z1's 29 × 29 grid fails first at row 28, and each control box is bad with S′ and not with S. Part 4 checks that each
of the 267 statements of MustFail1135zk to zo is false at the point its docstring names, and that the true statement
holds there or its hypotheses fail.

Shared with the Lean proof: the transcription of the definitions, the polynomials P_R, P_I, n_R, n_I and F_c (parsed
from the Lean files, made by `gen_fam.py` from the same definitions), and in part 3 the design of the box evaluator
(corner bounds per monomial). Not shared: `tail()` and `route3_bound.py` (part 1's reference, part 2's sup), the
proofs of the identities and of the evaluator's soundness, and Lean's `ring`, `norm_num` and kernel arithmetic.

Results (numerical evidence). Part 1: largest relative differences to `tail()`, over the six families, of 1.52×10⁻³⁹
(transcription), 2.37×10⁻³⁹ (p(P_R + iP_I)/(K₀Pr)) and 2.02×10⁻³⁹ (norm identity), bound 10⁻³⁰. Part 2:

| family | sup of j²\|C\|/(\|p\|ν^d) | where | S |
| --- | --- | --- | --- |
| m2 | 0.4777670 | s = u = 0 (over ν = 3..400: 0.4735880 at ν = 400, j = ∞) | 0.56383 |
| m0 | 0.9130452 | s = u = 0 (over ν = 3..400: 0.9039395 at ν = 400, j = ∞) | 0.92291 |
| z1 | 1.0108132 | ν = 3, j = ∞ | 1.0454 |
| z0 | 0.9188072 | ν = 3, j = ∞ | 0.95300 |
| p2 | 1.0472282 | ν = 3, j = ∞ | 1.1776 |
| p1 | 2.5757156 | ν = 3, j = ∞ | 2.6324 |

ω = 3.82213589362. Part 3: the grids of 29², 13², 33², 21², 17² and 61² boxes pass; the grids with four fewer boxes
per side fail first at rows 23, 0, 28, 14, 12 and 56; at the control points j²|C|/ν^d is 0.47608983, 0.90939406,
1.0108126, 0.91880694, 1.047223 and 2.5757152, above S′ = 0.47, 0.9, 1.01, 0.91, 1.04 and 2.57. Part 4: 267 of 267.
The mutations: `defs` fails part 1 (transcription gaps 2.16×10⁵ to 4.7×10⁶) and part 4 (240 of 267), `ident` part 1 (z1's p(P_R + iP_I)/(K₀Pr) at 3.01×10⁻⁴) and part 4 (265 of 267), `S` part 2 alone, `K` part 3 (every family's grid fails) and part 4 (225 of 267), and `wit` part 4 (0 of 267).

Timing under the stop rule (each row theorem at most 10 min CPU, each family at most 2 h wall). A row theorem's CPU is
at most its file's: 103.71, 144.11 and 378.83 s user for the files of μ = ν − 2, ν and ν + 2 (29 + 13, 33 + 21 and
17 + 61 row theorems with the identities). The stop rule was posted at 17:05:50 UTC and the three files were committed
at 17:48 UTC, so no family took 2 h wall. No clause fired.

Scripts: `explore.py` (each family's denominator and numerator from `route3_bound.families`), `sups.py` (float sups
and the smallest grid the evaluator passes with S, in floats), `gen_fam.py` (the identities K₀·Cg·Pr = p(P_R + iP_I)
and the polynomials n_R, n_I, F_c in s, u, ω, from the Lean definitions with i a formal symbol; `gen_fam.json`;
`fams.pkl` holds `route3_bound.families`' output), `check_fam_pre.py` (gen_fam.json against fams.pkl, the float sup and
the evaluator in exact fractions), `gen_lean_fam.py` (the Lean text of each family), `ctl_pts.py` and `gen_ctl.py` (the
controls' rows and points, and `Route3SupCtl.lean`), `mkmustfail1135zk.py` (the review files, with `errs.json`:
`python3 scratch1135/route3d/mkmustfail1135zk.py scratch1135/route3d/errs.json` from lean/), `axcheck.py`, `mk_controls.py`, `edit_docs_d.py` (the
FORMAL.md and lean/README.md text: `python3 lean/scratch1135/route3d/edit_docs_d.py 78` from the worktree root; one
paragraph was re-wrapped by hand after it).

Failures on the way: `Fm0p.lean`'s `ω_ge` was ambiguous (two namespaces open) and left a goal; the files name
`Route3Sup.ω_ge`. `check_d.py`'s first run failed part 1: the transcription's terms of order 1/j cancel to order 1/j²,
which lost about 11 of 40 digits at j = 10⁷ (`diag_prec.log`: for m2 at ν = 3, j = 10⁷ the gap is 1.79×10⁻²⁹
at 40 digits and 7.85×10⁻⁶⁹ at 80). The cause was found before any change; the transcription now runs at 80 digits
and the bound 10⁻³⁰ is unchanged. Its comment at that line first said 14 digits; it was corrected to 11 after the logged runs (no code
changed). The first review run, before `lake build DSS`, stopped on unknown constants from a
stale DSS module; the logs here are from the run after the build.

Correction to `../route3c/README.md`: its `ci.log` row says 156 controls caught, but that log has 155 lines `control: ... caught`; the count also matched the summary line. The counts above match only lines that start with `control:`.
