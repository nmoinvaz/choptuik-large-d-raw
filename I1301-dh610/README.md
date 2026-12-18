# I1301-dh610: end-to-end timing of PRs #1285 and #1297 against main on dh610

Machine: dh610 (Fedora 45, Intel i7-12700: 8 P cores with 2 threads each, 4 E cores; 62 GB; x86-64, AVX2).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1301 (protocol and bars, fixed before the runs).

- `scripts/prep_prab.sh`: one worktree per arm at main 556128db6, with K and L the merge of #1285 (81d803717) and
  #1297 (bfc3be1ea). `build/<arm>/arm.txt` records each arm's commit and tree.
- `scripts/build_prab.sh`: each arm's fat release build into its own venv (`~/Source/venv-prab-<arm>`), on CPUs 0-7
  at nice 19 beside the B384 unit (i1153c5full, CPUs 10-19). Logs in `build/<arm>/`.
- `scripts/bench_prab.sh`: `bench_step.py step` (from #1297, `scripts/bench_step.py`) on W37's converged state
  (raw `I1153-mm5/frontier/h22/W37/`) in the order M K L L K M, pinned to one thread of six P cores, started after
  the B384 unit ended; then every step compared with M_1's and `decide_prab.py`'s bars (`bench/verdict.txt`).
- `scripts/decide_prab.py --selftest`: seven planted cases, each read as planted before the bench.

## Set 1 (2026-12-18 00:15 to 04:41 UTC): bits pass, timing INCONCLUSIVE

`bench/verdict.txt`, from `decide_prab.py` with #1301's bars:

| arm | run 1 (s) | run 2 (s) | mean (s) | spread | time vs M | verdict |
|---|---|---|---|---|---|---|
| M | 2808.0 | 2956.5 | 2882.2 | 5.15% | +0.0% | INCONCLUSIVE (spread over 2%) |
| K | 2692.4 | 2765.1 | 2728.8 | 2.66% | -5.3% | INCONCLUSIVE (spread over 2%) |
| L | 2303.7 | 2324.4 | 2314.1 | 0.89% | -19.7% | not scored (M is invalid) |

Every step equals M_1's bit for bit (`bench/compare_all.log`, exit 0). M_2's mean 1-minute load was 7.11, against
5.95-6.03 for the other five calls (`bench/load.log`): about one more busy core during M_2, from outside the bench.
The bench started after the B384 unit ended; #1302's stage 2 unit waited on the bench's pid and ran nothing until
04:41.
