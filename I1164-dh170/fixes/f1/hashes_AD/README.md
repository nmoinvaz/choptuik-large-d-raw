# fixes/f1/hashes_AD: chains A to D of la_chain_hashes.py before and after the F1 routing, numpy and flint mode

Machine: dh170-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1164.
`*_5f1dc10d.txt`: `git archive` of 5f1dc10d (before F1). `*_f1_working_copy.txt`: the worktree on 5f1dc10d with the F1 edits
uncommitted (the later commits b459641d and 7d56012e hold them), stored outputs not yet regenerated. Same stored inputs in both.

`cmp_numpy.txt`: the numpy-mode ALL line is equal (8cabde93...), all 24 rows: the F1 routing leaves the old path byte-identical.
`cmp_flint.txt`: flint mode, only C.3 `b5_bounds_k0.3_Z0.0085.json` differs (the F1 move, then `!=stored`; regenerated in 89cc8028).
`cmp_hashes.py OLD NEW` prints the rows that differ.
