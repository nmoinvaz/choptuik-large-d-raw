# I1153-dh610/nh/h22: the 22-node layout (a node at x 0.9875 beyond the last node) at M 320 and M 384

Machine: dh610 (i7-12700). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 02:47 UTC, 14 Dec 2026).

Kernel and driver: venv-1153 (the 3 Dec build, hpkernel avx2) with the worktree's driver overlay, worktree `choptuik-1153-nh` at fcf6368e with one file from main 9781a75f4, `hp/i1153/node_half.py` (sha256 93a797e7c60cd7ec..., the same as dd3c394be's), unpatched.

```
h22/
  run_h22.sh                 chain: waits for unit i1153walkj (the 21-node walk), then the three stages; a failing stage ends it
  run_h22_s1_null.sh         (i)   null test at M 320, D 3.0160 (null_D3.0160/)
  run_h22_s2_3150.sh         (ii)  the converged M 384 state of D 3.0150 given the node, solved at the same D (D3.0150/)
  run_h22_s3_walk.sh         (iii) the 22-node walk 3.0145 ... 3.0110 (D<d>/, conv/ holds the node_half'd 3.0155, 3.0160, 3.0170)
  h22_check.py               the checks of (i) and (ii), with --selftest (13 cases, the failing ones exit 1)
  walk_check3.py             the check of each walk point of (iii): 21-node M 320 row, and a 22-node row when m320_22node_rows.csv has one (selftest 13 cases)
  m320_22node_rows.csv       22-node M 320 rows (D,Delta,source), written by hand from t5's word
  desk_h22.md                forecasts written before each stage, and their scoring
  run.out                    the chain's log
```
