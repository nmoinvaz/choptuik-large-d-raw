Builds that use many multidouble operations take hours and tens of gigabytes: `#[inline(always)]` copies each long body into every call site, and hp's release build over the crate takes 6 to 13 hours and 48 to 60 GB on Windows, and 86 minutes and over 25 GB on Linux, against 8 to 16 minutes and 3 to 10 GB with every site relaxed. This keeps `#[inline(always)]` only where lane operations have to inline into a `#[target_feature]` context and relaxes the rest to `#[inline]`. Measurements and the choice of files are in https://github.com/nmoinvaz/choptuik-large-d/issues/1122.

- `hot` and `outline` on the AVX2 and AVX-512 backends run their closure in one `#[target_feature]` function that is not forced into the caller. Lane intrinsics inline there, and a long closure is compiled once instead of in every caller.
- 813 sites in the dual, jet, field, series, any_order, explog and trig files and in dw's error-free transforms become `#[inline]`. 637 sites stay forced, in the backends (`simd`, `v8`, `v8_neon`), the `dd`, `qd` and `od` arithmetic and vector files, `linalg` and `pack`. Relaxing the `dd`, `qd`, `od`, vector, `linalg` or `pack` files put lane operations or dd, qd or od arithmetic out of line in a hot function, so they stay.

The assembly of the library, release build, before to after:

| target | instructions | largest function | lane calls | arithmetic calls |
|---|---|---|---|---|
| x86-64, runtime dispatch | 457,024 to 412,361 | 27,197 to 15,249 | 32 to 32 | 484 to 540 |
| x86-64-v3 | 374,328 to 341,953 | 19,474 to 11,059 | 0 to 0 | 480 to 536 |
| aarch64 | 224,792 to 195,106 | 18,827 to 10,862 | 0 to 0 | 372 to 378 |

Lane calls are calls to a `core::arch` intrinsic that should have been inline. The 32 on x86-64 are in the code before the change. In the dispatched `dd`, `qd`, `od`, dual and jet probes there are none on any target, with rustc 1.94.0 and 1.99.1. The series probes had lane calls before, and have no more now:

| dispatched probe | lane calls, x86-64 | lane calls, x86-64-v3 |
|---|---|---|
| `mullow_dd` | 703 to 663 | 247 to 235 |
| `mullow_od` | 539 to 539 | 189 to 189 |
| `mullow_qd` | 1634 to 580 | 556 to 202 |
| `relaxed_qd` | 4534 to 580 | 1492 to 202 |

Arithmetic calls are out-of-line calls into the `dd`, `qd`, `od`, vector, dual, jet, field, explog and trig modules; they rise because the relaxed ones are no longer copied into every caller.

hp, release build over multidouble with this change on `release/5.1` at 0d9c688, which differs from this base in `src/series.rs` alone (Fedora, i7-8700, rustc 1.99.1, `-C target-cpu=native`, low-memory profile: LTO off, 16 codegen units, 4 jobs): 20 min 34 s and 3.88 GB peak RSS. The machine was at 1-min load 12 to 18 during the build, so the time is not comparable with the 9 to 10 minutes of the variants that relax every site, which ran at load 3 to 8. The baseline does not build on that machine inside 25 GiB.

The same hp build gives the same hashes as the baseline for the quad- and octo-double residuals and the quad-double Jacobian at D 1291, and for the quad- and octo-double residuals and the quad- and double-double Jacobian horizon rows at D 6666; the baseline's were made on a different machine and instruction set (NEON), and the one-ulp control fires. Records: https://github.com/nmoinvaz/choptuik-large-d-raw/tree/64ae3b26e/I1122-dh370

The x86-64 runtime is not measured. The aarch64 runtime was measured on two earlier variants (every site relaxed, and a selective one), the worst call at 1.04 of the baseline, and not on this one; each of its aarch64 probes is at most 1.7% larger than before. On x86-64-v3 the `qd_add` and `qd_mul` probes of the native-compiled backend grow from 401 to 722 and from 499 to 812 instructions, as they do with every site relaxed (722 and 812). rustc 1.89, the MSRV, compiles the library on x86-64 in CI; its assembly was not inspected.
