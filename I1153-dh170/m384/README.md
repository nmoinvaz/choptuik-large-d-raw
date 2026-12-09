# I1153-dh170/m384: M 384 half-step solves at D 3.021 and 3.020 (#1153)

Machine: dh170 (Fedora, i7-7700, 4 cores / 8 threads, AVX2). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153
Order: t5's hc of 2026-12-09 (dh610's recipe at M 384, half steps, cap 10 h for the solves). Code: branch wip/i1153-renode a449041d in worktree
~/Source/choptuik-1153-m384, venv .venv there, low-memory native build (log in build.log here).
- `PREDICTION.md`: the desk, the leave-one-out and the predictions, written before the first solver call.
- `loo384.py`, `loo384.out`, `loo384.csv`, `loo320.*`, `*_mutate.out`: the leave-one-out and its controls.
