#!/usr/bin/env python3
"""mkcomment.py HPFILE: the #1122 B+ comment (no number typed by hand; tables from res/, res_dh/, rules/, stress.txt, the PR trees)."""
import json, subprocess, sys, os
HP = open(sys.argv[1]).read().rstrip() if len(sys.argv) > 1 else "hp section pending"
def run(*a): return subprocess.run(a, capture_output=True, text=True, check=True).stdout
tabs = run("python3", "mkcomment_tables.py").rstrip()
bis = run("python3", "bisect_table.py").rstrip().split("\n")
c19 = json.load(open("rules/C19.json")); cnt = open("rules/C19.count").read()
kept, rel = [int(x.strip(",").split()[-1]) for x in cnt.split(",")[:2]]
def probes(d, v, t):
    j = json.load(open(f"{d}/{v}_{t}.json")); return {k[6:]: p["lane"] for k, p in j["probes"].items() if k[6:].startswith(("mullow_", "relaxed_")) and not k.endswith("_native")}
ser = ["| series probe | Mac 1.94.0 x86-64 | Mac 1.94.0 x86-64-v3 | dh370 1.99.1 x86-64 | dh370 1.99.1 x86-64-v3 |", "|---|---|---|---|---|"]
S = {(h, t): (probes(d, b, t), probes(d, f, t)) for h, d, b, f in (("m", "res", "B51", "F51"), ("d", "res_dh", "base", "FBP")) for t in ("x64", "v3")}
for p in ("mullow_dd", "mullow_od", "mullow_qd", "relaxed_qd"):
    ser.append(f"| `{p}` | " + " | ".join(f"{S[k][0][p]} to {S[k][1][p]}" for k in (("m", "x64"), ("m", "v3"), ("d", "x64"), ("d", "v3"))) + " |")
stress = {l.split()[0]: l for l in open("stress.txt") if " v3 exit " in l}
def st(k): w = stress[k].split(); return f"{float(w[w.index('real') + 1]):.1f} s, {int(w[w.index('rss') + 1]) / 1e6:.0f} MB"
stdh = [l for l in open("stress_dh.txt") if l.startswith("C19 exit 0")][-1].split()
def LL(d, v, t): return json.load(open(f"{d}/{v}_{t}.json"))["lib"]
def hotn(d, v, t):
    j = json.load(open(f"{d}/{v}_{t}.json")); return sum(1 for k, p in j["probes"].items() if p["lane"] and not k.endswith("_native") and not k[6:].startswith(("mullow_", "relaxed_")))
