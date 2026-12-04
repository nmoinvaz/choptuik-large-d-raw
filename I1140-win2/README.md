# I1140-win2: profile_s.py's X_0 term under --dmat hp: the check, its control, and the hp80 runs of #1126 rerun with the fix

Machine: win2 (Windows 11, x86-64), runner t2b. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1140
Code: branch `wip/i1140` of choptuik-large-d (from origin/main 9fa7999c), `solver/factored_s/profile_s.py` and `notes/FACTORED_FORM_S.md`.
Python 3.14.10, numpy 2.5.4, mpmath 1.3.0 (venv-md670). mobius_mp.py from `wip/large-d-inner` (326ed1a9 and the branch tip, md5 in `tools/mobius_mp.md5`).

- `checks/x0check_dps100.out`, `x0check_dps80.out`: `profile_s.py --x0check` on a synthetic state (M 8, D 250, a 2, 5 orders): hp's X_0 row with the term
  1e-101 (100 digits) and zero (80 digits) relative, without it 1e-58.8; exact matrices pass.
- `checks/D1000_with_term_ks12.out`, `D1000_mutate_de1.out`: the D 1000 state (I1098-mac-a, 12 orders, 80 digits): residual 1e-80.9 with the term, 1e-57.4
  without it (`--mutate=de1`, exit 1), the bar 1e-65.
- `checks/profile_s_planted*.out`, `b0_planted*.out`, `js_planted.out`: the planted checks of profile_s, band0_s and join_s with the change (all as before:
  the two --mutate controls exit 1). `check_numbers_selftest.out`, `check_links*.out`, `check_la_sites.out`.
- `runs/new/`: the six hp80 states of notes/FACTORED_FORM_S.md (D 1000, 2000, 4000, 8000, 10000, 20000s) through `band0_s.py --K 230 --hmob 1 --dps 80
  --two_pi dd --dmat hp` and `join_s.py --fref F --held H` (the commands of I1126-mac/join/jobHP.log), with the fix: logs, records, `_A0.npz`.
  `runs/old/`: D 1000 with main's profile_s.py, which reproduces I1126-mac/join/D1000_hp80.json to the last digit.
- `checks/join_stored_old_new.txt`: the join misfits (log10 per field) stored, old and new. Only D 8000 moves at the quoted two decimals
  (p -59.93 to -59.92, m -59.75 to -59.74, c -58.66 to -58.62); D 1000, 2000, 4000 move by at most 1.5e-3, D 10000 and 20000 not at all; every verdict is the same.
  The series' orders move by 1e-57.4 (X_0) and 1e-58 to 1e-59 (the rest) of themselves; band0's k_0 and tails are unchanged.
- `tools/`: `run_one.sh`, `run_all.sh`, `launch.cmd`, `compare.py`.
