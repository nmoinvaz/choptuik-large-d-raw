# I1286-mac: benchmark of #1286's adaptive chord reuse on a low-D leg of lowD_highM.py

Machine: Nathan's MacBook Air (Apple M5, 10 cores), the coordinator's machine. Issue/PR:
https://github.com/nmoinvaz/choptuik-large-d/pull/1286 (head 67d3662e).

Leg: `hp/lowD_highM.py` from the stored converged states `hp/data/lowD_states/lowDhm_D3.6000_M80.npz` and
`lowDhm_D3.6000_M96.npz` (15 nodes), `--Ms 80,96,128 --dD 0.05 --D_end 3.475` (points D 3.55 and 3.50), 4 threads,
nice 10, the kernel of `~/Source/venv-md9` (multidouble 9, built 2026-12-13). Three modes, the same leg each time with
fresh outputs: `base` (no flag), `fixed` (`--chord_from 1e-8`), `adaptive` (`--adaptive_chord`), in the order
base fixed adaptive adaptive fixed base (`bench.sh`), so that a drift in the machine's speed cancels in the pairs.

Bars, written before the first run:
- every run converges at both points, and the three modes' Delta hi/lo agree within 1e-26 relative at each (D, M);
- the gain: adaptive's total solve seconds at most 0.9x base's in both reps; the Jacobian builds counted from the
  records (Newton iterations) fewer than base's.

Files: `bench.sh`, `<mode>_r<rep>.jsonl` (pair records), `<mode>_r<rep>_points.jsonl` (solve records), `<mode>_r<rep>.log`,
`summary.py` and `summary.txt`. The states are not kept (they are copies of runs that can be made again).

Graph: `bench_1286.svg`, drawn by `plot_bench.py` (`python3 plot_bench.py --graphs <choptuik-large-d>/hp --pr
<I1286-dh370> --head <I1286-dh370/head> --machine "Intel Core i7-8700 (dh370), 4 threads, hpkernel of main 937cee01"`)
from dh370's runs at the PR's first head 67d3662e and at 48c3cc0e, whose chord steps in a first pass aim at the run's
tol. It prints the table it draws. The Mac's runs give the same Newton calls; their seconds are not used (this Mac
throttles, and nice 10 puts the runs on its efficiency cores).
