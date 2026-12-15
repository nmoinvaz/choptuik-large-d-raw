# I1287-mac/fft: D f on Fun<4> lanes, dense against the FFT form (multidouble branch perf/dmat-fft), timed on the Mac

Machine: the coordinator's MacBook Air (Apple M5, 10 cores, 32 GB, macOS 27, fanless), t5, 2026-12-15 10:33 UTC.
Context: hp PR https://github.com/nmoinvaz/choptuik-large-d/pull/1287 (the odd derivative matrix's forms); the FFT
form is multidouble's `DMat::use_fft` on branch perf/dmat-fft, stacked on multidouble PR #303 (`commit.txt`: 8da52643).

- `threads_1.txt`, `threads_4.txt`, `threads_8.txt`: `THREADS=t cargo run --release --example dmat_fft` with
  `RUSTFLAGS="-C target-cpu=native"` (`rustc.txt`), nice 10, one after another; each file starts and ends with the
  time and `uptime`. The machine was not idle: load average about 5 to 6 from other work, so the times are rough
  (two earlier runs the same hour gave -16.4% and -58.5% at M 320 on 1 and 4 threads, against -20.4% and -42.8%
  here).
- Each line: M, threads, the median microseconds per batch of the dense product (the lanes' fused multiply-adds,
  SME's outer products from M 160) and of the FFT form, the FFT form's change in time, and each form's largest error
  against D f in double-double over the value and tangents, in units of 2^-53 S_i, S_i = sum_j |D[i][j] x_j|.
- The matrix is the odd spectral derivative of order M (skew-circulant), as in multidouble's `examples/dmat_halves.rs`.
- `fft.svg`, drawn by `plot_fft.py` (`python3 plot_fft.py --graphs <choptuik-large-d>/hp --dir . --commit 8da52643
  --machine "Apple M5 (MacBook Air)" --warn "..."`), which prints the same numbers as a table.
- `fft_i7.svg`: the same graph from dh370's idle runs (`../../I1287-dh370/fft/idle_threads_*.txt`, i7-8700, gamma
  paused 11 s; t5's m373): `python3 plot_fft.py --graphs <choptuik-large-d>/hp --dir ../../I1287-dh370/fft --prefix
  idle_threads --commit 8da52643 --machine "Intel i7-8700 (dh370), ..." --warn "..." --out fft_i7.svg`.
