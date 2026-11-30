**B+ chosen: `#[inline(always)]` stays on 637 of 1,450 sites. No hot function calls a lane intrinsic out of line, on x86-64, x86-64-v3 or aarch64, with rustc 1.94.0 and 1.99.1. The crate is smaller than the baseline on every target. hp over B+ builds in 3.88 GB on dh370 and its bits equal the baseline's at D 1291 and D 6666; its build time is WATCH.**

hp, release build over multidouble with each variant on dh370 (Fedora, i7-8700, rustc 1.99.1, `-C target-cpu=native`, low-memory profile: LTO off, 16 codegen units, 4 jobs, nice 10), as `maturin build --release`:

| variant | wall | user CPU | peak RSS (`time -v`) | sampled peak, largest rustc | 1-min load during the build | exit |
|---|---:|---:|---:|---:|---|---:|
| A, every site relaxed | 9 min 38 s | 1218 s | 3.79 GB | 3.03 GB | 2.6 to 7.6 | 0 |
| B, selective | 9 min 8 s | 1196 s | 3.82 GB | 3.26 GB | 4.6 to 7.6 | 0 |
| B+ (final) | 20 min 34 s | 2733 s | 3.88 GB | 3.70 GB | 11.6 to 17.6 | 0 |

B+ is within the 5 GB bound (3.88 GB). Its wall time (2.1× A's) and CPU time (2.2× A's) were taken at 1-min load 12 to 18 beside other jobs (A and B at 2.6 to 7.6), so they are not comparable: WATCH. The baseline does not build on this machine inside 25 GiB.

