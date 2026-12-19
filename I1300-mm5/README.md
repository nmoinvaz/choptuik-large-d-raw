# I1300-mm5: #1300's synthetic Taylor-step bench, packed against strided scratch on the cols path

Machine: mm5 (Mac mini, Apple M5 Pro, macOS). Issue: https://github.com/nmoinvaz/choptuik-large-d/pull/1300

The gate registered on #1300 before the run (comment 7855672763): port the packing to the lean paths if packed's median
time per step is at least 3% below strided's at M 192 or M 384.

`b1300.sh` ran `bench_packed` of `hp/src/fill_bench.rs` at 32635abd with multidouble 10.4.0 from crates.io in place of
the branch's local patch (`cargo update -p multidouble --precise 10.4.0`), `--profile release-dev`,
`RUSTFLAGS="-C target-cpu=native --cfg hp_lane_series"`, at nice 10, 41 rounds per layout alternating. On arm64 the
bench's FUSE is off, so this is the stored cols form, which reads 14 series across their history. mm5's load was 5.2 at
the start and 6.6 at the end, from other jobs.

| M | strided (µs) | packed (µs) | time |
|---|---|---|---|
| 80 | 647.4 | 637.8 | −1.5% |
| 192 | 1647.3 | 1598.1 | −3.0% |
| 384 | 4548.6 | 4329.6 | −4.8% |

Packed and strided gave the same bits at every M. With `PACK_MUT_ULP=1` the bit check fails, as it must. Reading: the
gate passes at M 384.

## port/: the packing ported to the lean paths (abe5d47e, branch wip/i1300-lean)

`t1300.sh` ran the four `cols_` bit-identity tests in the default build and in the packed build
(`--cfg hp_lane_series`), then `bench_packed` with the lean form (the default since #1297) and the cols form, and its
control. All eight tests pass; `PACK_MUT_ULP=1` fails the bit check, as it must. mm5's load was 4.6 at the start and
5.6–6.0 during the bench. Packed against strided, each form alternating 41 rounds:

| M | lean strided (µs) | lean packed (µs) | time | cols strided (µs) | cols packed (µs) | time |
|---|---|---|---|---|---|---|
| 80 | 730.3 | 669.5 | −8.3% | 663.8 | 627.8 | −5.4% |
| 192 | 1894.2 | 1745.0 | −7.9% | 1681.2 | 1634.3 | −2.8% |
| 320 | 3453.7 | 3176.5 | −8.0% | 3184.7 | 3084.5 | −3.1% |
| 384 | 4246.5 | 3913.7 | −7.8% | 4514.7 | 4170.1 | −7.6% |

The two forms ran at different times, so only the ratios within a form compare.

## e2e/: #1300's end-to-end set, #1301 protocol (2026-12-18/19)

Registered on #1301 (comment 7856106265) before the runs. Arms, two builds of branch `wip/i1300-lean`: M = abe5d47e
(main 733c7da8 plus the packing, off by default: main's layout and bits), K = fcac8afa (the packed layout as the
default). `scripts/` holds run_1300.sh, build_1300.sh and bench_1300.sh (#1301's build_prab.sh and bench_prab.sh with
this folder's paths and the order M K K M), bench_step.py and decide_prab.py. One mixed Newton step (bench_step.py
step) on W37's converged state, D 3.00975, M 320, P cores, nice 10.

The first try (`void/attempt1/`) stopped in 1 s: uv refused to make the bench venvs over #1301's existing ones. Rerun
with UV_VENV_CLEAR=1, nothing else changed. Builds: `build/M`, `build/K` (rc 0, neon). The bench: `bench/`,
`bench/verdict.txt`:

| arm | run 1 (s) | run 2 (s) | mean (s) | spread | time vs M | verdict |
|---|---|---|---|---|---|---|
| M | 1893.7 | 1892.4 | 1893.1 | 0.07% | +0.0% | reference |
| K | 1739.4 | 1749.7 | 1744.6 | 0.59% | -7.8% | GAIN |

Bits: every run's step equals M_1's (compare_all exit 0).
