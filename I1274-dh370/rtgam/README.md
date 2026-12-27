# rtgam: the growing rate of solution 1 below D 3.003, in Reiterer and Trubowitz's variables (#1274)

Machine: dh370 (i7-8700, 12 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Program: `rtshoot modes` of solver/rt. Its rows are in solver/rt/data/rt_modes.csv.

- `cut48/`, `cut64/`, `cut96/`: solution 1's states cut to 48, 64 and 96 points in time (`.rts`).
- `renode/`: states given another set of nodes before a solve.
- `s48a`, `s64a` to `s64e`, `s96a`, `s96c`, `s96d` and their `.log`: one solve per state, with the start rate (`.in`), the log and the
  growing mode's vector (`.vec`). A log line that starts with BAD is a solve that did not converge. Those have no row.
- D 3.0000072 on 96 points (`s96b.log`) did not converge.
