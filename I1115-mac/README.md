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
