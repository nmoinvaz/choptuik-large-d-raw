# I1117-mm5: form S releases by Newton-Krylov with a reused Jacobian, tests on mm5

Machine: mm5 (Mac mini, M5 Pro, 18 threads), 2 threads beside the D 20000 far point, nice 10, each job in its own hc
terminal.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1117

Kernel: mm5's fastmul7 build (`~/Source/fastmul7-site`, the far points' Python of record d40a9c62), with
HP_EXACT_RECIP=1, HP_EXACT_DMAT=1, HP_HORIZON_RELAXED=1. Reference runs (A) use `~/Source/choptuik-fastmul7/hp`'s
form_s.py unchanged (blob 6f237d97, copied to `hp_ref`); Newton-Krylov runs (B) use `wip/i1117-nk`'s form_s_nk.py and
its release_ls hook applied to the same form_s.py (`hp`). Each run's log names its command; `nkjob_mm5.sh` is the
wrapper.

- `inputs/`: start states from I1098-mm5/ladder/D1291 (raw 0905af6ec): the jump state (h5's start) and the h11
  release state.
