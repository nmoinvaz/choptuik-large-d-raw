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
