# I1286-dh370/head: benchmark of #1286 at its head 48c3cc0e (the chord phase aims at the run's tol in a first pass), on the x86 machine

Machine: dh370 (Fedora 45, Intel i7-8700, 6 cores / 12 threads, 31 GB), run by t2b for t5 on 2026-12-15. Issue/PR:
https://github.com/nmoinvaz/choptuik-large-d/pull/1286 (head 48c3cc0e, worktree `~/Source/choptuik-1286h`, detached).
Kernel: `~/Source/venv-1274n`, hpkernel built from main 937cee01 (worktree `~/Source/choptuik-1274n`, multishoot 10.1.0, multidouble python
package 7.2.0, avx2 build), the same as `../` (the 67d3662e benchmark). `bench_x.sh` and `summary.py` (v2) are copied unchanged from raw
I1286-mac (2f4cba43a); the leg, the order (base fixedT adaptiveT adaptiveT fixedT base), the 4 threads and the bars are those of
`../README.md` and I1286-mac/README.md; the Delta comparison is summary.py v2's (at each (D, M)'s value).
The gamma run of #1274 (d31078125_m320_h22) was stopped for this, so nothing else of mine ran. Scratch states: `~/Source/i1286h-scratch`.

Run: `HP=~/Source/choptuik-1286h/hp PY=~/Source/venv-1274n/bin/python SCR=~/Source/i1286h-scratch bash bench_x.sh` as the user unit
`bench-1286h`, then `python summary.py > summary.txt`; its exit code is the bars' verdict.

Forecast (before the run): the six runs take about 6 min each at the old head (6.0 to 6.6 min), so 38 min in all (30 to 45). The new first
pass should leave fewer Newton calls for adaptiveT than 17 and a gain at most 0.9 in both reps (P 0.75; the old head's 0.880 and 0.905 are
the baseline, adaptive's rep-2 miss was 0.005); Delta agreement at each value passes (P 0.85, t5's v2 on the Mac gave 5.4e-31).

## Result (2026-12-15, run 03:15:32 to 03:48:51 UTC, all six rc 0, 33 min; states in `~/Source/i1286h-scratch`, not kept)

`summary.py` v2 exits 0 (PASS), see `summary.txt`. Seconds: base 362.6 / 368.0, fixedT 279.5 / 282.7, adaptiveT 259.2 / 259.0; Newton calls 25, 15, 13.
adaptiveT/base 0.715 and 0.704 (bar 0.9), fixedT/base 0.771 and 0.768; chord trials adaptiveT 35 (33 taken), fixedT 28.
Largest relative Delta difference from base r1's at a (D, M)'s value 1.49e-30 (bar 1e-26); of a first pass's Delta (|F| <= 1e-14) 5.69e-30.
Forecast: 38 min and P 0.75 for the bars: run time 33 min (in range), the bars pass, calls 13 (fewer than 17), gain 0.70 to 0.72 (better than the 0.9 bar).
