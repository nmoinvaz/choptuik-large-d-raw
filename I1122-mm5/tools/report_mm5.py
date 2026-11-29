#!/usr/bin/env python3
"""Markdown tables of the mm5 part of #1122 from the files in one folder (no number is typed by hand).

    python3 report_mm5.py DIR [--bar 1.05]

DIR holds out_base/, out_A/, out_B/ (hash_D*.json, hash.log), out_bench/ (bench_D*.jsonl, bench_load.log, bench.log) and the
builds' time.txt, watch.log, site.txt, env.txt. Tables: builds, hash equality per call (base against A and B), runtime
medians per kernel and call with the ratio to the baseline (the bar: no call more than --bar slower), and the load.
"""
import collections
import glob
import json
import os
import re
import statistics
import sys


def builds(d):
    rows = []
    for v in ("A", "B"):
        o = os.path.join(d, "out_" + v)
        if not os.path.exists(os.path.join(o, "time.txt")):
            continue
        t = open(os.path.join(o, "time.txt")).read()
        if not re.search(r"([\d.]+)\s+real", t):
            continue
        real = float(re.search(r"([\d.]+)\s+real", t).group(1))
        mx = int(re.search(r"(\d+)\s+maximum resident set size", t).group(1))
        w = open(os.path.join(o, "watch.log")).read()
        pk = re.search(r"peak build rss \(sampled, 10 s\) (\d+) kB", w)
        site = open(os.path.join(o, "site.txt")).read().split() if os.path.exists(os.path.join(o, "site.txt")) else ["?", "?"]
        ex = open(os.path.join(o, "exit.txt")).read().strip() if os.path.exists(os.path.join(o, "exit.txt")) else "?"
        rows.append((v, real, mx, int(pk.group(1)) * 1024 if pk else 0, site[-1], ex))
    L = ["| variant | wall | peak RSS, largest process (`time -l`) | sampled tree peak (10 s) | isa | exit |", "|---|---:|---:|---:|---|---|",
         "| baseline (fastmul7 record) | 2035.12 s (33.9 min) | 20.65 GB | 20.06 GB | neon | 0 |"]
    for v, real, mx, pk, isa, ex in rows:
        L.append(f"| {v} | {real:.2f} s ({real / 60:.1f} min) | {mx / 1e9:.2f} GB | {pk / 1e9:.2f} GB | {isa} | {ex} |")
    return L


def hashes(d):
    L, bad = [], 0
    for st in ("D1291", "D6666"):
        J = {}
        for v in ("base", "A", "B"):
            p = os.path.join(d, f"out_{v}", f"hash_{st}.json")
            if os.path.exists(p):
                J[v] = json.load(open(p))
        if "base" not in J:
            continue
        L += ["", f"{st}", "", "| call | base | A | B | verdict |", "|---|---|---|---|---|"]
        for k, h in J["base"]["hashes"].items():
            cells, ok = [], True
            for v in ("A", "B"):
                x = J.get(v, {}).get("hashes", {}).get(k)
                cells.append(x[:16] if x else "n/a")
                if x and x != h:
                    ok = False
                    bad += 1
            L.append(f"| {k} | {h[:16]} | {cells[0]} | {cells[1]} | {'EQUAL' if ok and 'n/a' not in cells else ('DIFFERS' if not ok else 'pending')} |")
        ctl = {v: J[v].get("control_ulp_fired") for v in J}
        L.append(f"| control: one ulp in the input changes the hash | {ctl.get('base')} | {ctl.get('A')} | {ctl.get('B')} | |")
    return L, bad


