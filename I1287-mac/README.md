# I1287-mac: hp PR #1287's odd derivative matrix by diagonals, timed on the Mac, and the graph with dh370's product times

Machine: the coordinator's MacBook Air (Apple M5, 10 cores, 32 GB, macOS 27, fanless), t5, 2026-12-15. Issue/PR:
https://github.com/nmoinvaz/choptuik-large-d/pull/1287 and https://github.com/nmoinvaz/multidouble/pull/298.

- `build_times.txt`: `cd hp && python3 odd_dmat_check.py` at #1287's branch with the cleanup fa6cb72b (local), venv-md9:
  hp's D built entry by entry (M² mpmath evaluations) and once per diagonal (2M − 1), the same bits at every M.
- `threads_1.txt`, `threads_4.txt`, `threads_8.txt`: multidouble PR #298's `examples/dmat_diagonals.rs` at 496edc32,
  release build (rustc 1.100.1), `THREADS=t ./target/release/examples/dmat_diagonals`, run one after another with the
  machine otherwise idle. A first single-thread run beside the #1286 benchmark took 40% to 300% more time.
- `bench_1287.svg`, drawn by `plot_1287.py` (`python3 plot_1287.py --graphs <choptuik-large-d>/hp --build
  build_times.txt --machine "i7-8700 (dh370)" <I1287-dh370/run1> --machine "Apple M5 (MacBook Air)" . --warn "the M5
  is a fanless laptop whose times vary between runs"`), which prints the table it draws.
- `halves.svg`, drawn by `plot_halves.py` (`python3 plot_halves.py --graphs <choptuik-large-d>/hp --dir
  ../I1287-dh370/halves --commit 2c78f791 --machine "dh370 (Intel i7-8700, 6 cores, AVX2 and FMA, rustc 1.100.1,
  target-cpu=native)" --before ../I1287-dh370/halves fab5ae4a --warn "..."`): multidouble's `DMat::use_halves` (branch
  `perf/dmat-halves`) against the dense product on dh370, from its `idle3_*` outputs at 2c78f791 and, open circles at
  M 48, its `idle2_*` outputs at fab5ae4a, before the loop over output blocks was kept from unrolling.

The product by diagonals was slower than the dense one on dh370 at every M and thread count (+38.8% to +71.3%), and on
the M5 from +132.9% (1 thread, M 384) to −10.8% (8 threads, M 160). Building D by diagonal took 99.5% less time at M 384.
