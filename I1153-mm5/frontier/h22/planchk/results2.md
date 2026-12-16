# planchk 2 results (06:39 UTC 2026-12-16): t5 m397, outward layout (`--match out`), venv-1294, 55e8acb2e, P 6, `run_planchk2.sh`

rii.py --check_only writes no jsonl; the numbers are in `<Wn>_<match>_<plan>.log`, `commands2.txt` and `run_planchk2.out`.

| State | Walk record's final \|F\| | out stored | ratio | out own (fresh plan) | valley stored | ratio |
|---|---|---|---|---|---|---|
| W38 | 2.352e-27 | 2.352e-27 | 1.000 | not asked | 7.557e-25 | 321.3 |
| W39 | 1.070e-27 | 1.070e-27 | 1.000 | not asked | 1.420e-25 | 132.7 |
| W40 | 8.859e-28 | 8.859e-28 | 1.000 | 3.629e-26 | 6.636e-26 | 74.9 |
| W41 | 4.908e-27 | 4.908e-27 | 1.000 | 2.709e-26 | 8.786e-25 | 179.0 |
| W42 | 7.811e-28 | 7.811e-28 | 1.000 | 4.159e-26 | 3.227e-25 | 413.1 |

- The outward layout on the stored plan reproduces each walk record to four digits, including W38-W40 (solved on venv-1274) evaluated here on venv-1294. The check (factor 10) passes with ratio 1.000 for all five.
- Every own-plan |F| is at most 1e-20 (3.6e-26, 2.7e-26, 4.2e-26): the gate passes.
- The valley (inward) ratios are not monotone in the point: W37 3.56 (bench, bench_step.py), W38 321, W39 133, W40 75, W41 179, W42 413. My report of 06:33 said they grow with the point: that held for W40-W42 only and is retracted.
- Own-plan step counts (walk records, not printed by rii.py): W40 2382, W41 2385, W42 2473 against 2431 stored.
- Wall per run: 13 to 15 s on the stored runs, 27 to 28 s on the own runs (the fresh plan); maximum resident set about 0.56 GB.