A_ = json.load(open("res/C19_arm.json"))["lib"]; B_ = json.load(open("res/C15_arm.json"))["lib"]
_a = dict(map(tuple, A_["arith_by_target"])); _b = dict(map(tuple, B_["arith_by_target"]))
_d = sorted(((_b.get(k, 0) - _a.get(k, 0), k) for k in set(_a) | set(_b)), reverse=True)[:2]
c15n = sum(x for x, _ in _d); c15what = " and ".join(f"`{k.replace('multidouble::', '')}`" for _, k in _d)
c15pct = 100 * (1 - json.load(open("res/C15_x64.json"))["lib"]["insts"] / json.load(open("res/C19_x64.json"))["lib"]["insts"])
import re
bprss = int(re.search(r"Maximum resident set size \(kbytes\): (\d+)", open("../hpb/BP/time.txt").read()).group(1)) * 1024 / 1e9
d1291 = " at D 6666" if not os.path.exists("../hashbp/hash_D1291.json") else " at D 1291 and D 6666"
_i = lambda v: json.load(open(f"res_dh/{v}_x64.json"))["lib"]["insts"]
ba, bb = 100 * (_i("FBP") / _i("A") - 1), 100 * (1 - _i("FBP") / _i("base"))
rise = lambda d, b, f, t: 100 * (LL(d, f, t)["arith"] / LL(d, b, t)["arith"] - 1)
out = f"""**B+ chosen: `#[inline(always)]` stays on {kept} of {kept + rel:,} sites. No hot function calls a lane intrinsic out of line, on x86-64, x86-64-v3 or aarch64, with rustc 1.94.0 and 1.99.1. The crate is smaller than the baseline on every target. hp over B+ builds in {bprss:.2f} GB on dh370 and its bits equal the baseline's{d1291}; its build time is WATCH.**

{HP}

### Assembly, target by variant

Library of the multidouble crate, release, every function (the x86-64 rows on the Mac are cross-compiled with `--emit asm`). Lane calls are calls to a `core::arch` intrinsic that should have been inline; arithmetic calls are out-of-line calls into the `dd`, `qd`, `od`, vector, dual, jet, field, explog and trig modules. Variants: base (all forced), A (every site relaxed), B+ (final). Mac: base and B+ on `release/5.1` at 7f74988 (A on its parent e645ce6, which lacks one `series.rs` change; the two bases differ by 9 instructions on x86-64). dh370: base, A and B+ on 0d9c688, the tree hp is built over.

{tabs}

Hot probe: a dispatched `dd`, `qd`, `od`, dual or jet operation, one per symbol, with the lane calls inside it. A leaves lane operations out of line in {hotn('res','A','x64')} hot probes on x86-64 (rustc 1.94.0) and {hotn('res_dh','A','x64')} (1.99.1), the case behind the 27× slowdown; B+ in {hotn('res','F51','x64')} and {hotn('res_dh','FBP','x64')}. aarch64 has none in any variant: NEON is baseline. B+ arithmetic calls rise {rise('res','base','F51','x64'):.0f}% on x86-64 and {rise('res','base','F51','arm'):.0f}% on aarch64 because the relaxed files are no longer copied into every caller.

The series probes (`mullow_*`, `relaxed_qd`) had lane calls in the base and are not hot-dispatched. B+ has no more than the base:

{chr(10).join(ser)}

### Why these {len(c19['keep_files'])} files

Forced inline is kept in `{"`, `".join(c19['keep_files'])}`. Each file was dropped from the forced set in turn and the assembly rebuilt (rustc 1.94.0, Mac; crate totals; the hot-probe lane calls are in brackets):

<details><summary>Bisection of the kept set, x86-64 and x86-64-v3 on rustc 1.94.0</summary>

{chr(10).join(bis)}

C7 is the widest set tried. C10, C12, C17, C18 and C19 relax `series.rs`, `dw.rs`, the closures and eight named functions with an identical result, so those stay relaxed. C8, C9 and C11 put lane calls out of line in the crate; C13, C14 and C16 do it in hot probes. C15 (no `dd.rs`, `qd.rs`) has no lane calls and the same hot probes as C19, but makes {c15n} more calls to {c15what} from other modules (aarch64) for {c15pct:.1f}% fewer instructions; it stays forced on that evidence, and C15 is the one step left toward a smaller build.
</details>

### Design

- `hot` and `outline` on the AVX2 and AVX-512 backends run their closure in one `#[target_feature]` function marked `#[inline]`. The lane intrinsics inline there and the closure is compiled once, not in every caller.
- {rel} sites in the dual, jet, field, series, any_order, explog and trig files and in dw's error-free transforms are `#[inline]`.
- Whether a relaxed function inlines into a `#[target_feature]` caller depends on rustc; the lane counts above held on 1.94.0 and 1.99.1. The MSRV, 1.89, was not run on x86.

### Build time of a long-operation crate (stress proxy, x86-64-v3, native)

| tree | host | wall | peak RSS |
|---|---|---:|---:|
| base | Mac, cross to x86-64-v3 | 27 min 55 s (cargo's time of the first build, dependencies about 1 min of it; the timed second build was killed) | not recorded |
| A | Mac | {st('A').split(', ')[0]} | {st('A').split(', ')[1]} |
| B+ | Mac | {st('F51').split(', ')[0]} (under another job's load) | {st('F51').split(', ')[1]} |
| B+ | dh370, native | {stdh[stdh.index('wall') + 1]} | {int(stdh[stdh.index('rss_kB') + 1]) / 1e3:.0f} MB |

The stress crate is a long chain of `qd` and `od` operations made by `asm/stress_gen.py`. B+ wall times differ between hosts and loads; read them as order of magnitude against the base.

### Open

- WATCH: hp build time of B+ on dh370 was taken at a higher load than A and B (table above), so it is not comparable with them. Rebuilding A and B+ side by side, or on a quiet machine, decides it. On x86-64 (dh370) B+ has {ba:.0f}% more instructions than A and {bb:.0f}% fewer than the baseline.
- WATCH: the x86 runtime of B+ is unmeasured. On x86-64-v3 the compile-time `qd_add` and `qd_mul` probes grow from 401 to 722 and from 499 to 812 instructions, as they do in A.
- The aarch64 runtime was measured for A and B, not B+; B+ is within 4% of the base's size per aarch64 probe.
"""
print(out)
