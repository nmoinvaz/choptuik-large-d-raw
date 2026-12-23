# I366-Msecond-sprite: raw output of the second Groenwall bound for (M), J1's inputs and the lowest-threshold chains (#366)

Machine: Fly sprite (x86-64 Linux, 8 cores), for t5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/366 (the task "a second
implementation of (M)'s Groenwall bound, the last inputs that are only stated, and the lowest threshold").

Contents (every file written by a command of REPORT.md; the repository's records are `solver/proof/b1_ustar_M_second.json`,
`j1_inputs.json`):
- `controls/`  logs of the controls (`--mutate=...`, exit 1 each) and of the unmutated runs
- `b8probes/`  `b8m_scan.py` and `b8m_h8` records of B8 at zb 0.0089 and 0.0092 for ln n = 50 to 64.8 (closing of (H8)(ii))
- `b5probes/`  `b5_bounds.py` at the fixed edge: Z = 0.0089 (ln n = 50 to 58) and Z = 0.0020936 (ln n = 20 to 50)
- `chains/e1, e2, e3`  the chains of `b1_ustar_chain.sh` of part 3 (records, logs, `done.txt` with every exit code)
- `patches/`  `git format-patch 0eb818a32..HEAD` of the branch wip/i366-M-second
