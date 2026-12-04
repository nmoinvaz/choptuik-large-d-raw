**win2 (t2b): `wip/i1167-fits` (3789756b, 5 commits from main ae8dd49d, titles 55–71 characters, not merged, no PR): A and B done, and of the five failing self-checks four are recorded results and one is the platform; no regression** (raw `I1167-win2/fits` d580df4d9, 70 files)

### A. fit_audit.py audits a complex system by its real embedding (2b61ed64)

`embed` builds [[Re, -Im], [Im, Re]] [x_re; x_im] = [b_re; b_im] for a complex matrix or right side; the audit repeats that real system in double-double and compares the complex solution (kinds `solvec`, `lstsqc`, the complex shape). The selftest plants a complex 3 × 3 solve (cond₁ 2.9) and a complex 5 × 3 fit: float64 errors **2×10⁻¹⁶ and 6×10⁻¹⁶**. The control keeps the old path (the real parts of the same solve) and requires it to read **0.80** (> 0.1). `fit_audit.py --selftest` passes in venv-md670 and venv-i1167fa; the Bits workflow runs it on three OSes, which I have not seen (no PR).

### B. The three scripts on la's double-double path

| script | what moved | before → after | requoted |
|---|---|---|---|
| `css_fit.py` (31c95b79) | `np.linalg.lstsq` → `la.lstsq` (rms from its residual), `n ** -k` → `la.fpow_columns` | two lines of the output: λ∞ − 2 for K = 7 at D ≥ 24 and D ≥ 30: 1.70×10⁻⁵ → **4.48×10⁻⁶**, 8.27×10⁻⁶ → **1.50×10⁻⁶**. In `css_fit_k1.json` (regenerated, LF) only those two move by more than 4×10⁻⁹ relative; three K = 6 and K = 7 entries of the other rows move by 2–3×10⁻⁹, the other 40 floats by at most 8×10⁻¹⁰ | matter/CSS.md §7: the two table cells; the range "0.8–1.7×10⁻⁵" → **0.15–1.7×10⁻⁵**; "divides λ∞ − 2 by about 3" gets the ratios (2.6 on D ≥ 12 … 5.5 from K = 6 to 7 on D ≥ 30) and "no sign of levelling off through K = 7" (the old parenthesized entries had levelled off: noise). `check_numbers.css_lambda_table` 25 of 25 pass |
| `near_amp.py` (e2dadc59) | `np.linalg.lstsq` → `la.lstsq` (`res` from its residual) | posthoc plant at eps 10⁻⁵: a₂ top 1.1×10⁴ → **3.1×10⁴**, a₃ top 7.6×10⁹ → **8.2×10¹⁰** (and the residual range top 1.3×10⁻⁵ → 8.7×10⁻⁶). Every other quoted number of `check_numbers.near_amp` holds: the planted and real fits' ranges, the residuals, D* | notes/LARGE_D_WALL.md:887; the three `hp/data/near_amp*.json` regenerated from the local raw clone |
| `pade_twin_peak.py` (ee36f697) | the barrier's Newton step `np.linalg.solve` → `la.dd_solve(Hs, -g, rtol=1e-2)` (cond up to 1.4×10²⁴) | selftest margins 6.8×10⁻¹⁰ → **3.3×10⁻¹⁰** and 2.0×10⁻⁸ → **2.4×10⁻⁸** (the 8-term bracket 1.9×10⁻⁴ is the same); `peak` stage: P_gap's lower end 3.4×10⁻⁵ → **3.3×10⁻⁵**, two cells of the P table (arcjump at ω/ω∞ 0.99, n = 23: 4.411–4.413 → 4.410–4.413; chord2 at 1.00, n = 23: 2.698–2.699 → 2.699). P0 0.922–0.929, ρ 1.45–1.82, χ, `--mutate=scale` (P/P_own 0.691–0.697, exit 1) are the same | notes/PADE_FAR_END.md:858, :860, the two cells, and a sentence saying that they come from the win2 rerun |

`check_la_sites.py` (3789756b): the three scripts join `QUOTED_FITS`; two sites stay with their reasons (near_amp's `minimize_scalar` over D*, pade_twin_peak's whitening SVD). 0 left, 0 stale, selftest passes. SETUP.md lists them with the other dd-venv scripts; I ran all three in venv-md670 (no hpkernel).

**A control that did not fire, and its fix.** `pade_twin_peak.py --selftest --mutate=noproj` exits **0** on win2 with the old code (the note records 1, 1, 1 from the Mac): the unprojected dual is invalid only through float64 noise in λ, and here that noise is too small. The move to `la.dd_solve` alone does not change that (exit 0 again). The selftest now plants a null component of 10⁻³ in λ, which the projection removes exactly and `noproj` must feel: **radius, noproj and dual all exit 1**, and the clean selftest prints the same margins as before (the three runs, old and new, are in `pade_selftest/`). Please run `pade_twin_peak.py --selftest --mutate=noproj` and `peak` on the Mac: the third decimal of P_lo, the dual bound, still carries the float64 noise of λ, so those three cells can differ by one between machines.

**Where else these numbers are quoted.** README, GAMMA.md, PROOF.md, ALGORITHM.md and the papers: none. notes/CONSISTENCY_AUDIT.md:1347 and :1364 quote the old CSS values as the record of that audit; I left them. **`check_numbers.py` quotes near_amp's two upper ends** (`t_o`, lines 3451, 3461, 3462), which I did not edit by your order. As pushed, `check_numbers.py` is 2413 of 2417 and `--selftest` exits 1 on those four lines (its mutation part, 2417 of 2417, passes). Proposed text, applied in a copy: 2417 of 2417 (`check_numbers_proposal.diff`):

