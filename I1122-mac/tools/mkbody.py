#!/usr/bin/env python3
"""mkbody.py BASE NEW KEPT RELAXED HPFILE: the PR body, its asm tables from mkpr.py, the hp section from HPFILE"""
import subprocess, sys
base, new, kept, relaxed, hp = sys.argv[1:6]
out = subprocess.run([sys.executable, "mkpr.py", base, new], capture_output=True, text=True, check=True).stdout.split("\nprobes other")[0]
crate, probes = out.strip().split("\n\n")
hpt = open(hp).read().rstrip() if hp != "-" else "To be measured."
print(f"""Builds that use many multidouble operations take hours and tens of gigabytes: `#[inline(always)]` copies each long body into every call site, and hp's release build over the crate takes 6 to 13 hours and 48 to 60 GB on Windows, and 86 minutes and over 25 GB on Linux. This keeps `#[inline(always)]` only where lane operations have to inline into a `#[target_feature]` context and relaxes the rest to `#[inline]`. Measurements and the choice of files are in https://github.com/nmoinvaz/choptuik-large-d/issues/1122.

- `hot` and `outline` on the AVX2 and AVX-512 backends run their closure in one `#[target_feature]` function that is not forced into the caller. Lane intrinsics inline there, and a long closure is compiled once instead of in every caller.
- {relaxed} sites in the dual, jet, field, series, any_order, explog and trig files and in dw's error-free transforms become `#[inline]`. {kept} sites stay forced, in the backends (`simd`, `v8`, `v8_neon`), the `dd`, `qd` and `od` arithmetic and vector files, `linalg` and `pack`. Relaxing the `dd`, `qd`, `od`, vector, `linalg` or `pack` files put lane operations or dd, qd or od arithmetic out of line in a hot function, so they stay.

The assembly of the library, release build, before to after:

{crate}

Lane calls are calls to a `core::arch` intrinsic that should have been inline. The 32 on x86-64 are in the code before the change. In the dispatched `dd`, `qd`, `od`, dual and jet probes there are none on any target, with rustc 1.94.0 and 1.99.1. The series probes had lane calls before, and have no more now:

{probes}

Arithmetic calls are out-of-line calls into the `dd`, `qd`, `od`, vector, dual, jet, field, explog and trig modules; they rise because the relaxed ones are no longer copied into every caller.

{hpt}

The x86-64 runtime is not measured. The aarch64 runtime was measured on two earlier variants (every site relaxed, and a selective one), the worst call at 1.04 of the baseline, and not on this one; each of its aarch64 probes is within 4% of its size before. On x86-64-v3 the `qd_add` and `qd_mul` probes of the compile-time backend grow from 401 to 722 and from 499 to 812 instructions, as they do with every site relaxed. rustc 1.89, the MSRV, was not checked on x86-64.""")
