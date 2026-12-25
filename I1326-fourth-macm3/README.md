# I1326-fourth-macm3: the fourth echoing solution walked down from D 45 to 30 (Gundlach's form and RT)

Machine macbook-air-m3. Issues https://github.com/nmoinvaz/choptuik-large-d/issues/1326 and
https://github.com/nmoinvaz/choptuik-large-d/issues/1328. Code: branch wip/i1328-fourth-low (hp/fourth_low_walk.py,
hp/fourth_solution_low.py).

- `s/<run>/`: the states and records the table is built from (the layout is in fourth_solution_low.py's docstring).
  own: D 42.75 to 47 on 32 points, each on its own quotients. walk2, walk3: the walk below, own states only, degree 4.
  d46: D 46 on 48 points with 13 to 23 harmonics free. lift48: 48 points. top33: D 42.75, 35 and 30 held to
  harmonic 33.
- `rt/walk/walk.csv`: the RT rows of the table, from rtshoot's logs `runs/rt/D35.log` and `runs/rt/D30_b.log`.
  `runs/rt/` holds the other RT logs and states. `D30_q.log` is the quad-double cut table, still running when added.
- `runs/`: every other state, record, log and script of the session, including the earlier walk on stored states
  (walk32, stopped at D 42.75) and the failed full solves (pilot/).
