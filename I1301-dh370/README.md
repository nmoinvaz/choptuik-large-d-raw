# I1301-dh370: builds and the second x86 set of the PR timing bench, on dh370

Machine: dh370 (Fedora 45, i7-8700, 6 cores / 12 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1301

- Why: the x86 set on dh610 (`I1301-dh610`) was INCONCLUSIVE, because M's two calls differed by 5.15% (bar 2%), and
  dh610 is now busy with #1302. mm5's set 1 was INCONCLUSIVE for the same reason (3.03%), and its set 2 runs.
- `scripts/` are dh610's, with dh370's paths. `prep_prab.sh` makes the arms M, K, L at main 556128db6 with the same
  pull request heads; `build/<arm>/arm.txt` must show the trees registered on #1301 (M 844211f6, K abe559a0, L 90be7fca).
  `build_prab.sh` builds each arm into its own venv, 8 jobs on CPUs 0-11 at nice 19.
- `scripts/bench_prab.sh` (M K L L K M, 6 threads pinned to the six physical cores, CPUs 0-5) has not run. Whether it
  runs, and with what rule, is registered on #1301 before it starts, after mm5's set 2 is scored.
- Not ours on this machine: the desktop session and a Chrome tab (about 1.4 load average on 2026-12-18 06:15 UTC).

## Set 2 (x86), 2026-12-18

Registered on #1301 (comment 7835032822) before it ran: unit prab-bench, order M K L L K M, 6 threads on CPUs 0-5,
output in `bench/`. `bench/verdict.txt` is `scripts/decide_prab.py`'s output (exit 0):

| arm | run 1 (s) | run 2 (s) | mean (s) | spread | time vs M | verdict |
|---|---|---|---|---|---|---|
| M (main) | 6511.4 | 6540.7 | 6526.0 | 0.45% | +0.0% | reference |
| K (#1285) | 6710.6 | 6678.8 | 6694.7 | 0.48% | +2.6% | NO GAIN |
| L (#1297) | 5682.4 | 5677.3 | 5679.9 | 0.09% | -13.0% | GAIN |

Bits: PASS. M's spread is under the 2% bar, so the set is valid. `bench/load.log` holds the load during the runs.
