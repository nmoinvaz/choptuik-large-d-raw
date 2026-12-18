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
