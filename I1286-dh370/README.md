# I1286-dh370: benchmark of #1286's adaptive chord reuse on a low-D leg of lowD_highM.py, on the x86 machine

Machine: dh370 (Fedora 45, Intel i7-8700, 6 cores / 12 threads, 31 GB), run by t2b for t5 on 2026-12-15 (order after the
copy of I1286-mac/README.md, 20b3ee1d8). Issue/PR: https://github.com/nmoinvaz/choptuik-large-d/pull/1286 (head 67d3662e,
worktree `~/Source/choptuik-1286`, detached). Nothing else of mine ran. Kernel: `~/Source/venv-1274n`, hpkernel built from main
937cee01 (worktree `~/Source/choptuik-1274n`, multishoot 10.1.0, multidouble python package 7.2.0, avx2 build); the PR's `hp/` Python
files run from its worktree, but the installed hpkernel `driver.py` is 937cee01's (the PR's only change to it is `junk_subspace`'s
`sigma_floor`, which the chord paths do not use).

Leg: `hp/lowD_highM.py` from the stored converged states `hp/data/lowD_states/lowDhm_D3.6000_M80.npz` and
`lowDhm_D3.6000_M96.npz` (15 nodes), `--Ms 80,96,128 --dD 0.05 --D_end 3.475` (points D 3.55 and 3.50), 4 threads,
nice 10, the kernel named above. Three modes, the same leg each time with
fresh outputs: `base` (no flag), `fixed` (`--chord_from 1e-8`), `adaptive` (`--adaptive_chord`), in the order
base fixed adaptive adaptive fixed base (`bench.sh`), so that a drift in the machine's speed cancels in the pairs.

Bars, written before the first run:
- every run converges at both points, and the three modes' Delta hi/lo agree within 1e-26 relative at each (D, M);
- the gain: adaptive's total solve seconds at most 0.9x base's in both reps; the Jacobian builds counted from the
  records (Newton iterations) fewer than base's.

Files: `bench.sh`, `<mode>_r<rep>.jsonl` (pair records), `<mode>_r<rep>_points.jsonl` (solve records), `<mode>_r<rep>.log`,
`summary.py` and `summary.txt`. The states are not kept (they are copies of runs that can be made again).

Run: `HP=~/Source/choptuik-1286/hp PY=~/Source/venv-1274n/bin/python SCR=~/Source/i1286-scratch bash bench.sh` as the user unit `bench-1286`
(started after the files were written), then `python summary.py > summary.txt`; its exit code is the bars' verdict.

Forecast (written before the first run): the Mac took about 5 min a run at 4 threads; this machine is slower per thread, so each run
takes 8 to 20 min (point 12) and the six take 50 to 120 min (point 75). The bars pass (P 0.7): the first bar's Delta agreement is a
property of the code, the gain bar is the Mac's result and the Jacobian build counts do not depend on the machine; on x86 the seconds
bar (adaptive at most 0.9x base) depends on the relative cost of a build and a chord trial.
