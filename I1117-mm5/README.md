# I1117-mm5: form S releases by Newton-Krylov with a reused Jacobian, tests on mm5

Machine: mm5 (Mac mini, M5 Pro, 18 threads), 2 threads beside the D 20000 far point, nice 10, each job in its own hc
terminal.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1117

Kernel: mm5's fastmul7 build (`~/Source/fastmul7-site`, the far points' Python of record d40a9c62), with
HP_EXACT_RECIP=1, HP_EXACT_DMAT=1, HP_HORIZON_RELAXED=1. Reference runs (A) use `~/Source/choptuik-fastmul7/hp`'s
form_s.py unchanged (blob 6f237d97, copied to `hp_ref`); Newton-Krylov runs (B) use `wip/i1117-nk`'s form_s_nk.py and
its release_ls hook applied to the same form_s.py (`hp`). Each run's log (`rls.log`) names its command;
`tools/nkjob_mm5.sh` is the wrapper, and `tools/chain*_mm5.sh` ran them one after the other.

- `inputs/`: start states from I1098-mm5/ladder/D1291 (raw 0905af6ec): the jump state (h5's start), the h11
  release state, and the M 48 h13 release state.
- `h5_A`, `h5_B`, `h5_ctl`: criteria 2 and 4 of notes/FORM_S_NK.md, D 1291 h5: A by quad-double Jacobians
  (chord-free), B by Newton-Krylov with the difference product, and B with `--nk_mutate delta` (the control).
- `h7_B`: h7 by Newton-Krylov from h5_B's released state and its saved preconditioner.
- `h13_A`, `h13_B`: criterion 3, D 1291 h13 from the h11 state; `h13_compare.log`.
- `h15M48_A`, `h15M48_B`: D 1291 at M 48, h15 from the h13 state (`--kmax 23 --jac_by 15:qq`); `h15M48_compare.log`. B ran form_s_nk.py blob dcb50c96 (commit 9ae8bc26), whose solve records name the product; the earlier B runs ran blob fe585b73 (207b6613). The two share the release path; the later one adds record fields and subcommands.
- `compare.jsonl`: `form_s_nk.py compare`'s records, one per pair.
- Each B folder holds `nk.jsonl` (one record per Krylov solve and per Newton step) and the preconditioner saved
  beside the states (`*_pc.npz`, `*_step_pc.npz`).
