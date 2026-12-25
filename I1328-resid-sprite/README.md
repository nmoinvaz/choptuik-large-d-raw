# I1328-resid-sprite: logs and JSON of rt_shoot_check_hp.py on the five RT shooting states

Machine: sprite (Fly, 8 cores), t5's task agent. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1328 (and #1195).
Script: solver/rt/rt_shoot_check_hp.py of branch wip/i1328-residual (the last commit before this folder was made).
Input states: in `states/`.

* `<state>.log`, `<state>.json`: the final runs (final.sh, exit codes in final.status). `*_vary.*`: the same with --vary=1.
* `ctl_*.log`: the controls (mut2.sh; ctl.status). `mut_*.log`, `old_try/`: earlier versions of the script, kept.
* `forecast.md` (written before any run), `bar.md` (the bar, fixed before d40_old was run), `eq5_paper.txt` (the paper's Eq. (5), from the HTML).
* `table.py`, `table2.py`: the numbers of notes/RT_RESIDUAL_HP.md from the JSON files.
* `pair/`: the two states that test the constants of D (made on dh610 with `rtshoot newton`, logs `q_new_u.log`, `q_new_l.log`): `new.rts` by a build with the
  constants in full precision, `old.rts` by one with them in double-double; `ctl2/`: the check of both and its controls (sprite4).
* `states/`: the five input states. The conclusions about `d40_old` and `d40_new` in REPORT.md are replaced by notes/RT_RESIDUAL_HP.md.