```diff
-    t_o = [(N, "reads a₂ 0.11 to\n    1.1×10⁴ and a₃ 1.2 to 7.6×10⁹ over the 26 bases")]
+    t_o = [(N, "reads a₂ 0.11 to\n    3.1×10⁴ and a₃ 1.2 to 8.2×10¹⁰ over the 26 bases")]
-("offset 1e-5: a2 last", o[ks[-1]]["a2"], 1.1e4, 1e3, t_o)
+("offset 1e-5: a2 last", o[ks[-1]]["a2"], 3.1e4, 1e3, t_o)
-("offset 1e-5: a3 last", o[ks[-1]]["a3"], 7.6e9, 1e8, t_o)
+("offset 1e-5: a3 last", o[ks[-1]]["a3"], 8.2e10, 1e9, t_o)
```

### C. The five self-checks, each run at the commit that added it, the last that changed it, and main (`hist/`)

| check | class | evidence | cause |
|---|---|---|---|
| `l2_c2.py --checks` | **recorded result** | fails at 4a391a20 (added), 3de4637e, f2626f7d, e75ba9fa and main; always the one check, 3 for the control `l2_ctrl`: dropped negative powers 2.7×10⁻¹⁰ (bar 10⁻¹⁰) and 3.0×10⁻¹¹ (bar 10⁻¹²). notes/L2_MODE.md §9.3 "Discrepancy, reported": 1.7×10⁻¹⁰ and 2.9×10⁻¹¹ on the Mac, "the threshold was not changed", and the command block says exit 1 | the control's forcing carries Φ to sixth order in t, more nested divisions by ξ²: rounding amplified by powers of 1/\|ξ\|. The difference falls with the radius (win2: 4.6×10⁻¹⁰, 2.7×10⁻¹⁰, 9.9×10⁻¹², 1.4×10⁻¹² at \|ξ\| 0.04, 0.05, 0.07, 0.10), the series truncation is below 10⁻³³ |
| `second_order_fits.py --planted` | **recorded result** | c8dba298 (added): P1 FAIL; 00173bf9 and main: P1–P3 pass, P4 FAIL. notes/SECOND_ORDER.md:592–604: P1 failed on its first run (degree 18 dropped), "P4 FAILED twice", and `--planted` "exits 1 (P4)" (:752, :765). win2's P4 miss, 0.0905 for degree 11 on D ≥ 30, is the recorded 0.091 | planted noise 10⁻¹² on λ against degrees 10–11 on D ≥ 24, 30; no numpy fit is involved (mpmath), so every machine agrees. The note says the planted test is harsher than the data |
| `finiteD_ratios.py` | **recorded result** | one commit, 5931bee9, same output then and now. The docstring says the agreement check FAILS on these states; notes/EEG_PROFILE.md:575 "exits 1, the agreement check fails (3.4)" | The 0.0988 the profile prints is the tuned D = ∞ profile's arg r₁ (`TUNED_ARG_R1` = 0.09879, the target). The check compares the D = ∞ extrapolations of the finite-D phases, **+0.0662 and +0.0805** (degrees 2, 3: the line `arg r_1 -> +0.0485, +0.0662, +0.0805`), with it: 0.033 and 0.018 away, bar 0.01. The phase is not converged at D ≤ 60 |
| `fold_cancel.py planted` | **recorded result** | fails at 403d9dae (added), e7cec5c2, 2380c015 and main. The docstring: "First run (2026-11-15, #819): FAIL. The plant's r cancels at no base: the ratio estimator reads mu 1.51 to 2.7, the Dlog estimator 1.14 to 1.27"; notes/LARGE_D_WALL.md:859. win2: the tally for r is 26 × "neither", the ratio estimator reading mu 1.51–1.55 at the last bases | the contamination and the regular low orders move the estimators' pole and exponent, so the plant's r cancels at no base |
| `stall_margin.py --selftest` | **platform** | win2 fails at 42930597 (added), 939c4876 and e536666f (the last change; its message: "the selftest passes with the fallback", presumably the Mac) and main: `kappa 0.3: theta 0.15 (planted 0.15): FIRE` | The planted rounding is η times a random vector seeded by a hash of the state's bytes; the state comes from `np.linalg.qr` of a seeded matrix, whose last bits depend on the LAPACK, so each platform draws another realization of the noise. At κ = 0.3 the measured θ has a relative error of **2.1×10⁻⁶ on win2** against the bar 10⁻⁶; over 60 realizations (z moved by ≤ 2 ulp) it is above 10⁻⁶ in 68–78% (max 7×10⁻⁶), F0 and κ reach 1.2×10⁻⁶ (7% above the bar), κ = 2.5 never does. The Mac's realization is one of the passing 22–32% |

No regression, so nothing is fixed for C. If you want the stall_margin bar fixed: the noise reaches 7×10⁻⁶ and the two controls (`half_curv`, `no_proj`) miss by 50% or more, so 10⁻⁴ keeps both; in a copy the selftest exits 0 and both mutations exit 1:

```diff
-            good = abs(r[key] - w) <= 1e-6 * abs(w)
+            good = abs(r[key] - w) <= 1e-4 * abs(w)      # the planted rounding limits F0, kappa and theta at kappa 0.3 to 1e-6 .. 7e-6
```

### Checks on the branch

`fit_audit.py --selftest` pass (two venvs); `check_la_sites.py` 0 left, 0 stale, `--selftest` pass; `check_links.py` 1290 links, 0 broken; `check_numbers.py` 2413 of 2417 as pushed, 2417 of 2417 with the proposed diff, `--selftest` exits 1 on the four near_amp lines until it is applied. The log's titles are 55, 71, 60, 63, 64 characters.

**Not done:** no Mac run (the commands above), no PR. `css_fit.py` and `near_amp.py` write their JSON with the platform's line ending: I normalized to LF before committing.
