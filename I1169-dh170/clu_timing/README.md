# clu_timing: cost of `clu_logdet` before and after its libm-free hypot, ln and atan2 (multidouble#240)

Machine: dh170 (Linux x86-64, 8 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1169
Pull request: https://github.com/nmoinvaz/multidouble/pull/240. Written 4 Dec 2026.

Two crates with the same `src/main.rs`, built with `cargo build --release`:

| crate | multidouble | commit |
|---|---|---|
| `old/` | `~/Source/multidouble` at ff95a17 | the tree of main at 24dcd63 after #239 (`git rev-parse ff95a17^{tree} 24dcd63^{tree}` are equal) |
| `new/` | `~/Source/multidouble-clu` at e8abf30 | `src/` is the same at the PR's head 03ea55a (`git diff --stat e8abf30 03ea55a -- src` is empty) |

`main.rs` times `md::linalg::clu_logdet` (one thread, `par = false`) on a dense complex matrix of n = 8, 32, 128, 256 with a
splitmix64 fill, as the best of 7 timings of `reps` calls (`reps` = 2e6 / n³, at least 3). It prints the log-determinant
head, so each run also shows which floats changed.

| file | what it holds |
|---|---|
| `timing.log` | three runs of each binary, unpinned, dh170 at load 2.85 (11:26 UTC): the table in the PR |
| `timing_runs_pinned.txt` | five runs of each, pinned to one core (header `cpu1`), on a busier machine (12:33 UTC) |
| `timing_runs_unpinned_loaded.txt` | three runs of each, unpinned, on a busier machine (12:32 UTC) |
| `timing_table.py` | the median per n and the new/old ratio of each file |
| `timing_table.txt` | its output over the three files |

    python3 -I timing_table.py timing.log timing_runs_pinned.txt timing_runs_unpinned_loaded.txt

new / old, median over the runs:

| n | `timing.log` | pinned | unpinned, loaded |
|---|---|---|---|
| 8 | 3.17 | 2.52 | 2.40 |
| 32 | 1.75 | 1.54 | 1.42 |
| 128 | 1.08 | 1.06 | 1.06 |
| 256 | 1.03 | 1.02 | 1.03 |

The per-pivot cost is a constant: it shows at small n and fades as the O(n³) elimination takes over. The ratios are medians
of whole runs, each a best of 7, on a shared machine: the spread between the three files (2.4 to 3.2 at n = 8) is the
size of the load effect. They are not a confidence interval and not a bound. An earlier figure of "+3 to +10%, 3.2x" was
read from one run and is replaced by this table.
