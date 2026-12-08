# I1225-dh370: pilot solves of the DSS critical solution at complex D (dss_c.py) against the cut formula's continuation

Machine: dh370 (Linux, float64 numpy, 2 threads, nice 10).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1225
Code: branch wip/i1225-complexd of nmoinvaz/choptuik-large-d, `solver/complexd/`; the files below were made by the
commits up to b6d20b1a.

- `states/`  converged real-axis states at D = 10 (`base_N<N>_D10.npz`: z, D, N, Delta; N = 24, 32, 48, and N 64, which
  is the N 48 state re-solved at N 64, floor 2.2e-8) and `last_N48.npz`
- `march/`   the march's per-point records and states
  - `march_N48_plain.jsonl`, `march_N48_shifted.jsonl`: the issue's step rule (Newton from the last solution, halved
    once): both fail at Im D 0.25 and 0.125
  - `march_N<N>_plain_adaptive*.jsonl`: the sub-step march (tangent seed). `_adaptive.jsonl` is the Im march at Re D 10
    (N 32 and N 48 reach 10+2i; N 64 fails at each of its five sub-steps, down to Im D 0.0078125), `_re20.jsonl` and
    `_re5.jsonl` the Re legs at Im D 1. One line per solve: D, Delta, the formula's Delta_f (25 digits), the difference,
    the Newton history, the status
  - `march_N48_real_to13.53125.jsonl` and `march_N48_real_to13.53125_D13.5312_+0.npz`: the real-axis march to
    Re D 13.53125 and the real-axis solve there (the offset of the N 48 complex point)
  - `march_N32_real_to5.jsonl`, `march_N48_real_to5.09375.jsonl`, `march_N48_real_to5.jsonl` and their `_D5_+0.npz`,
    `_D5.09375_+0.npz` states: the real-axis solves at Re D 5 (N 32, N 48) and Re D 5.09375 (N 48, the last point of its leg),
    the offsets of the Re D 5 leg; the `realfinal` record is the solve at the leg's RK counts
  - `march_*_D<re>_<im>.npz`: the marched complex states (z, D_re, D_im, N, Delta_ref)
  - `refine_c.jsonl`, `refine_c_N72_*.npz`: the N 48 to N 72 re-solves, none of which converged to the floor level of N 48:
    10+1i ends at max|F| 6.1e-5; the real 10+0i ends at 2.9e-5 (cut 1e-9) and 9.5e-6 (cut 8e-13, the state saved).
    The run at 10+2i was stopped after four iterations (log only, no record, no state)
  - `march_N72_plain_adaptive.jsonl` is empty: that run was stopped before its first record
- `tables/`  the post's tables, made by `march_table.py` (`table_N48.md`, `table_N32.md`) and `leg_compare.py`
  (`leg_re20_N48_vs_N32.md` with `--tol_interp 1e-5`, `leg_re5_N48_vs_N32.md` with `--tol_interp 3e-3`: the N 32 leg
  is coarse, its cubic's error is in the last column) from the files in `march/` and `states/`
- `logs/`    stdout of every run, including the failed ones (`*_failed.log`), the diagnostics (`diag*`) and the start and
  end times of the queued chains (`chain*_start.txt`, `chain*_end.txt`); `real_N32_5.log`, `real_N48_5.09375.log`,
  `real_N48_5.log` are the real-axis marches, `check_real_*.log` the first run of `check_real_axis.py` at the three
  states (its (a), (b) and (e) fail at N 48, D 5 because the reference was dss.py at the state's Delta, not at the
  Delta_ref of the counts), `check2_real_*.log` the run after the check was changed to take dss.py at the counts of
  Delta_ref
- `scripts/` the queue scripts (`chain*.sh`) that ran the jobs one at a time; `chain_after_re20.sh` and `chain2.sh` to
  `chain8.sh` were stopped and replaced while running, as the logs show; `chain9.sh` (the N 32 Re legs), `chain10.sh`
  (the real-axis marches), `chain11.sh` and `chain12.sh` (the checks at them) ran to their end
