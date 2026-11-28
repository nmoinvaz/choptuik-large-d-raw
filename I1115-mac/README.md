# I1115-mac: l = 1 eigenvalues without det M (#1115): design diagnostics, eigensolver prototype runs

Machine: the coordinator's Mac (light work only); heavy runs go to macm3 and land in `I1115-macm3/`.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1115

## diag/

`ladder.py` and its output `ladder.log`: the decaying-mode ladder at k_c 55, D 16 (and k_c 31, D 10.5) from the
float64 block caches of #1111 stage 2 (`ell_orth.py root --cache`, block 12 by `fast`). The caches stay local on the
Mac (`~/Source/i1111s2-work/c55`, `c31`, about 0.5 GB); `inputs.sha256` lists the files read. Command:

    python ladder.py ~/Source/i1111s2-work/c55 ~/Source/i1111s2-work/c31 <worktree>/solver/matter

`ell_orth.py` from branch `wip/i1115-eig` (604c7ee8, the stage 2 code unchanged).
