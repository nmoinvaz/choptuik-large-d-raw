# I1127-mac: momentum residual E of the l = 1 multiplet in form A, its sympy identity and its response to the weak directions

Machine: mac (MacBook, one process at nice 10). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1127

Code: branch `wip/i1127-ell-mc` of the code repository, `solver/matter/ell_mc_check.py`, `ell_formS_check.py` and
`ell_mc_states.py` (run from `solver/matter` with the venv-314 interpreter, `VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
OPENBLAS_NUM_THREADS=1`). `COMMIT` below is the code commit that ran each file.

## Inputs (not copied; blob hashes by `git hash-object --no-filters`)

| state | where | blob |
|---|---|---|
| D 16, k_c 55, K35 | `I1101-mac-weakdir/B/sol_l1kc55k035m_D16.0000.npy` 9a05efa5, record `B/l1kc55k035m.jsonl` 9dfe0d9f | |
| D 16, k_c 55, chord-all | `I1101-mac-weakdir/B/seg/sol_all_D16.0000.npy` 5bd737d7 with `.map.json` 5d50f371 | |
| D 23, k_c 127, R1 (κ 0.5) | `I1025-macm3/kc87_leg_lambda/23.0_r1k050/in/sol_l1kc127k050m3_D23.0000.npy` 0124dbd2 and `l1kc127k050m3.jsonl` 944a8179 (copies in `I1112-dh610/`) | the blobs the I1112 jac run pinned |
| D 23, k_c 127, SVD | `svd_r1.npz` (1.1 GB, 5ab6316e…) stays on dh610; `svd_r1_tail.npz` here holds s and the last 160 rows of Vt, sha256 of that array `beaa6609…`, of s `2b943077…`, as dh610 printed them | `i1112_dh610.sh` made it |

## Files

| file | what |
|---|---|
| `mc_check.log`, `mc_check_{psi2,flux,lt}.log` | sympy identity of form A, and its three controls (each exits 1) |
| `formS_check.log`, `formS_check_{psi2,flux,lt,q}.log` | form S of the multiplet: periodic equation, residual law, K conservation; four controls |
| `prof_k35.npz`, `prof_all.npz`, `prof_k127.npz` (+ `.log`) | per RK step of every segment: max over τ of E, K, R, x E_x; E(τ) |
| `prof_k35_mut.npz` | the same with the identity's ψ² sign flipped (a control for R) |
| `diff_k35_all.log` | E of K35 minus E of chord-all, per segment |
| `share_k35.{log,json}`, `share_k35_svd.npz` | E and K responses of the null and weak vectors at D 16, k_c 55 |
| `planted{,_psi2}.{log,json}` | E seeds in the a-blocks: E(x_end)/E(x_start) against the identity's bounds |
| `epscheck.log`, `weights.log` | ε dependence of the responses, and the vectors' weights on unknown groups |
| `tail_k127.{log,json}` | the same responses at D 23, k_c 127 from `svd_r1_tail.npz` |
