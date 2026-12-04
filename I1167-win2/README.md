# I1167-win2: step 5 subset of the cross-platform CI test, la.py guard checks (win2)

Machine: win2 (Windows 11, x86-64), runner t2b. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1167
Pull request: https://github.com/nmoinvaz/choptuik-large-d/pull/1170 (branch `wip/i1167` of choptuik-large-d, from origin/main e423f283).

Three parts: `check_la_sites.py` in the Lint workflow, a cross-platform bit test of a fast step 5 subset (`.github/workflows/bits.yml`),
and a conditioning guard in `solver/proof/la.py`. Python 3.14.10, numpy 2.5.4, python-flint 0.9.0, FLINT 3.6.0 (venv-main1157).

Folders and files:

- `subset-HEAD/`: the CI subset (`step5_run.py 1,4 --only=...`, 6 steps, 2.5 min) at the branch with stage 4 and before the guard
  (commit 07a384fa). `subset-final/`: the same at the branch head with the guard (b1d97308). Their outputs have the same digests.
- `subset-planted/`: `ci_cover_ray` and `ci_cover_row11` with `STEP5_PLANT_ULP=ci_cover_row11` (one float leaf of row_11.json one ulp up).
  The comparison with `subset-HEAD` exits 1 and names the file. `superseded_planted_qr50_no_effect/` (`DETLA_LA_PERTURB_QR=50`: the M = 1
  ray and row do not change, one ulp of one Q entry is absorbed by arb's rounding of radii) and `superseded_planted_ray_input/` (the
  planted leaf was an input of the next step, which failed) are kept.
- `lint/`: the two `lint.yml` steps' commands, extracted from the workflow and run here as written.
- `audit/`: DETLA_LA_COND_LOG of 23 commands at the call sites of la.inv and la.solve (one tsv per command: function, n, cond, rtol,
  mode, caller), `_exits.txt`. `tools/audit_cmds.txt` lists the commands.
- `ab/`: the same 25 commands in a work copy of main e423f283 (A, no guard) and of the branch head (B, guard): `ab_compare.out` (stdout of
  each command and each written file), `out_A/`, `out_B/`. Three differences, all wall-clock keys (`time`, `sec`).
- `checks/`: `check_numbers.py --selftest` and plain, `check_links.py` and its selftest on the branch head; the first push's Lint failure
  (the selftest controls of check_la_sites.py named the old text of the call sites); `guard_control_plan_default_rtol.txt` (the guard
  fires on the M = 5 plan at the strict default, exit 1, and passes at the M = 3 centre).
- `ci/`: the logs of the green Bits and Lint runs at 322bda6a, the failed Bits run of b1d97308 (the Windows README recorded another
  fixed_point_M.py hash: `git archive` under core.autocrlf=true wrote CRLF), the pull request body.
- `tools/`: the scripts that made the folders (`run_subset.sh`, `cmp_dh.py`, the call-site audit's `audit_*`).

Compared with dh370's step 5 run at ba59bd7a (`I1158-dh370/step5`; `step5-main` does not exist in the raw repository): `cmp_dh.py`.

Part 4 (la.py's double-double path on multidouble 6.7.0, PR https://github.com/nmoinvaz/choptuik-large-d/pull/1171, branch `wip/i1167-dd`): `part4/`

- `part4/checks*/`: the selftests, the scan, `check_numbers.py --selftest` and `check_links.py` at the head (checks: first head, checks2: after the
  rebase onto main 56a57533, checks3: the final head 2e4f6641), `gamma_free_fit_la_md670.out` (the two gamma checks in the multidouble 6.7.0 venv).
- `part4/audit/`: `fit_audit.py` logs of the unmoved scripts of main (gamma_compare, values_table, lowD_max, dd_fits, rational_fit, fit_gamma,
  fit_inf): one line per numpy lstsq or polyfit call with its condition and its float64 error against la.lstsq; the other scripts' logs are
  empty (they need arguments, raw data, hpkernel or the ecc data, which this machine does not have).
- `part4/outputs/`: each moved script's output before and after (`gamma_compare_old/new.txt`, `vt_*`, `lm_*`, `ddf_*`), `gamma_fit_old_new_mpmath.txt`
  (numpy, la.lstsq and mpmath at 60 digits on lam_inf - 2 and its error), `dd_explore_planted.txt` (the planted problems; its `cond1` column
  is mpmath's entrywise 1-norm of the matrix, not the induced one that la.cond1 and the selftest use).
- `part4/subset-dd/`: the CI subset with the new step `ci_la_dd` on win2 (venv-md670: multidouble 6.7.0 at 6c4ca488, built here in 156 s).
- `part4/tools/`: the scripts.

fit_audit sweep of the other 241 fit scripts (t5's order of 4 Dec 2026, #1167): `fitaudit/` (README first).

the fits of css_fit, near_amp and pade_twin_peak on la's double-double path, and the five failing self-checks (t5's order of 4 Dec 2026, #1167): `fits/` (README first).

hp/stall_margin.py's selftest made deterministic and its bar set by a rule (t5's order of 4 Dec 2026, #1167): `stall/` (README first).