Bits of the B+ hp build against the stored baseline hashes (`hash_s.py`, 4 threads, `hpkernel` AVX2 from `site_BP`; the stored files are the baseline's on mm5, NEON, and A and B on mm5 equal them):

| state | call | stored baseline | B+ on dh370 | verdict |
|---|---|---|---|---|
| D6666 | qd residual_s | `26cb9173f50471b6` | `26cb9173f50471b6` | OK |
| D6666 | od residual_s | `1ba6edc5af44b1d3` | `1ba6edc5af44b1d3` | OK |
| D6666 | qd J horizon rows, 6 columns | `30deccc80b8279b3` | `30deccc80b8279b3` | OK |
| D6666 | dd J horizon rows, 6 columns | `1aa96f27f205755d` | `1aa96f27f205755d` | OK |
| D6666 | control: one ulp in the input | | fired | OK |
| D1291 | qd residual_s | `8b96ce6e1f65792b` | `8b96ce6e1f65792b` | OK |
| D1291 | od residual_s | `a03dfcdf33a7d178` | `a03dfcdf33a7d178` | OK |
| D1291 | qd jacobian_s | `8f8a14fdfb12fe48` | `8f8a14fdfb12fe48` | OK |
| D1291 | control: one ulp in the input | | fired | OK |

`hash_s.py --compare` of the stored files with the B+ files prints ALL IDENTICAL; with one digit of a stored hash changed it reports the difference (`compare_D6666_planted.txt`, `compare_D1291_planted.txt`).

### Assembly, target by variant

Library of the multidouble crate, release, every function (the x86-64 rows on the Mac are cross-compiled with `--emit asm`). Lane calls are calls to a `core::arch` intrinsic that should have been inline; arithmetic calls are out-of-line calls into the `dd`, `qd`, `od`, vector, dual, jet, field, explog and trig modules. Variants: base (all forced), A (every site relaxed), B+ (final). Mac: base and B+ on `release/5.1` at 7f74988 (A on its parent e645ce6, which lacks one `series.rs` change; the two bases differ by 9 instructions on x86-64). dh370: base, A and B+ on 0d9c688, the tree hp is built over.

| rustc | target | variant | instructions | largest function | lane calls | arithmetic calls | hot probes with a lane call |
|---|---|---|---:|---:|---:|---:|---|
| Mac, rustc 1.94.0 | x86-64, runtime dispatch | base | 457,024 | 27,197 | 32 | 484 | 0 |
| Mac, rustc 1.94.0 | x86-64, runtime dispatch | A | 357,298 | 10,838 | 2660 | 1291 | 16 (dd_add, dd_div, dd_mul, du_mul, jet_mul, od_add, od_mul, od_sqrt, ojet_mul, ou_mul, qd_add, qd_div, qd_mul, qd_sqrt, qjet_mul, qu_mul) |
| Mac, rustc 1.94.0 | x86-64, runtime dispatch | B+ | 412,361 | 15,249 | 32 | 540 | 0 |
| Mac, rustc 1.94.0 | x86-64-v3 | base | 374,328 | 19,474 | 0 | 480 | 0 |
| Mac, rustc 1.94.0 | x86-64-v3 | A | 285,471 | 7,718 | 1150 | 878 | 14 (dd_add, dd_div, du_mul, od_add, od_mul, od_sqrt, ojet_mul, ou_mul, qd_add, qd_div, qd_mul, qd_sqrt, qjet_mul, qu_mul) |
| Mac, rustc 1.94.0 | x86-64-v3 | B+ | 341,953 | 11,059 | 0 | 536 | 0 |
| Mac, rustc 1.94.0 | aarch64 | base | 224,792 | 18,827 | 0 | 372 | 0 |
| Mac, rustc 1.94.0 | aarch64 | A | 143,688 | 5,629 | 0 | 550 | 0 |
| Mac, rustc 1.94.0 | aarch64 | B+ | 195,106 | 10,862 | 0 | 378 | 0 |
| dh370, rustc 1.99.1 | x86-64, runtime dispatch | base | 458,496 | 27,295 | 0 | 478 | 0 |
| dh370, rustc 1.99.1 | x86-64, runtime dispatch | A | 346,531 | 10,815 | 85 | 1263 | 11 (od_add, od_mul, od_sqrt, ojet_mul, ou_mul, qd_add, qd_div, qd_mul, qd_sqrt, qjet_mul, qu_mul) |
| dh370, rustc 1.99.1 | x86-64, runtime dispatch | B+ | 412,451 | 15,367 | 0 | 534 | 0 |
| dh370, rustc 1.99.1 | x86-64-v3 | base | 372,986 | 19,555 | 0 | 477 | 0 |
| dh370, rustc 1.99.1 | x86-64-v3 | A | 282,123 | 7,618 | 45 | 878 | 11 (od_add, od_mul, od_sqrt, ojet_mul, ou_mul, qd_add, qd_div, qd_mul, qd_sqrt, qjet_mul, qu_mul) |
| dh370, rustc 1.99.1 | x86-64-v3 | B+ | 339,646 | 10,957 | 0 | 533 | 0 |

Hot probe: a dispatched `dd`, `qd`, `od`, dual or jet operation, one per symbol, with the lane calls inside it. A leaves lane operations out of line in 16 hot probes on x86-64 (rustc 1.94.0) and 11 (1.99.1), the case behind the 27× slowdown; B+ in 0 and 0. aarch64 has none in any variant: NEON is baseline. B+ arithmetic calls rise 12% on x86-64 and 1% on aarch64 because the relaxed files are no longer copied into every caller.

The series probes (`mullow_*`, `relaxed_qd`) had lane calls in the base and are not hot-dispatched. B+ has no more than the base:

| series probe | Mac 1.94.0 x86-64 | Mac 1.94.0 x86-64-v3 | dh370 1.99.1 x86-64 | dh370 1.99.1 x86-64-v3 |
|---|---|---|---|---|
| `mullow_dd` | 703 to 663 | 247 to 235 | 12 to 12 | 4 to 4 |
| `mullow_od` | 539 to 539 | 189 to 189 | 9 to 9 | 3 to 3 |
| `mullow_qd` | 1634 to 580 | 556 to 202 | 12 to 12 | 4 to 4 |
| `relaxed_qd` | 4534 to 580 | 1492 to 202 | 96 to 12 | 32 to 4 |

### Why these 12 files

Forced inline is kept in `simd.rs`, `v8.rs`, `v8_neon.rs`, `dd.rs`, `qd.rs`, `od.rs`, `dv.rs`, `qv.rs`, `ov.rs`, `linalg.rs`, `pack.rs`, `pack/dec.rs`. Each file was dropped from the forced set in turn and the assembly rebuilt (rustc 1.94.0, Mac; crate totals; the hot-probe lane calls are in brackets):

<details><summary>Bisection of the kept set, x86-64 and x86-64-v3 on rustc 1.94.0</summary>

| set | forced inline kept, against C7 | x86-64: crate lane calls (in hot probes), arithmetic calls, instructions | x86-64-v3: same | aarch64: arithmetic calls, instructions |
|---|---|---|---|---|
| C7 | C7 itself | 32 (0), 540, 412,313 | 0 (0), 536, 341,825 | 377, 195,103 |
| C10 | no `series.rs` | 32 (0), 540, 412,313 | 0 (0), 536, 341,825 | 377, 195,103 |
| C12 | no `dw.rs`, `series.rs` | 32 (0), 540, 412,313 | 0 (0), 536, 341,825 | 377, 195,103 |
| C17 | no `dw.rs`, `series.rs`; closures relaxed | 32 (0), 540, 412,313 | 0 (0), 536, 341,825 | 377, 195,103 |
| C18 | no `dw.rs`, `series.rs`; 8 named functions relaxed | 32 (0), 540, 412,313 | 0 (0), 536, 341,825 | 377, 195,103 |
| C19 (final) | no `dw.rs`, `series.rs`; closures relaxed; 8 named functions relaxed | 32 (0), 540, 412,313 | 0 (0), 536, 341,825 | 377, 195,103 |
| C8 | no `pack.rs`, `pack/dec.rs` | 221 (0), 540, 411,513 | 79 (0), 536, 339,609 | 377, 194,132 |
| C9 | no `linalg.rs` | 722 (0), 532, 399,867 | 247 (0), 528, 328,310 | 373, 184,665 |
| C11 | no `series.rs`, `pack/dec.rs` | 77 (0), 540, 411,072 | 23 (0), 536, 340,345 | 377, 194,741 |
| C13 | no `dv.rs`, `qv.rs`, `ov.rs`, `series.rs` | 387 (1698), 638, 414,158 | 129 (616), 581, 343,341 | 385, 192,580 |
| C14 | no `dd.rs`, `qd.rs`, `od.rs`, `series.rs` | 32 (96), 628, 381,472 | 0 (40), 624, 313,792 | 432, 178,941 |
| C15 | no `dd.rs`, `dw.rs`, `qd.rs`, `series.rs` | 32 (0), 581, 405,288 | 0 (0), 577, 335,170 | 400, 191,782 |
| C16 | no `dw.rs`, `od.rs`, `series.rs` | 32 (96), 587, 388,497 | 0 (40), 583, 320,447 | 409, 182,262 |

C7 is the widest set tried. C10, C12, C17, C18 and C19 relax `series.rs`, `dw.rs`, the closures and eight named functions with an identical result, so those stay relaxed. C8, C9 and C11 put lane calls out of line in the crate; C13, C14 and C16 do it in hot probes. C15 (no `dd.rs`, `qd.rs`) has no lane calls and the same hot probes as C19, but makes 39 more calls to `qd::QD::sloppy_mul` and `qd::QD::sloppy_add` from other modules (aarch64) for 1.7% fewer instructions; it stays forced on that evidence, and C15 is the one step left toward a smaller build.
</details>

### Design

- `hot` and `outline` on the AVX2 and AVX-512 backends run their closure in one `#[target_feature]` function marked `#[inline]`. The lane intrinsics inline there and the closure is compiled once, not in every caller.
- 813 sites in the dual, jet, field, series, any_order, explog and trig files and in dw's error-free transforms are `#[inline]`.
- Whether a relaxed function inlines into a `#[target_feature]` caller depends on rustc; the lane counts above held on 1.94.0 and 1.99.1. The MSRV, 1.89, was not run on x86.

### Build time of a long-operation crate (stress proxy, x86-64-v3, native)

| tree | host | wall | peak RSS |
|---|---|---:|---:|
| base | Mac, cross to x86-64-v3 | 27 min 55 s (cargo's time of the first build, dependencies about 1 min of it; the timed second build was killed) | not recorded |
| A | Mac | 22.2 s | 239 MB |
| B+ | Mac | 49.5 s (under another job's load) | 309 MB |
| B+ | dh370, native | 0:19.58 | 287 MB |

The stress crate is a long chain of `qd` and `od` operations made by `asm/stress_gen.py`. B+ wall times differ between hosts and loads; read them as order of magnitude against the base.

### Open

- WATCH: hp build time of B+ on dh370 was taken at a higher load than A and B (table above), so it is not comparable with them. Rebuilding A and B+ side by side, or on a quiet machine, decides it. On x86-64 (dh370) B+ has 19% more instructions than A and 10% fewer than the baseline.
- WATCH: the x86 runtime of B+ is unmeasured. On x86-64-v3 the compile-time `qd_add` and `qd_mul` probes grow from 401 to 722 and from 499 to 812 instructions, as they do in A.
- The aarch64 runtime was measured for A and B, not B+; B+ is within 4% of the base's size per aarch64 probe.

