# I1167-win2/fits: the fits of css_fit, near_amp and pade_twin_peak on la's double-double path, and the five failing self-checks (t5's order of 4 Dec 2026, #1167)

Machine: win2 (Windows 11, x86-64), runner t2b. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1167. Branch `wip/i1167-fits` of choptuik-large-d (5 commits from
origin/main ae8dd49d; the head is in the #1167 comment). venv-i1167fa (multidouble 6.7.0 and hpkernel 0.1.0: see `I1167-win2/fitaudit/venvs.txt`), venv-md670 and
venv-main1157 for the checks. The raw clone D:\choptuik-large-d-raw was read, not changed.

- `css/`: `css_fit.py` before (`old_float64.out`) and after (`new_la.out`) the move: the printed output differs in two lines (the K = 7 entries at D >= 24 and D >= 30);
  `css_fit_k1_new.json` is the regenerated file (LF).
- `near_amp/`: the three modes (`planted`, `real`, `posthoc`) before (`old_*`) and after (`new_*`) the move, outputs and JSON, on the local raw clone. The old run does
  not reproduce the stored JSON either (float64 fits off by order 1 differ between machines: largest relative difference 0.11 at a noise-level entry).
- `pade/`: the `peak` stage before (`old/`) and after (`new/`) the move (`peak.txt`, `peak_plants.json`, 24 and 25 minutes), and `--mutate=scale` (`old_scale/`,
  `new_scale/`, exit 1 as required); `pade_selftest/`: the selftest and its three mutations, old code (`old_*`) and new code (`new_*`): the old code's
  `noproj` exits 0 on win2 (the control does not fire), the new code's exits 1 (a planted null component of lambda, 1e-3).
- `compare_all.txt`, `compare_all.py`: the reruns against the stored numbers (css JSON, near_amp JSON and the quoted a2 and a3 ranges, the peak tables of
  notes/PADE_FAR_END.md: quoted / old code / new code).
- `hist/`: the five self-checks, each at the commit that added it, the last commit that changed it and main: `<check>_<commit>.txt` with the exit status at the end.
  `hist_runs.log`. `stall_noise.py`, `stall_noise.txt`: stall_margin --selftest's errors over 60 realizations of its planted rounding.
- `checks/`: `fit_audit.py --selftest` (venv-md670 and venv-i1167fa), `check_la_sites.py` and its selftest, `check_links.py`, `check_numbers.py` and its selftest on the branch
  (2413 of 2417: the four near_amp lines that quote a2 and a3, whose hard-coded values are in check_numbers.py, not edited by order).
- `check_numbers_proposal.diff`: the edit of check_numbers.py that makes it 2417 of 2417 again (applied in a copy, not on the branch).
- `tools/`: `runbg.py` (below-normal launcher), `hist_runs.py`.

Pade runs: two jobs at below-normal priority beside D 100000.
