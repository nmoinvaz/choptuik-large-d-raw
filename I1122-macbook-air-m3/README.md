# I1122-macbook-air-m3: hp's release build over multidouble with its forced inlining relaxed (A, B) against the baseline, builds, bits and runtime on the M3 Air

Machine: macbook-air-m3 (`hc` name), MacBook Air Mac15,12, Apple M3, 8 cores, 24 GiB, fanless, macOS 26.3.1 (25D2128),
rustc 1.100.0, maturin 1.16.0, Python 3.14.3, `-C target-cpu=native`, strip off, default release profile (fat LTO, one
codegen unit), 4 jobs, nice 10. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1122
Written by t58 (runner `choptuik-mac-i1122-me`), 2026-11-29.

Variants (multidouble `test/inline-relax`, hp `wip/i1122-inline`), all built on this machine:

- baseline: hp d40a9c62 over multidouble 09f1118b (`fastmul7-site`'s tree).
- A: every `inline(always)` is `inline`. multidouble 1613695a, hp f91c9c1e.
- B: selective, 251 `inline(always)` kept. multidouble 4108ddd7, hp a8166a6a.

Contents:

- `report.md`: every table of the issue's Air part, made by `tools/report_air.py` from the files below (builds, hash
  equality per call, octo-double lines, series by order, pooled runtime medians, steady-round ratios, per-round pairs, the
  machine's state at the start of each process). `python3 -I tools/report_air.py . [--bar 1.05]` rebuilds it from this folder;
  exit status 1 when any hash or octo line differs. `--bar 0.95` is the control of the verdict column (rows turn BAD).
- `out_base/`, `out_A/`, `out_B/`: per kernel the build record (`time.txt` from `/usr/bin/time -l`, `watch.log` and
  `sample.log` with the 10 s memory samples, `env.txt` with the machine's state at the start and end, `build.log`,
  `exit.txt`, `site.txt`, `wheel.sha256`, `smoke.txt`), then the bit checks: `hash_D1291.json` (full quad-double Jacobian)
  and `hash_D6666.json` (six horizon-row columns), `octo_ST.txt`, `octo_ST2.txt`, `octo_ST_mutate.txt` (base only, the
  control that must differ), `jet_by_order.log`.
- `out_bench/`: runtime, 3 rounds, 4 threads, warm-up then 5 timed calls per process (`bench_D1291.jsonl`: qd and od
  residual, qd and dd Jacobian horizon columns; `bench_D6666.jsonl`: qd and od residual), `bench_load.log` (load, CPU
  idle, memory pressure, CPU_Speed_Limit and the three busiest processes at the start of each process), `bench.log` (exit
  code of every process). The kernel order rotates per round (base A B, A B base, B base A).
- `chain.out`, `chain2.out`, `check_*.out`, `bench.out`, `machine.txt`: logs of the drivers and the machine's versions.
- `tools/`: the driver scripts, `bench_s.py`, `hash_s.py`, `meta.py` and `report_air.py`.

Caveats (what the tables carry):

- The A build waited 1785 s for the load to fall under 2 (`out_A/env.txt`). The B and baseline builds ran with the gate
  skipped (t5's order), so `env.txt` records the load at their start (4.7 and 2.5). Chrome and the system's background
  analysis daemons were running during the baseline build, which swapped (up to 1357 MB, pressure 2).
- The bench's quiet gate (CPU at least 90% idle on `top`'s second sample, load under 2, cap 900 s) never timed out. The
  idle figure logged in `bench_load.log` is `top -l 1`, the coarser first sample (85.7 to 88.7% idle, with 10 to 12% sys);
  the gate used the second. The gate checks the start of a process only. Other processes (photo analysis, indexing) took
  CPU during parts of round 3 and a few earlier calls: 4 of 18 baseline, 1 of 18 A and 6 of 18 B call-rounds are more
  than 1.3 times their kernel's best round. `report.md` gives the pooled medians (every round) and a steady-rounds table
  (the 1.3 cut was chosen after the data were seen).
- The load average in the jsonl records includes the bench's own 4 threads.
- D 6666's Jacobian is the six-column horizon-row subset, not the full Jacobian. The octo-double lines have no stored
  reference here; they are compared base against A and B.
- The Air is fanless: `CPU_Speed_Limit` was 100 at every process.

The raw state files the scripts read are in the raw repository, with their sha256:

- D 1291: `I1098-mm5/ladder/D1291/tail/release_ls_h31_D1291.0000.npz` (85b03792cf36...).
- D 6666: `I1098-dh610/ladder/D6666/tail_y/release_ls_h23_D6666.0000.npz` (ad8c0f209b22...); the scripts read the same bytes
  copied to `rawx/I1098-mm5/ladder/D20000/start/src/` on the Air.
- Octo-double: `I903-win2/ks_chain/leg07_D222.0000_ks240/anm_pin3_D229.0509.npz` (11af88ee74fb...) and
  `I608-dh610/restart4_d6/anm_pin3_D253.3382.npz` (6104b50389e2...).
