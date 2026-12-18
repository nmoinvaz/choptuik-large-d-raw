# I1301-mm5: end-to-end timing of PRs #1285, #1297 and #1291 against main on mm5

Machine: mm5 (macmini-m5-pro, Apple M5 Pro, 6 performance and 12 efficiency cores, 48 GB, macOS 27, arm64).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1301 (protocol and bars, fixed before the runs).

- `scripts/prep_prab.sh`: one worktree per arm at main 556128db6, with K, L and S the merge of #1285 (81d803717),
  #1297 (bfc3be1ea) and #1291 (085be0593). `build/<arm>/arm.txt` records each arm's commit and tree.
- `scripts/build_prab.sh`: each arm's fat release build into its own venv (`~/Source/venv-prab-<arm>`), the
  I1295-mm5 recipe. Logs in `build/<arm>/`.
- `scripts/bench_prab.sh`: `bench_step.py step` (from #1297, `scripts/bench_step.py`) on W37's converged state in
  the order M K L S S L K M, then every step compared with M_1's and `decide_prab.py`'s bars (`bench/verdict.txt`).
- `scripts/decide_prab.py --selftest`: seven planted cases (gain, no gain, small, slowdown, spread, bits, missing)
  each read as planted before the bench.
- Another session's `weil` jobs (three single-thread Python processes) ran on this machine throughout; the load
  average is in `bench/load.log` and at each run's start and end in its log.
- `void/attempt1/`: the bench's first start (2026-12-17 23:53:18 UTC) stopped at once, before any timing. raw_out's
  guard refused the output path, because this sparse checkout lacked the root marker `RAW_DATA_REPO`. Kept for the
  record and not scored.

## Set 1 (2026-12-17 23:53 to 2026-12-18 04:13 UTC): bits pass, timing INCONCLUSIVE

`bench/verdict.txt`, from `decide_prab.py` with #1301's bars:

| arm | run 1 (s) | run 2 (s) | mean (s) | spread | time vs M | verdict |
|---|---|---|---|---|---|---|
| M | 2109.0 | 2046.0 | 2077.5 | 3.03% | +0.0% | INCONCLUSIVE (spread over 2%) |
| K | 1636.2 | 1675.2 | 1655.7 | 2.36% | -20.3% | INCONCLUSIVE (spread over 2%) |
| L | 1875.3 | 1904.1 | 1889.7 | 1.52% | -9.0% | not scored (M is invalid) |
| S | 2029.5 | 2027.0 | 2028.2 | 0.12% | -2.4% | not scored (M is invalid) |

Every step equals M_1's bit for bit (`bench/compare_all.log`, exit 0). M_1's mean 1-minute load was 9.27, against
8.37-8.72 for the other calls (`bench/load.log`).

## Set 2 (from 2026-12-18 04:14:57 UTC)

Registered on #1301 before it ran (comment 7829945794): the same script, arms and order into `bench2/`, scored on its
own by the same bars, with `BENCH_R=bench2`.
