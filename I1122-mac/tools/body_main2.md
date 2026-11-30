Builds that use many multidouble operations take hours and tens of gigabytes: `#[inline(always)]` copies each long body into every call site, and hp's release build over the crate takes 6 to 13 hours and 48 to 60 GB on Windows, and 86 minutes and over 25 GB on Linux, against 8 to 16 minutes and 3 to 10 GB with every site relaxed. This relaxes the forced inlining to `#[inline]` where the build already has the lane features, on aarch64 and on x86 with AVX2 enabled (`-C target-cpu=native`), and keeps it on generic x86-64. There a relaxed helper that takes lane vectors can be left out of line, and out of line it compiles without the features, so each intrinsic in it becomes a call. CI builds generic x86-64 and compiles what it did before. Measurements and the choice of files are in https://github.com/nmoinvaz/choptuik-large-d/issues/1122.

- `hot` and `outline` on the AVX2 and AVX-512 backends run their closure in one `#[target_feature]` function that is not forced into the caller. Lane intrinsics inline there, and a long closure is compiled once instead of in every caller.
- 943 sites in the dual, jet, field, series, any_order, explog and trig files and in dw's error-free transforms read `#[cfg_attr(any(target_arch = "aarch64", target_feature = "avx2"), inline)]` and `#[cfg_attr(not(any(target_arch = "aarch64", target_feature = "avx2")), inline(always))]`. 682 sites stay forced in every build, in the backends (`simd`, `v8`, `v8_neon`), the `dd`, `qd` and `od` arithmetic and vector files, `linalg` and `pack`. Relaxing the `dd`, `qd`, `od`, vector, `linalg` or `pack` files put lane operations or dd, qd or od arithmetic out of line in a hot function, so they stay.

The assembly of the library, release build, before to after (before: the base of this branch):

| target | instructions | largest function | lane calls | arithmetic calls |
|---|---|---|---|---|
| x86-64, runtime dispatch | 461,796 to 459,102 | 27,197 to 27,197 | 32 to 32 | 488 to 488 |
| x86-64-v3 | 378,115 to 345,670 | 19,474 to 11,059 | 0 to 0 | 484 to 542 |
| aarch64 | 228,252 to 198,596 | 18,827 to 10,862 | 0 to 0 | 384 to 389 |

Lane calls are calls to a `core::arch` intrinsic that should have been inline. The 32 on x86-64 are in the code before the change.

- Generic x86-64: the assembly of 112 of 112 probes is identical to the branch's first commit alone, and the library's is 459,102 instructions and 32 lane calls both ways. Against the base 1 probe has more lane calls (`ln_qu` 0 to 8); the first commit alone gives 1 of them.
- x86-64-v3: the library has no lane calls, before or after. 19 of 112 probes have more `_mm512_*` calls than before (up to 937 in `qv_ln`), all in the AVX-512 backend, which the runtime check selects only on a host with AVX-512; a build for AVX-512 hosts has `avx512f` and none of them. The probes' total is 6466 to 5559. A v3 build run on an AVX-512 host pays for them.
- x86-64-v4: 0 probes with more lane calls. aarch64: 0.


