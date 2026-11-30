#!/usr/bin/env python3
"""mkbody2.py KIND BASE REF NEW RELAXED KEPT HPFILE RUNFILE: the body of the gated-rule PR (#222 on 5.1, #223 on main).

KIND main|5.1; BASE = asm variant of the branch's base (res/BASE_*.json), REF = the base with the branch's first commit only,
NEW = the gated tree; RELAXED and KEPT the site counts; HPFILE and RUNFILE (or -) are text files for the hp and runtime
paragraphs. Run in asm/. Every number in the output comes from res/*.json or the two files.
"""
import json
import subprocess
import sys

kind, base, ref, new, relaxed, kept, hpf, runf = sys.argv[1:9]
J = lambda v, t: json.load(open(f"res/{v}_{t}.json"))
tab = subprocess.run([sys.executable, "mkpr.py", base, new], capture_output=True, text=True, check=True).stdout
crate = tab.strip().split("\n\n")[0]
rd = lambda f: ("\n\n" + open(f).read().rstrip()) if f != "-" else ""


def worse(a, b, t):
    A, B = J(a, t)["probes"], J(b, t)["probes"]
    return [(k, A[k]["lane"], B[k]["lane"]) for k in B if k in A and B[k]["lane"] > A[k]["lane"]]


def same(a, b, t):
    A, B = J(a, t)["probes"], J(b, t)["probes"]
    ks = [k for k in B if k in A]
    return sum(1 for k in ks if A[k]["insts"] == B[k]["insts"] and A[k]["lane"] == B[k]["lane"]), len(ks)


s, n = same(ref, new, "x64")
lib = lambda v, t: J(v, t)["lib"]
w3 = worse(base, new, "v3")
nn = []  # calls in the worse probes that are not avx512f
for k, _, _ in w3:
    p = J(new, "v3")["probes"][k]
    cnt = sum(c for _, c in p["lane_by_target"])
    nn += [(k, nm, c) for nm, c in p["lane_by_target"] if "avx512" not in nm]
    assert cnt == p["lane"], (k, cnt, p["lane"])  # lane_by_target is complete for this probe
assert not nn, nn
w3max = max(w3, key=lambda x: x[2]) if w3 else None
w4 = worse(base, new, "v4")
wa = worse(base, new, "arm")
w64 = worse(base, new, "x64")
w64r = worse(ref, new, "x64")
sm = lambda v, t: sum(p["lane"] for p in J(v, t)["probes"].values())
first = kind == "main"
fmt = lambda w: ", ".join(f"`{k[6:]}` {a} to {b}" for k, a, b in w[:4]) + ("" if len(w) <= 4 else ", ...")
g64 = ("Against the base no probe has more lane calls." if not w64 else
       f"Against the base {len(w64)} {'probe has' if len(w64) == 1 else 'probes have'} more lane calls ({fmt(w64)}); the first commit alone gives {len(worse(base, ref, 'x64'))} of them.")
g3 = (f"No probe has more lane calls than before; the probes' total is {sm(base, 'v3')} to {sm(new, 'v3')}." if not w3 else
      f"{len(w3)} of {len(J(new, 'v3')['probes'])} probes have more `_mm512_*` calls than before (up to {w3max[2]} in `{w3max[0][6:]}`), all in the AVX-512 backend, which the runtime check selects only on a host with AVX-512; a build for AVX-512 hosts has `avx512f` and none of them. The probes' total is {sm(base, 'v3')} to {sm(new, 'v3')}. A v3 build run on an AVX-512 host pays for them.")
print(f"""Builds that use many multidouble operations take hours and tens of gigabytes: `#[inline(always)]` copies each long body into every call site, and hp's release build over the crate takes 6 to 13 hours and 48 to 60 GB on Windows, and 86 minutes and over 25 GB on Linux, against 8 to 16 minutes and 3 to 10 GB with every site relaxed. This relaxes the forced inlining to `#[inline]` where the build already has the lane features, on aarch64 and on x86 with AVX2 enabled (`-C target-cpu=native`), and keeps it on generic x86-64. There a relaxed helper that takes lane vectors can be left out of line, and out of line it compiles without the features, so each intrinsic in it becomes a call. CI builds generic x86-64 and compiles what it did before. Measurements and the choice of files are in https://github.com/nmoinvaz/choptuik-large-d/issues/1122.

- `hot` and `outline` on the AVX2 and AVX-512 backends run their closure in one `#[target_feature]` function that is not forced into the caller. Lane intrinsics inline there, and a long closure is compiled once instead of in every caller.
- {relaxed} sites in the dual, jet, field, series, any_order, explog and trig files and in dw's error-free transforms read `#[cfg_attr(any(target_arch = "aarch64", target_feature = "avx2"), inline)]` and `#[cfg_attr(not(any(target_arch = "aarch64", target_feature = "avx2")), inline(always))]`. {kept} sites stay forced in every build, in the backends (`simd`, `v8`, `v8_neon`), the `dd`, `qd` and `od` arithmetic and vector files, `linalg` and `pack`. Relaxing the `dd`, `qd`, `od`, vector, `linalg` or `pack` files put lane operations or dd, qd or od arithmetic out of line in a hot function, so they stay.

The assembly of the library, release build, before to after (before: the base of this branch):

{crate}

Lane calls are calls to a `core::arch` intrinsic that should have been inline. The 32 on x86-64 are in the code before the change.

- Generic x86-64: the assembly of {s} of {n} probes is identical to the branch's first commit alone, and the library's is {lib(ref, "x64")["insts"]:,} instructions and {lib(ref, "x64")["lane"]} lane calls both ways. {g64}
- x86-64-v3: the library has no lane calls, before or after. {g3}
- x86-64-v4: {len(w4)} probes with more lane calls. aarch64: {len(wa)}.

{rd(hpf)}{rd(runf)}""")
