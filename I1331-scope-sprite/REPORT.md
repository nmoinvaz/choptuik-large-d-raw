# REPORT: #1331 step 1, scoping note (branch wip/i1331-near-second)

Started 2026-12-26 09:04 UTC, finished 09:27 UTC by `date -u` (about 25 minutes of wall time on this sprite).

## Verdict

**Do it only after two things, and only to about one echo.**

- Step 2 (control on solution 1) can start at D = 20.043653 in double-double after one code change (initial data from a
  stored state). Growth over one echo there is e^(Δ/γ) = 86.16 (Δ = 2.111140, γ = 0.473754; two stored sources agree
  to 1e-12). One echo at 1% needs about 2.6e4 cells across the first slice, about 43 minutes per double-double run
  (assumed cost model).
- Step 3 waits for solution 2's growing modes near D = 20. They are stored at D 55, 65 (counts) and 50, 80 (roots),
  not at D ≤ 30. The task's premise "not known at finite D" is wrong above D 50.
- Step 4 is not worth doing with this code. A fixed grid resolves 2.9 echoes only at 1e5 cells (10 hours per run). It
  needs a regrid by e^(−Δ) after each echo.

## Branch wip/i1331-near-second, commits on 6ed19fb85

| commit | what |
|---|---|
| b48d53e58 | near_second_scope: add the echo-count and map checks for #1331 (`solver/matter/near_second_scope.py`) |
| d8b31e5fa | notes: add NEAR_SECOND (`notes/NEAR_SECOND.md`, 130 lines; the program gained the Δ₂ line at the control's D; `notes/README.md` and `SOFTWARE.md` indexes) |

Patches: `~/outnearsecond/patches/0001-*.patch`, `0002-*.patch`.

## Commands, exit codes, decisive lines

| command | exit | decisive line |
|---|---|---|
| `near_second_scope.py` | 0 | verdict number 86.15901237 (second way 86.15901237) |
| `near_second_scope.py --map` | 0 | map check Hp_combo, Hm_combo, a_constraint, g_tr, g_tt, g_rr: all 0 |
| `near_second_scope.py --map --mutate=map` | 1 | map check Hp_combo: NONZERO |
| `near_second_scope.py --mutate=gamma` | 1 | verdict number 82.44025356 differs from VERDICT_REF 86.15901237 |
| `near_second_scope.py --time` (numba venv) | 0 | ell_collapse.run A 0.075: status 0, wall 6.3 s, same as stored record: True; A 0.0848: 2.8 s, True |
| `near_second_scope.py --time-dd` | 0 | dd evolve, D 20.043653: 1.1 s (151 pts), 3.8 s (301), 14.2 s (600) |
| `ell_collapse_dd.py selftest --n=20000` | 0 | worst relative error 7.3e-32 (bar 1e-30) |
| the same with `--mutate=prod` | 1 | mul 1.1e-16, passed false |
| `ell_collapse.run(0.5, n=2, l=0, ...)` unpatched | 0 | central history is NaN (confirms LOW_D_BELOW.md 4.1) |
| `hp/delta_nodes.py 2 20.043653` | 0 | Δ 2.3132803245 |
| `wrap_prose.py --since 6ed19fb85` | 0 | 0 of 296 files gained prose lines over 120 |
| `proof_status_lint.py` | 0 | 0 lines listed |
| `check_links.py` | 0 | 2562 links checked, 0 broken |
| `make_doc_index.py write`, then `check` | 0, 0 | check: pass |
| `check_la_sites.py` (solver/proof) | 0 | 0 left, 0 stale exemptions |
| `check_csv_makers.py` | 0 | 635 tracked CSVs; I added none |

Logs: `~/outnearsecond/scope_final_*.log`, `scope_time.log`, `dd_selftest*.log`, `one_run*.log`, `dd_run*.log`.
The program needs no 80-bit `np.longdouble`. `--time` and `--time-dd` need numba and exit 2 without it. numba is not in
`~/venv`; I made `~/venv-numba` (uv, numba 0.68.1, numpy 2.5.5) beside it and changed no other environment.

## What is not done

- No evolution from a stored state (the code for it does not exist), no solution-2 modes below D 50, no eigenvector.
- No stored state was opened: I have no raw-data repository. The file names in section 4 come from CSV `source` columns
  and note text; the folder of the series-node states (`s2_D<D>_M33_J200_a0.08.npz`) is not named in the repository.
- The dd evolution jobs' own seconds (#1156) are not in the repository. My dd timings are from a coarse test case at
  r_max 10, A = 0.02 (status 2 at t ≈ 1.4), not a critical run.
- The truncation-seed model (10/cells)² and the cost model (3.8 s × (L₀/dx/1000)²) are assumed; the note says so. The
  decisive numbers (86.16 per echo, the 1.2e-3 ceiling on a₀) come from stored γ and Δ; the cell counts depend on the assumed seed.
- D 20.043653 is taken to be F411's "D 20.04" (D − 2 = 18.04); I did not see the job list.
- Prior work: nine WebSearch queries and two fetches. The fetched pages were summarized by the fetch tool; I did not
  read the papers in full. Liebling was read only as an abstract in the results.

## Anything wrong in the notes

- The issue says solution 2's finite-D modes "have to be computed": they exist at D 50, 55, 65, 80
  (`hp/data/second_solution_low_modes.csv`, SECOND_SOLUTION.md section 3). Only D ≤ 30 is missing.
- LOW_D_BELOW.md 4.1 gives the D 3.05 error of its fixed rule as −0.027; F393 gives "misses by 0.067". Not reconciled.
- `ell_collapse.py` at ℓ = 0 is NaN as shipped; the fix lives in a probe (`I1152-mac/probes/p2_evolve_l0.py`) that is not
  in this repository. The F396 and F397 job scripts are not here either.
- A_all_modes_shift.md says the spherical rates are in `data/modes_by_solution.csv`; the file is
  `solver/inner_conv/data/modes_by_solution.csv`.
- `second_solution_low_modes.csv` row D 80 says the double-double count is invalid while SECOND_SOLUTION.md section 3 lists
  the pair 2.2256 ± 0.8877i for D 80 as "roots only": consistent, but easy to misread as a count.

## Proposed entry for notes/LIT_REVIEW.md (not applied)

> **Evolutions near multiply unstable critical solutions (searched 2026-12-26, #1331).** Liebling, Phys. Rev. D 58,
> 084015 (gr-qc/9805043): a complex field's CSS solution has more than one unstable mode and one family of data reaches
> it (read: abstract). Bizoń, Chmaj and Schmidt, gr-qc/0608102: 5D vacuum Bianchi IX model, two-parameter tuning (p*
> bisected for each a, then a* bisected), a DSS attractor with two unstable modes (Δ₂ ≈ 0.395, λ ≈ 6.67 and 6.03), one
> example tuned to about 1e-26 in quadruple precision (read: page via fetch; no echo count or grid on it). Gundlach,
> Hilditch and Martín-García, arXiv:2507.07636, Sec. II.6: "there could also be more than one type II critical solution
> for m = 0, although this has not been observed" (read: first 100 000 of 317 589 characters). Nine queries found no
> evolution near a second DSS solution of the real massless field and no multi-parameter tuning for one. To read in full
> before any claim: Liebling, Bizoń et al., the rest of the review.

## Proposed findings row (status: numerical evidence)

`Near the second echoing solution a collapse can be followed for about one echo: at D 20.04 solution 1 grows by 86 per echo (stored Δ, γ), the grid's truncation error (assumed (10/cells)²), not roundoff, sets the seed, and one echo at 1% needs about 2.6e4 cells (43 min per double-double run, assumed). Solution 2's modes are stored only at D 50 to 80 and ∞ (numerical evidence), not at D ≤ 30.`

(about 390 characters)

## Proposed issue comment on #1331

Step 1 done: `notes/NEAR_SECOND.md` and `solver/matter/near_second_scope.py` on branch `wip/i1331-near-second`.

Verdict: do it only after two things, and only to about one echo.

- Control on solution 1 can start at D = 20.043653 (F411's D, stored state `up2_D20.0437.npz`) in double-double once the
  evolution reads a stored state. Growth per echo there is 86.2, so the added amplitude must stay between the truncation
  error and 1.2e-3. One echo at 1% needs about 2.6e4 cells (43 minutes per run, assumed).
- Solution 2's growing modes are stored at D 50, 55, 65, 80 and ∞, not at D ≤ 30. They must be computed near D = 20
  (`hp/second_low.py`, local machine, form-S state; no finite-D eigenvector program found) before step 3.
- A search in three parameters needs a grid that follows the echo. Not worth it with the fixed grid.

| scenario | expected |
|---|---|
| solution 1, D ∞ | 26.8 per echo; 10.5 echoes from 1e-16 |
| solution 2, D ∞ | pair 2.2070 ± 1.1874i, 27.2 per echo, 1.78 rad per echo; 10.5 echoes |
| solution 2, D 55 | pair 2.2368 ± 0.7637i, 55.5 per echo |
| solution 1, D 20.04 | 86.2 per echo; 7.7 echoes from 1e-16, 16.0 from 1e-32 (roundoff only; the grid decides) |
