# I1328-review-dh370: independent review of the RT shooting solver (own program, mutation controls, fault copies, turn-claim states)

Machine: dh370 (dh370-fedora). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1328

Branch `wip/i1328-review` of the code repository holds the scripts (`solver/rt/review/`) and the note `notes/RT_SHOOT_REVIEW.md`.

| folder | content |
|---|---|
| `own/` | my program (`rt_indep.py`, mpmath) at the four review states: logs and json; `delta_cone.py` and its log |
| `own/turn/` | the same on t5's turn states (w_D3.0015 ... w_D3.0000787_M128) |
| `own/turn_mut/` | the mutation controls (`--mutate=dtau,mu,nolin,shift,kk1`) on w_D3.001, w_D3.001_M128, w_D3.0015 |
| `own/mut/` | the mutation controls on the D 4 and D 3.05 states |
| `solver_resid/` | `rtshoot resid` at the review states (base and rt-speed builds), `--mutate=coef|cone`, `d1_compare.log` |
| `faults/` | fault copies F1-F8: residual at the true state, the faulted Newton, results, my program on F4 and F5 |
| `derivation/` | the symbolic checks of the derivation |
| `states_sha/sha256.txt` | sha256 of the states t5 supplied (the states themselves are not copied) |

The paper (arXiv:1203.3766) is not here.
