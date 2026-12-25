# I1328-dh170: the walk of rtshoot on multisolver's continuation driver, first solution from D 6 to D 3.0000056

Machine: dh170-fedora (4 cores, 8 threads; every run at nice 10 with 3 threads, beside other jobs, so the times are
upper bounds). The solves at 192 and 256 points below D 3.0000073 ran on dh610-fedora and dh370-fedora with 6 threads.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1328

Results: notes/RT_LOW_END.md, notes/LOW_D_LIMIT.md, solver/rt/rt_low_end.csv and solver/rt/data/rt_values.csv in the
main repository. Code: branch `wip/rt-walk`, `solver/rt/shoot` (profile quick, native); its commits up to c36b4450f came
into main with 80e88517b under other hashes.

| file | what |
|---|---|
| `walks_logs_scripts.tar.xz` | `walks/` (one folder per walk with its walk.csv), `logs/`, `scripts/`, `sig/`, `tab/`, and the logs and scripts of `dh610/` and `dh370/` |
| `states.tar.xz` | the states of the walks on dh170 |
| `states_dh610_dh370.tar.xz` | the states at 192 and 256 points and dh370's walks |
| `states/` | the states near the minimum of Delta, and the three points solved at 256 points beside their 192-point states |
| `low_end/` | `mk_low_end.py`, which made solver/rt/rt_low_end.csv from these logs and states, `scoutrows.txt` (dh370's and dh170's rows at 128 points) and `walk_eps2.csv`, `walk_eps3.csv` of the other walk (sprite2). Its paths are those of the machine it ran on |
| `m256_*.log` | the three solves at 256 points. rtshoot exits 1 and prints NOT SOLVED there: the constraint is under 1e-3 but above 1000 times the top quarter of harmonics |
| `scoutmu3_walk.csv` | the walk at 128 points from Delta 2.631 to 2.987, a predictor only (constraint up to 3.9) |
| `b22.log`, `t9.log`, `rate.log` | D 3.00125, 3.0015 and 3.00175 at 128 points and the later checks; the driver's tests on multisolver d708a6d with ten planted faults, all caught; Newton's contraction by end nodes |

