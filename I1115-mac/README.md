# I1115-mac: l = 1 eigenvalues without det M (#1115): design diagnostics, eigensolver prototype runs

Machine: the coordinator's Mac (light work only); heavy runs go to macm3 and land in `I1115-macm3/`.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1115

## diag/

`ladder.py` and its output `ladder.log`: the decaying-mode ladder at k_c 55, D 16 (and k_c 31, D 10.5) from the
float64 block caches of #1111 stage 2 (`ell_orth.py root --cache`, block 12 by `fast`). The caches stay local on the
Mac (`~/Source/i1111s2-work/c55`, `c31`, about 0.5 GB); `inputs.sha256` lists the files read. Command:

    python ladder.py ~/Source/i1111s2-work/c55 ~/Source/i1111s2-work/c31 <worktree>/solver/matter

`ell_orth.py` from branch `wip/i1115-eig` (604c7ee8, the stage 2 code unchanged).

## pilot_refine/

Pilot of `ell_eig_refine.py refine` (R3's tool) at k_c 55, D 16 on K35 (`sol_l1kc55k035m_D16.0000.npy` with its stub
`l1kc55k035m.jsonl`, from #1111 stage 2's inputs), on #1105's SVD of U40 (`svd_u40.npz`, t5's scratchpad), 2 BLAS
threads at nice 10 on the Mac, code 26ea5519:

    python ell_eig_refine.py refine svd_u40.npz l1kc55k035m.jsonl sol_l1kc55k035m_D16.0000.npy 16 k35r.npy --maxit=3
    python ell_eig_refine.py refine ... k35sgn.npy --maxit=2 --mutate=sgn      (the control; must exit 1)

`k35r.log` (exit 0) and `k35sgn.log` (exit 1, the control fired), with their `_hist.json`. The states are not kept.

## r1/

R1 of `matter/ELL_EIG.md`: Beyn on the node-11 family at k_c 55, D 16, disc |lam - 2.24525| = 1.5e-3, N 32, p 12,
for K35 (`k35`) and chord-all (`all`), lifts `lamind`, `none`, `size`, from the block caches
`~/Source/i1111s2-work/c55` (9 Chebyshev nodes on [2.2435, 2.247], block 12 `fast`). Code 4caf7b3f (the subset
weights of the interpolation check fixed; the first loop's logs, refused at 7.71e-4 by that bug, were overwritten).
One record per run in `r1.jsonl`, the logs `r1_<state>_<lift>.log`:

    python ell_eig.py disc ~/Source/i1111s2-work/c55 TAG 2.2435 2.247 9 2.24525 1.5e-3 r1.jsonl --b12=fast --lift=L --N=32 --p=12

The `half_diff` values in these logs are not valid: the N/2 rule of a real family took the conjugate pairs instead
of the even points (fixed at the commit after 87fb281a, as in multisolver#31). The eigenvalues come from the full rule
and are not affected; no verdict uses `half_diff`.

## r1m/

Exploratory, after R1 failed: the same disc on M itself (`--op=M`), size lift below 1e-14 sigma_max
(`ell_eigs.floor_lift`'s rule) and no lift, K35 and chord-all; `r1m_<state>_<lift>[_rii<n>].log` and `r1m.jsonl`.
Code 7cf2ed5d (K35 size), 80e1817d (K35 none), c106191c (chord-all size; K35 size with 60 RII steps).

    python ell_eig.py disc ~/Source/i1111s2-work/c55 TAG 2.2435 2.247 9 2.24525 1.5e-3 r1m.jsonl --b12=fast --op=M --lift=size --tau=1e-14 --N=32 --p=12