def bench(d, bar, sub="out_bench"):
    R = collections.defaultdict(lambda: collections.defaultdict(list))
    loads = collections.defaultdict(list)
    for p in sorted(glob.glob(os.path.join(d, sub, "bench_D*.jsonl"))):
        for line in open(p):
            r = json.loads(line)
            R[(r["state"], r["name"])][r["variant"]].append(r)
    L = ["| state | call | base median | A median | A / base | B median | B / base | base min | A min | B min | rounds | verdict |",
         "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|"]
    worst = 0.0
    for (st, name), V in R.items():
        def med(v):
            ts = [t for r in V.get(v, []) for t in r["times"]]
            return (statistics.median(ts), min(ts)) if ts else (None, None)
        b, bmin = med("base")
        a, amin = med("A")
        c, cmin = med("B")
        if not b:
            continue
        ra = a / b if a else None
        rb = c / b if c else None
        w = max(x for x in (ra, rb) if x) if (ra or rb) else 0
        worst = max(worst, w)
        verdict = "OK" if w <= bar else "BAD"
        if not (a and c):
            verdict = "pending"
        f = lambda x, n=3: f"{x:.{n}f}" if x else "n/a"  # noqa: E731
        L.append(f"| {st[:22]} | {name} | {f(b)} | {f(a)} | {f(ra)} | {f(c)} | {f(rb)} | {f(bmin)} | {f(amin)} | {f(cmin)} | "
                 f"{len(V['base'])}/{len(V.get('A', []))}/{len(V.get('B', []))} | {verdict} |")
    lp = os.path.join(d, sub, "bench_load.log")
    if os.path.exists(lp):
        for line in open(lp):
            m = re.search(r"(\d+:\d+:\d+) round (\d+) (\w+) (D\d+)(?: \w+)? load \{? ?([\d.]+).*?(?:form_s|campaign) cpu% (\d+) rss_kB (\d+)", line)
            if m:
                loads[m.group(3)].append((float(m.group(5)), int(m.group(6)), int(m.group(7))))
    M = ["", "| kernel | processes | 1-min load, min to max | D 20000 campaign cpu %, min to max | its RSS GB, min to max |", "|---|---:|---|---|---|"]
    for v, x in loads.items():
        M.append(f"| {v} | {len(x)} | {min(i[0] for i in x):.1f} to {max(i[0] for i in x):.1f} | {min(i[1] for i in x)} to "
                 f"{max(i[1] for i in x)} | {min(i[2] for i in x) / 1e6:.1f} to {max(i[2] for i in x) / 1e6:.1f} |")
    return L + M, worst


def paired(d, sub):
    """per round and call: each kernel's median of its 5 reps and the ratio to the same round's baseline"""
    R = collections.defaultdict(dict)
    for p in sorted(glob.glob(os.path.join(d, sub, "bench_D*.jsonl"))):
        seq = collections.Counter()
        for line in open(p):
            r = json.loads(line)
            key = (r["state"][-18:], r["name"], r["variant"])
            seq[key] += 1
            R[(r["state"][-18:], r["name"], seq[key])][r["variant"]] = (r["median"], r["load"][0] if isinstance(r["load"], list) else r["load"])
    L = ["| state | call | round | base median | A median | A / base | B median | B / base | load at base, A, B |", "|---|---|---:|---:|---:|---:|---:|---:|---|"]
    for (st, name, rnd), V in sorted(R.items()):
        if "base" not in V:
            continue
        b = V["base"][0]
        f = lambda v: f"{V[v][0]:.3f}" if v in V else "n/a"  # noqa: E731
        g = lambda v: f"{V[v][0] / b:.3f}" if v in V else "n/a"  # noqa: E731
        ld = "/".join(f"{V[v][1]:.1f}" if v in V else "n/a" for v in ("base", "A", "B"))
        L.append(f"| {st} | {name} | {rnd} | {b:.3f} | {f('A')} | {g('A')} | {f('B')} | {g('B')} | {ld} |")
    return L


def main(argv):
    d = argv[0]
    bar = float(argv[argv.index("--bar") + 1]) if "--bar" in argv else 1.05
    print("Builds (mm5, default profile: fat LTO, one codegen unit, 4 jobs, nice 10)\n")
    print("\n".join(builds(d)))
    h, bad = hashes(d)
    print("\nSame-machine hashes (sha256 prefixes)")
    print("\n".join(h))
    print(f"\nHash differences: {bad}")
    for sub, title in (("out_bench", "Pass 1 (kernels alternate per state and round)"),
                       ("out_bench2", "Pass 2, D 6666 only (kernels alternate per call)"),
                       ("out_bench3", "Pass 3, D 1291 only (kernels alternate per call)")):
        if not os.path.isdir(os.path.join(d, sub)):
            continue
        b, worst = bench(d, bar, sub)
        print(f"\n{title}: runtime, 4 threads; ratios are variant / baseline of the pooled medians (bar {bar})\n")
        print("\n".join(b))
        print(f"\nWorst ratio: {worst:.3f}")
        print(f"\n{title}: per round (each kernel's median of 5 calls, ratio to the same round's baseline)\n")
        print("\n".join(paired(d, sub)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