| binary | commit | runs |
|---|---|---|
| rtshoot3 | 6bd7baaea | `w64/`, the node and M tests at D 3.05 (`l1.log`) |
| rtshoot4 | cf14f3dca | `lowB/` (D 3.0475 to 3.003), `lowC/`, `lowE/`: no constraint gate in the binary, applied by `lowwalk2.py` after each leg |
| rtshoot5 | 270d5c99e, 128 points compiled in | `decide.py`, `nodes.py`, `lowD/`, `f_*/`, `sA/`, `sB/`, `sC/` |
| rtshoot6 | 58f980a97, 128 points compiled in | `lowF/`, below D 3.003 in D, ended by hand at 3.00251171875; `rate.py` |
| rtshoot7 | 89e3699c8, only 96 and 128 points | `v_eps/`, `v_D/`, `lowG/` (3.0025 to 3.001 at M 96, checks at M 128), `lowH/` 3.00085 |
| rtshoot8 | 0c6d54b73, 64 to 192 points | `lowG/M192_D3.001.rts`, `lowH/` below 3.00085, `lowI/`, `e_placed/`, profiles of solution 2 |
| rtshoot9 to 11 | the profiles and `sigma` | `fine*/`, `sig/`, `scout1/`, `scout2/` (M 128 in D) |
| rtshoot14, 15 | a7db7b74d, 8ba85defb | `muwalk2/`, `fixmu/`, `scoutmu/` (the walk in mu); M 192 on dh610 and dh370 |
| rtshoot16 to 18 | cc96af309, cf211a149, c36b4450f | `scoutmu` and `scoutmu2` of dh370, `scoutmu3/`, `sig/d_*` (determinant's sign), M 192 and M 256 at fixed mu |

In `walks_logs_scripts.tar.xz`:

- `*/walk.csv`: one row per point taken. `constraint` is its largest value at the nodes, `top` the top quarter of the
  harmonics over the largest, `centre` and `cone` the last terms of the two end series. The values are iterates with
  |F| below 5e-28 (2.5e-23 for the walks in mu), not enclosures.
- `logs/b4.log`, `b6.log`, `b7.log`, `b11.log`, `b12.log`: the walks with the old values and the other M beside them.
  `lowB/m96.csv`: M 64 against M 96. `refs.csv`: the old values compared with.
- `logs/b11.log`: M 96 against M 128 at D 3.00621875 and 3.00490625. Its two lines with moved nodes solved nothing (the
  moved state met the tolerance); the real test, from a period set off by 1e-10, is at the head of `b12.log`.
- `logs/f_control.log`, `f_check.log`, `f_default.log`: a step of 0.1 from D 3.53125 to a root that breaks the constraint.
  The control takes it, the gate refuses it, and the default stops it earlier by the slow rule.
- `logs/sA.log`, `sB1.log`, `sB2.log`, `sC.log`, `b5.log`: a walk that raises M, unbroken, and killed after its third point
  and resumed; `sC` is resumed with another step, the control.
- `logs/t*.log`: the driver's tests with planted faults. `scripts/`: every script named here.
- `v_eps.log`, `v_D.log`: D 3.003 solved again from the same five points with the predictor in sqrt(D-3) and in D.
- `up192/`, `logs/b19.log`, `logs/b20.log`: states of the other walk (sprite2, `from_s2/`, converted from W to omega_1)
  solved again at M 192. The constraint here is in omega_1's units: that of the other walk's logs is eps times it.
- `lowG/`, `lowH/`, `lowI/`: the walk in sqrt(D-3), through the minimum of Delta near D 3.00115. `logs/b14.log`,
  `b17.log`, `b20.log` hold the values at M 128 and 192 beside those of the walk.
- `rate.log`: the first contraction of Newton's method with the f64 Jacobian by M, end nodes and end columns.
  `e_*.log`: the step refused after a raise to M 96 with the end nodes at 0.1 and 0.8, and the same with other ends.
- `peak1.csv`, `peak2.csv`: the peak of omega_1 of the first and the second solution (`rt_peak.py`), from the states on
  the nodes of `fine.sh`. `s2/` in `states.tar.xz`: the second solution's states, copied from dh610 `out-rt192`.
- The states on dense nodes (`fine*/` on dh170, for rt_peak.py, rt_rest.py and rt_sizes.py) are not here. `scripts/fine.sh`,
  `fine6.sh` and `dense7.sh` make them from the states of `states.tar.xz`.
- `states/`: the states near the minimum by walk and M. `states.tar.xz`: all others.
- `walks/scout1/`, `scout2/`, `scoutmu/`, `scoutmu3/`, `dh370/scoutmu/`, `dh370/scoutmu2/`: the first solution below eps 0.00262
  at 128 points, eps = sqrt(D - 3); the walk in mu from Delta 2.357 on. In `dh370/scoutmu*/walk.csv` the column dDelta_deps
  is wrong from Delta 2.467 to 2.518 and off by 2e-5 of itself at 2.438 (refined on factors that are singular at a turn).
- `dh610/` and `dh370/`: `s_*.log` at fixed D from padded states, `m_*` and `c*_*` at fixed mu, `c*_*` from a start carried from
  solved points (`carry.py`). Logs that end with "rc 143" or without "rc" were stopped by hand for a better start. The point
  at Delta 2.9658 was solved on both machines from different starts, with the same 27 digits.
- `sig/`: smallest singular values at 128 points, with the sign of the determinant (`d_*`). `control_jk.txt`: too few terms at
  the centre and the cone, exit 2. `logs/bar.log`: two solves of one mu from starts with different noise.
- `tab/`: the tables of rt_rest.py, rt_sizes.py and rt_turn.py with the lowest states.
- `logs/b13.log`: the step refused after a raise to 96 points with end nodes at 0.1 and 0.8 is solved with 0.05 and 0.9.
- `scripts/faults12/`: the ten planted faults for multisolver's walk.rs at d708a6d.
