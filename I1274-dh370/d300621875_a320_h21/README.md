# I1274-dh370/d300621875_a320_h21: gamma at D 3.00621875 on W150's stretched-grid state at M' 320 (#1302 stage 5), 21 nodes

Machine: dh370 (Fedora 45, i7-8700, 6 cores / 12 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Written before any check line; `forecast.md` the same. W150 is the lowest D the stretched walk has reached.

Input: `I1302-dh610/stage5/walk/w150s5r_D3.006219_M320.npz` at raw f8121ea36, sha256 ae974683a0a7239288f9f2c0a899000ccdfdba65988c21323d940c231a6fb2f5, checked by `chain.sh`.
Build and settings: W126's (`../d300696875_a320_h21/README.md`): main b97a4b18, worktree `~/Source/i1239-ctl`, venv `~/Source/venv-i1239ctl`, one Newton step, block storage. 8 threads
instead of 10, since #360's box run keeps one core. `rule.py` and `gate.sh` are W126's with the paths changed.

## Amendment, 2026-12-22 14:23 UTC, before the Newton step's result

The `stored` check reads max abs F 1.921e-26 in this solver's match-node arrangement, 5.2 times the walk's 3.7e-27 (W56 and W66 read 13 to 14 times theirs). `gate.sh`'s bar of 1e-26 was W126's,
whose state read 3.6e-28, so it would stop a sound run here. `gate2.sh` replaces it with a bar of 1e-25: at W126 the Newton step moved lam by 2.8e-19 at max abs F 4e-28, about 700 times F, so 1e-25
means about 7e-17 in lam, under the run's tolerance of 1e-15.
