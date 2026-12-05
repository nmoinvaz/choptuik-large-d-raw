# smoke_d300: D 300 checks of `release_ls --joint 1` before the D 10000 runs (#1222)

Machine dh170. Code `wip/i1222` 7524ce1c (`--joint 1`) against 16166226 (the old per-harmonic path). Start states from
`I1098-mm5/kfree300/` (`input/release_ls_h13_D300.0000.npz` for a_*, `release_ls_h23_D300.0000.npz` for the others). Env
`HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1`, 8 threads; the scripts are here (`smoke2.sh`, `nk_smoke2.sh`,
`chain2.sh`, `cmp_npz.py`). The states (npz) are not kept; `cmp_npz.py A B [mutate]` compared them.

In this environment the mm5 states are not released at outer 0 (h25 target F 3.35e-30; the mm5 record has 7.1e-49), so
`--tol_h 1e-7` was used for the released-at-outer-0 pair.

| pair | what | result |
|---|---|---|
| a_old15, a_new15 | h15 from h13, non-NK, `--outer 3`, group of one | the three records equal in every field (F, dh, dDelta_full, lam, F_new, Delta); both npz bit-identical, one-ulp control exits 1 |
| nk2_old, nk2_new | `--harm 25,27` from h23, NK, `--tol_h 1e-7`, released at outer 0 | joint F 3.352607673067921e-30, dh 2.0571447553548336e-09, dDelta_full 1.0420840462305335e-19 equal the old h27's in every digit; products 2 against 8 (old h25 2 + h27 8); saved states bit-identical, one-ulp control exits 1 |
| st2_new, st2_old | the same, non-NK, `--jac_by 25:qq,27:qq --outer 1`, a step | joint: lam 1, F 3.35e-30 to 2.07e-33, Delta moved by -1.87258e-19 (the pending dDelta_full was +1.04e-19). st2_old (old per-harmonic) was stopped: h25 took its step (F 4.13e-34, Delta change -3.49e-20 against dDelta_full -3.47e-20) and h27's step at lam 1 left F at 3.57e-31 (inner not converged), so there is no sequential reference |
| st2_swap | st2_new with the group's two coefficient steps swapped (`zip(co[:ng], dks[::-1])`, scratch copy) | F_new 1.97e-34, lam 1: the residual does NOT detect the swap; Delta 1.678171015400871525062760064239942544962 against st2_new's ...524096218786285517036823 |

Limits. The stepped joint path (group of two taking a step) is not validated: F_new cannot tell a swap from the right
assignment at this floor, and the old path gives no reference. The check that matters for #1222 is the release at outer 0,
which the second row covers. nk_old is a first NK attempt (default `--tol_h`) stopped after h27's first trial
(lam 1, inner not converged, F 1.66e-32 against 4.13e-34); kept as the log of what the old path does at this state
(h27 step 1.54e-08 at F 4.13e-34).
