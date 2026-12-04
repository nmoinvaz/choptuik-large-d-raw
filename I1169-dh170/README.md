# I1169-dh170: multidouble libm-free routines for #1169, timing and the hp comparison

Machine: dh170 (Linux x86-64, 8 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1169

- `clu_timing/`: `clu_logdet` before and after the libm-free pivot routines. Two crates, `old/` against
  `~/Source/multidouble` at the head of nmoinvaz/multidouble PR #239 and `new/` against branch `fix/clu-logdet-libm`
  (the same `src/main.rs`, `cmp` equal), built with `cargo build --release`. `timing.log` is three runs of each binary
  (best of 7 per size, a dense complex matrix of n = 8, 32, 128, 256 with a splitmix64 fill, `par = false`).
