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

## halves: multidouble branch perf/dmat-forms, commit 37ffdff (2026-12-15, 06:29 to 06:40 UTC)

Branch `perf/dmat-forms`, commit 37ffdffc (37ffdff "field: quote use_halves' indices so rustdoc takes them as code"), worktree `~/Source/multidouble-halves`, rustc 1.100.1 (20ddd0171 2026-11-25), i7-8700. From t5's order m359; files in `halves/`.
Commands (RUSTFLAGS='-C target-cpu=native' CARGO_BUILD_JOBS=4, nice -n 10):
`cargo test --release --features mutate --test field halves` (rc 0; 3 passed, including the control `halves_products_control_mirror_off_by_one`; tail in `halves_tests.txt`, whole output in `halves_tests_full.txt`),
`cargo build --release --example dmat_halves` (rc 0), then `THREADS=1 ./target/release/examples/dmat_halves` twice (`threads_1.txt`, `threads_1b.txt`).
Not a quiet machine: the #1274 gamma run (rii.py, a 10-thread process of 33 threads, in Newton step 2) ran beside it, load average 15 on 12 threads, so the timings are noisy (the M=384 dense line varies 420 to 464 us between the two files). `stamps.log` has the UTC start, end and rc of each step.

Idle rerun (t5's m362), 2026-12-15 06:41 UTC: gamma's rii.py (pid 4058098, 33 threads) was paused with SIGSTOP from 06:41:19 to 06:41:30 (11 s) and `dmat_halves` run at THREADS=1, 4, 8 and 1 again into `halves/idle_threads_1.txt`, `_4`, `_8`, `_1b` (each under a second; the stamps are in `halves/stamps.log`). All 33 threads read state T during the pause; the 1-minute load average went from 13.85 before to 11.95 ten seconds in (an average over a minute, so it falls slowly: the machine's other work was only the paused job), and 11.87 after. After SIGCONT its threads are running again (10 R, 23 S) at 974% CPU, as before. The dense times (22.1 us at M=320, 30.6 at M=384, THREADS=1) match the 03:50 idle times of the dmat_diagonals run (22.9, 30.8). Halves against dense on the idle machine at THREADS=1: +23% (M=48), -31%, -29%, -30% (M=384).

Rerun at commit fab5ae4a (t5's m364; "field: fold and join the halves' products one lane vector at a time"), 2026-12-15: tests (rc 0; `halves_tests_fab5ae4a.txt`, whole output `halves_tests_fab5ae4a_full.txt`, 06:53:31 to 06:57:54): 3 passed, including the control `halves_products_control_mirror_not_reversed`; build rc 0 (06:57:54 to 07:01:37); then the same pause as above: gamma's rii.py (pid 4058098) was SIGSTOPped from 07:01:50 to 07:02:01 (11 s; all 33 threads in state T; load average 15.28 before, 13.16 ten seconds in, 12.47 after) and `dmat_halves` run at THREADS=1, 4, 8, 1 into `halves/idle2_threads_1.txt`, `_4`, `_8`, `_1b`. After SIGCONT its threads run again (10 R, 23 S) at 972% CPU. Halves against dense at THREADS=1 (M=48, 160, 320, 384): +13%, -32%, -35%, -40% (the first commit's: +23%, -31%, -29%, -30%).

Rerun at commit 2c78f791 on branch `perf/dmat-halves` (t5's m365; the split's loop no longer spills to the stack at M 48), 2026-12-15: tests rc 0 (07:24:55 to 07:29:24; `halves_tests_2c78f791.txt`, whole output `halves_tests_2c78f791_full.txt`): 3 passed (38 filtered out, against 36 before: the commit has two more tests), build rc 0 (07:29:24 to 07:32:45). Same pause by `i1274-dh370-work/halves3.sh` (one script, with a trap that sends SIGCONT on any exit): gamma's rii.py (pid 4058098) SIGSTOPped 07:32:45 to 07:32:56 (11 s; 33 threads in state T; load average 15.16 before, 12.99 ten seconds in, 12.77 after), `dmat_halves` at THREADS=1, 4, 8, 1 into `halves/idle3_threads_1.txt`, `_4`, `_8`, `_1b`. After SIGCONT its threads run again (10 R, 23 S) at 971% CPU. Halves against dense at THREADS=1 (M=48, 160, 320, 384): -7%, -33%, -39%, -38% (fab5ae4a: +13%, -32%, -35%, -40%).

FFT form of a skew-circulant D (t5's m372; multidouble PR #304, branch `perf/dmat-fft`, commit 8da52643 "field: run every FFT radix stage by one loop without divisions"), 2026-12-15, files in `fft/` (script `fft.sh`, stamps `stamps.log`): rustc 1.100.1, `RUSTFLAGS='-C target-cpu=native' CARGO_BUILD_JOBS=4 nice -n 10` for `cargo test --release --features mutate --test dmat_fft` (10:37:28 to 10:42:11, rc 0, 3 passed, including `control_fft_wrong_twiddles`, which passes by catching the wrong twiddles; `fft_tests.txt`) and `cargo build --release --example dmat_fft` (10:42:11 to 10:44:53, rc 0), then `THREADS=1 nice -n 10 dmat_fft` twice (`threads_1.txt`, `threads_1b.txt`, 10:44:53 to 10:44:55, rc 0). Gamma's rii.py (10 threads, about 975% CPU, not paused) ran beside all of it: load average 16.09 at the test start and 15.14 before the timings, on 12 hardware threads. The dense column is therefore inflated and noisy under that load (M=320 dense 232 us in the first file, 75 us in the second; idle dense M=320 reads about 22 us in `halves/idle3_threads_1.txt`), so the fft-against-dense change is not a clean figure; the fft column differs by 1 to 5% between the two files. Err columns do not depend on the load.

FFT form, idle rerun (t5's m373; no rebuild, binary at 8da52643): gamma's rii.py (pid 4058098) SIGSTOPped 10:45:40 to 10:45:50 (11 s, by `fft/fft_idle.sh`, with a trap that sends SIGCONT on any exit; all 33 threads in state T; load average 13.57 before, 11.72 ten seconds in, 11.74 after) and `dmat_fft` run at THREADS=1, 4, 8, 1 into `fft/idle_threads_1.txt`, `_4`, `_8`, `_1b`. After SIGCONT its threads run again (10 R, 23 S) at 977% CPU. The dense column now agrees with the idle halves runs (M=320 dense 22 us). The fft form against dense at THREADS=1 (M=48, 160, 320, 384): +82%, -30%, -62%, -67% (second file +82%, -30%, -62%, -68%); it is slower than dense at M=48 at every thread count.
