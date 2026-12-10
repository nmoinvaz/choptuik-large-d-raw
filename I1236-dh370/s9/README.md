# I1236-dh370/s9: S9, the doubled complex system on the staircase storage (M 32 done; M 48 blocked: no real D 4 state at M 48)

Machine dh370 (x86_64 Linux, avx2), issue https://github.com/nmoinvaz/choptuik-large-d/issues/1236.
Code: wip/i1236 d8962a4b4 (`model_c::jacobian_block_c`, `Solver.factor_block_c`, `hp/s9_check.py`) on main daa89a61a (multidouble 7.3.0, multishoot 7.1.0).
Files: `s9_synth.log` (Rust mechanics test, 2542 s at opt-level 1), `s9_M32_run1.log` (flawed: i b rotated in the unknowns' block layout, so cr 8.4 and B's bound meaningless; C's S3 control crashed on the refused factorization), `s9_M32_run2.log`, `s9_M32_run3.log` (final, with finer timings and S4 under B), `s9_M32.json`, `build_s9_*.log`.
M 48 not run: over my 10-minute rule, waiting for t5's word (written 2026-12-10 18:49 UTC).
M 48 (2026-12-10 19:09 UTC): the real D 4 fixture does not converge at M 48 (see `m48_fixture_failure.txt`, scripts `s9_m48_fix*.py`), so A, B and C were not run there. Run 1 of the pilot: `s9_M48_run1.log` (2:00 wall, 783% CPU at 8 cores, 240 MB max RSS: the fixture Newton only).
