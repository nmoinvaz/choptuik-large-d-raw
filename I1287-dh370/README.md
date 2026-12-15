# I1287-dh370: multidouble PR #298's dmat_diagonals example (Toeplitz D's f64 dual-lane products by its diagonals) on the x86 machine

Machine: dh370 (Intel i7-8700, 6 cores / 12 threads, AVX2 + FMA, Fedora 45), run by t2b for t5 on 2026-12-15 03:50 UTC, nothing else of mine running.
Code: github.com/nmoinvaz/multidouble branch `perf/toeplitz-dmat`, commit 5dabb39 (5dabb39f282170e3d10a0dec16b5928de49f192a), clone `~/Source/multidouble-298`.
Compiler: rustc 1.100.1 (20ddd0171 2026-11-25). Build: `RUSTFLAGS="-C target-cpu=native" nice -n 10 cargo build --release --example dmat_diagonals` (49.6 s).
Run: `THREADS=<t> nice -n 10 ./target/release/examples/dmat_diagonals > run1/threads_<t>.txt` for t = 1, 4, 8, one at a time; control `THREADS=1 ... --mutate > run1/mutate.txt`.

Files in `run1/`: `threads_1.txt`, `threads_4.txt`, `threads_8.txt`, `mutate.txt`, `stamps.log` (each run took under a second, the example's own timing loop).
The control panics at M=48 on the products' bit comparison ("the products differ"), rc 101, as required.

Aborted try (the files directly in this folder, `threads_*.txt`, `mutate.txt`, `stamps.log`, from 03:50:22 UTC): the same runs, but the stamps took the exit codes after a command substitution, so every rc there reads 0 (the control's too). The outputs are valid; `run1/` is the clean rerun. Left in place on t5's order.

Result (dense/diagonals is the dense form's time over the diagonal form's, so below 1 means the diagonal form is slower):

| threads | M=48 | M=160 | M=320 | M=384 |
|---|---|---|---|---|
| 1 | 0.586 | 0.645 | 0.662 | 0.618 |
| 4 | 0.717 | 0.653 | 0.681 | 0.721 |
| 8 | 0.605 | 0.593 | 0.613 | 0.584 |

At 1 thread the diagonal form took 0.776, 8.891, 34.658 and 49.801 us against dense 0.455, 5.731, 22.937 and 30.781 us. On this CPU the diagonal form is 1.4 to 1.7 times slower than the dense form at every M and thread count, and the first run's ratios (0.56 to 0.82) agree.
