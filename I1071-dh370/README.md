# I1071-dh370: the runner check of release_ls's Newton-Krylov options, ported into main (#1071)

Machine: dh370 (Fedora 45, i7-8700, 6 cores / 12 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1071

Kernel: `~/Source/venv-prab-M` (main 556128db, tree 844211f6, built 2026-12-17 for #1301). hp/src has changed since only
by #1291, whose bit checks passed. Python: main before the port (0333b700) and with it (f159140c), as worktrees.
Inputs from raw `I1117-mm5/` (`inputs/D1291_jump_s_D1291.0000.npz`, `h5_A/`). `scripts/run.sh` runs everything.
Options: `--harm 5 --kmax 13 --jac qd --res od --tol 1e-48 --tol_h 1e-60 --ddelta 1e-42 --threads 2 --inner_chord 0`.

Pass, written before the runs (2026-12-18):
1. **Options off.** Main's form_s.py and the port's, one outer step each, both exit 0. Their release_ls.jsonl agree
   apart from `s` and `utc` (`def_diff.txt` empty), and `form_s_nk.py bitcmp` of the two h5 states prints
   `same (expected same): PASS`.
2. **Run B** (`--outer 8 --inner nk --target nk --nk_jvp diff`) against the stored run A (mm5): `compare` passes
   (a) B released, (b) |Δ_B − Δ_A| ≤ 1e-40 and (c) B's target |F| ≤ 1e-48. The bits are not expected to match A's, since
   the kernel's arithmetic differs (multidouble 10.4.0 against fastmul7's). (d), B's mean inner solve against A's,
   compares two machines and is reported only. nk.jsonl: every solve converged, one `pc_formed`, no `escalate`.
3. **Control** (`--nk_mutate delta`, the jvp with u's Delta entry dropped): `compare` fails (a), (b) and (c) and exits 1
   (stored: not released, |ΔΔ| 8.9e-9, target |F| 3.85e-14).
