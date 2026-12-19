# I1300-dh370: #1300's end-to-end bench on x86, packed against strided Taylor scratch

Machine: dh370 (i7-8700, 6 cores / 12 threads, 31 GB, Fedora 45). Issues: https://github.com/nmoinvaz/choptuik-large-d/issues/1300 (the change) and https://github.com/nmoinvaz/choptuik-large-d/issues/1301 (the protocol and bars).

The arms are hp built natively from two commits: M = abe5d47e (packed layout opt-in, off) and K = fcac8afa (packed layout the default). Each call is one mixed Newton step at M 320 on W37's state (D 3.00975), as `hp/i1274/rii.py --newton` takes it (`e2e/scripts/bench_step.py`), in the order M K K M. `e2e/scripts/decide_prab.py` scores each set by #1301's rule.

- `e2e/build/`: `builds.log` (both builds rc 0, avx2) and each arm's build output (`M`, `K`).
- `e2e/bench/`: the first set (log `e2e/run.out`). M's spread was 2.53%, over the 2% bar, so the set is INCONCLUSIVE (`verdict.txt`); the bits pass.
- `e2e/bench_r2/`: the rerun (log `e2e/run_r2.out`), valid: M 5655.1 s (spread 0.08%), K 5707.6 s (0.35%), K +0.9% against M, NO GAIN but within #1301's 1.01 bar for the other architecture; the bits pass (`verdict.txt`).

The change merged as #1306 (main ad660b49, 7797063c; findings F745).
