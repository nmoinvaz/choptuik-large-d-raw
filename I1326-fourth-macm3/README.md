# I1326-fourth-macm3: the fourth echoing solution walked down from D 45 (Gundlach's form and RT)

Machine macbook-air-m3. Issues https://github.com/nmoinvaz/choptuik-large-d/issues/1326 and
https://github.com/nmoinvaz/choptuik-large-d/issues/1328. Code: branch wip/i1328-fourth-low (hp/fourth_low_walk.py,
hp/fourth_solution_low.py).

- `s/<run>/`: the states and records the table is built from (the layout is in fourth_solution_low.py's docstring).
  own: D 42.75 to 47 on 32 points, each on its own quotients. walk2, walk3: the walk below, own states only, degree 4.
  d46: D 46 on 48 points with 13 to 23 harmonics free. lift48: 48 points. top33: D 42.75, 35 and 30 held to
  harmonic 33.
- `rt/walk/walk.csv`: the RT rows of the table, from rtshoot's logs `runs/rt/D35.log` and `runs/rt/D30_b.log`.
  `runs/rt/` holds the other RT logs and states. D 30 on 48 points in quad-double: `D30_q.log` (cuts 1e-4 and 1e-8),
  `D30_m.log` (1e-4 and 1e-6, main's rtshoot 7634b66b0), `D30_md_dirs.csv` (the left-out directions at 1e-4),
  `D30_n7.log` (nodes to 0.7, ks 220, failed), `D30_resid_ks.txt` (|F| against ks at nodes to 0.8, 0.7 and 0.6: the
  light-cone series of this state diverges inside x = 0.73).
  `D30_k.log` (nodes to 0.8, ks 220, cut 1e-4: |F| 2.6e-12 again), `D30_64_jac.log` and `D30_64_kc.txt` (the state
  padded to 64 points: one Jacobian 609 s; the centre series needs kc 160 there).
- `runs/`: every other state, record, log and script of the session, including the earlier walk on stored states
  (walk32, stopped at D 42.75) and the failed full solves (pilot/).
- `s/top33/D30m64.npz`: D 30 solved on 64 points with the last node at 0.8 (`runs/run80/D30.log`, horizon series 500
  terms; `runs/run80k650/D30.log`, 650 terms, same Delta to 39 digits). `runs/noise/` holds the probes that traced the
  earlier 64-point stall (`ks_64.log`: at the last node 0.7 the horizon series is not converged at 500 terms);
  `runs/ks_check.log` the check and its failing control; `runs/lift64b/` the stalled solve.

- Below D 30: `s/top63/D28.npz` (64 points, p1 to 63), then `s/top47w/` (48 points, last node 0.8, p1 to 47, held
  solver), made by `runs/walk48.sh`. `runs/top47s`, `runs/top23` and `runs/ctl47` are `hp/sixth_grid.py` failing its
  test at D 28; `runs/top47w_2threads` is a walk ended early to restart on more threads.
- The center series (hp/horizon_ks_check.py --kc2): with the first node at x = 0.15, D 24, D 22 and D 28 on 64 points are
  short of converged; those solves are under runs/ only. `s/top47n/` (D 22, D 20) and `s/top63n/D24` have the node at 0.1,
  from the states moved there in `runs/n10/`. `s/top47o/D24` is D 24 solved again on its own quotients (`runs/own48/`).
- From D 30 down these grid rows miss the series solver (every harmonic free; folder I1326-s4-low-macm3): the law
  holding p1's upper harmonics is off. The table grades them "tied tail" and gives the miss as their error.
