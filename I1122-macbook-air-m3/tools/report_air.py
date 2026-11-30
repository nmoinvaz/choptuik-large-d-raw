#!/usr/bin/env python3
"""Markdown tables of the macbook-air-m3 part of #1122 from the files in one folder (no number is typed by hand).

    python3 report_air.py DIR [--bar 1.05]

DIR holds out_base/, out_A/, out_B/ (time.txt, watch.log, exit.txt, site.txt, hash_D*.json, octo_*.txt, jet_by_order.log)
and out_bench/ (bench_D*.jsonl, bench_load.log, bench.log). Tables: builds, same-machine hash equality per call (base
against A and B) with the controls, the octo-double lines, the series-by-order check, runtime medians per kernel and call
with the ratio to the baseline (the bar: no call more than --bar slower), per-round pairs, and the machine's state at
each process. Exit status 1 when any hash or octo line differs.
"""
import collections
import glob
import json
import os
import re
import statistics
import sys


def rd(p):
    return open(p).read() if os.path.exists(p) else ""


def builds(d):
    L = ["| variant | wall | peak RSS, largest process (`time -l`) | sampled tree peak (10 s) | isa | exit |", "|---|---:|---:|---:|---|---|"]
    for v in ("base", "A", "B"):
        o = os.path.join(d, "out_" + v)
        t = rd(os.path.join(o, "time.txt"))
        m = re.search(r"([\d.]+)\s+real", t)
        if not m:
            L.append(f"| {v} | not built | | | | |")
            continue
        real = float(m.group(1))
        mx = int(re.search(r"(\d+)\s+maximum resident set size", t).group(1))
        pk = re.search(r"peak build rss \(sampled, 10 s\) (\d+) kB", rd(os.path.join(o, "watch.log")))
        site = rd(os.path.join(o, "site.txt")).split() or ["?"]
        ex = rd(os.path.join(o, "exit.txt")).strip() or "?"
        pks = f"{int(pk.group(1)) * 1024 / 1e9:.2f} GB" if pk else "n/a"
        L.append(f"| {v} | {real:.2f} s ({real / 60:.1f} min) | {mx / 1e9:.2f} GB | {pks} | {site[-1]} | {ex} |")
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
        L += ["", st, "", "| call | base | A | B | verdict |", "|---|---|---|---|---|"]
        for k, h in J["base"]["hashes"].items():
            cells, ok = [], True
            for v in ("A", "B"):
                x = J.get(v, {}).get("hashes", {}).get(k)
                cells.append(x[:16] if x else "n/a")
                if x and x != h:
                    ok = False
                    bad += 1
            verdict = "EQUAL" if ok and "n/a" not in cells else ("DIFFERS" if not ok else "pending")
            L.append(f"| {k} | {h[:16]} | {cells[0]} | {cells[1]} | {verdict} |")
        ctl = {v: J[v].get("control_ulp_fired") for v in J}
        L.append(f"| control: one ulp in the input changes the hash | {ctl.get('base')} | {ctl.get('A')} | {ctl.get('B')} | |")
    return L, bad


def lines(p):
    return [x for x in rd(p).splitlines() if x.strip()]


def octo(d):
    L, bad = ["| state | lines | A equals base | B equals base | verdict |", "|---|---:|---|---|---|"], 0
    for st in ("ST", "ST2"):
        b = lines(os.path.join(d, "out_base", f"octo_{st}.txt"))
        if not b:
            continue
        res = []
        for v in ("A", "B"):
            a = lines(os.path.join(d, f"out_{v}", f"octo_{st}.txt"))
            res.append("n/a" if not a else ("equal" if a == b else "DIFFERS"))
        bad += res.count("DIFFERS")
        verdict = "EQUAL" if res == ["equal", "equal"] else ("DIFFERS" if "DIFFERS" in res else "pending")
        L.append(f"| {st} | {len(b)} | {res[0]} | {res[1]} | {verdict} |")
    mu = lines(os.path.join(d, "out_base", "octo_ST_mutate.txt"))
    b = lines(os.path.join(d, "out_base", "octo_ST.txt"))
    if mu and b:
        n = sum(x != y for x, y in zip(mu, b))
        L.append(f"| control: `--mutate_dz 1` on base | {len(mu)} | differs from base ST in {n} lines | | {'FIRED' if mu != b else 'DID NOT FIRE'} |")
    for v in ("base", "A", "B"):
        t = lines(os.path.join(d, f"out_{v}", "jet_by_order.log"))
        verdict = next((x.strip() for x in t if "PASS" in x or "FAIL" in x), "n/a")[:70]
        L.append(f"| series by order, {v} | | {verdict} | | {t[-1] if t else 'n/a'} |")
    return L, bad


def bench(d, bar, sub="out_bench"):
    R = collections.defaultdict(lambda: collections.defaultdict(list))
    for p in sorted(glob.glob(os.path.join(d, sub, "bench_D*.jsonl"))):
        for line in open(p):
            r = json.loads(line)
            R[(r["state"][-18:], r["name"])][r["variant"]].append(r)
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
        ra, rb = (a / b if a else None), (c / b if c else None)
        w = max([x for x in (ra, rb) if x] or [0])
        worst = max(worst, w)
        verdict = "pending" if not (a and c) else ("OK" if w <= bar else "BAD")
        f = lambda x: f"{x:.3f}" if x else "n/a"  # noqa: E731
        L.append(f"| {st} | {name} | {f(b)} | {f(a)} | {f(ra)} | {f(c)} | {f(rb)} | {f(bmin)} | {f(amin)} | {f(cmin)} | "
                 f"{len(V['base'])}/{len(V.get('A', []))}/{len(V.get('B', []))} | {verdict} |")
    return L, worst


def steady(d, bar, cut=1.3, sub="out_bench"):
    """per call: the rounds in which no kernel's median is more than `cut` times its own best round (a disturbed round
    is one where another process took the CPU part of the run); the ratios of those rounds only. The pooled table above
    keeps every round. `cut` was chosen after the data were seen, so both tables are reported."""
    R = collections.defaultdict(lambda: collections.defaultdict(list))
    for p in sorted(glob.glob(os.path.join(d, sub, "bench_D*.jsonl"))):
        for line in open(p):
            r = json.loads(line)
            R[(r["state"][-18:], r["name"])][r["variant"]].append(r["median"])
    L = ["| state | call | steady rounds | A / base per steady round | B / base per steady round | verdict |", "|---|---|---|---|---|---|"]
    worst, dist, tot = 0.0, collections.Counter(), collections.Counter()
    for (st, name), V in sorted(R.items()):
        if not all(v in V for v in ("base", "A", "B")):
            continue
        n = min(len(x) for x in V.values())
        for v in V:
            for m in V[v][:n]:
                tot[v] += 1
                dist[v] += m > cut * min(V[v][:n])
        ok = [i for i in range(n) if all(V[v][i] <= cut * min(V[v][:n]) for v in V)]
        ra = [V["A"][i] / V["base"][i] for i in ok]
        rb = [V["B"][i] / V["base"][i] for i in ok]
        w = max(ra + rb or [0])
        worst = max(worst, w)
        verdict = "no steady round" if not ok else ("OK" if w <= bar else "BAD")
        f = lambda x: " ".join(f"{y:.3f}" for y in x) or "n/a"  # noqa: E731
        L.append(f"| {st} | {name} | {', '.join(str(i + 1) for i in ok) or 'none'} of {n} | {f(ra)} | {f(rb)} | {verdict} |")
    return L, worst, dist, tot


def paired(d, sub="out_bench"):
    R = collections.defaultdict(dict)
    for p in sorted(glob.glob(os.path.join(d, sub, "bench_D*.jsonl"))):
        seq = collections.Counter()
        for line in open(p):
            r = json.loads(line)
            key = (r["state"][-18:], r["name"], r["variant"])
            seq[key] += 1
            ld = r["load"][0] if isinstance(r["load"], list) else r["load"]
            R[(r["state"][-18:], r["name"], seq[key])][r["variant"]] = (r["median"], ld)
    L = ["| state | call | round | base median | A median | A / base | B median | B / base | load at base, A, B |",
         "|---|---|---:|---:|---:|---:|---:|---:|---|"]
    for (st, name, rnd), V in sorted(R.items()):
        if "base" not in V:
            continue
        b = V["base"][0]
        f = lambda v: f"{V[v][0]:.3f}" if v in V else "n/a"  # noqa: E731
        g = lambda v: f"{V[v][0] / b:.3f}" if v in V else "n/a"  # noqa: E731
        ld = "/".join(f"{V[v][1]:.1f}" if v in V else "n/a" for v in ("base", "A", "B"))
        L.append(f"| {st} | {name} | {rnd} | {b:.3f} | {f('A')} | {g('A')} | {f('B')} | {g('B')} | {ld} |")
    return L


def machine(d, sub="out_bench"):
    """per kernel: the machine's state at the start of each process (load, idle, thermal limit, pressure, quiet-gate exit)"""
    rows = collections.defaultdict(list)
    pat = r"round (\d+) (\w+) (D\d+) quiet_exit (\d+) load \{ ?([\d.]+).*?([\d.]+)% idle.*?pressure (\d+)(?: CPU_Speed_Limit=(\d+))?"
    for line in rd(os.path.join(d, sub, "bench_load.log")).splitlines():
        m = re.search(pat, line)
        if m:
            rows[m.group(2)].append((int(m.group(4)), float(m.group(5)), float(m.group(6)), int(m.group(7)), int(m.group(8) or 100)))
    L = ["| kernel | processes | quiet gate timed out | 1-min load, min to max | CPU idle %, min to max | pressure, max | CPU_Speed_Limit, min |",
         "|---|---:|---:|---|---|---:|---:|"]
    for v in ("base", "A", "B"):
        x = rows.get(v)
        if x:
            L.append(f"| {v} | {len(x)} | {sum(i[0] != 0 for i in x)} | {min(i[1] for i in x):.2f} to {max(i[1] for i in x):.2f} | "
                     f"{min(i[2] for i in x):.1f} to {max(i[2] for i in x):.1f} | {max(i[3] for i in x)} | {min(i[4] for i in x)} |")
    return L


def main(argv):
    d = argv[0]
    bar = float(argv[argv.index("--bar") + 1]) if "--bar" in argv else 1.05
    print("Builds (macbook-air-m3, default profile: fat LTO, one codegen unit, 4 jobs, nice 10, target-cpu=native)\n")
    print("\n".join(builds(d)))
    h, bad = hashes(d)
    print("\nSame-machine hashes (sha256 prefixes)")
    print("\n".join(h))
    print(f"\nHash differences: {bad}")
    o, bad2 = octo(d)
    print("\nOcto-double lines and series by order\n")
    print("\n".join(o))
    print(f"\nOcto line differences: {bad2}")
    b, worst = bench(d, bar)
    print(f"\nRuntime, 4 threads, pooled medians over rounds, variant / baseline (bar {bar})\n")
    print("\n".join(b))
    print(f"\nWorst ratio: {worst:.3f}")
    st, sworst, dist, tot = steady(d, bar)
    print(f"\nSteady rounds only (no kernel's round median above 1.3 times its own best round), variant / baseline (bar {bar})\n")
    print("\n".join(st))
    print(f"\nWorst steady ratio: {sworst:.3f}")
    print("Disturbed call-rounds (median above 1.3 times the kernel's best round): " +
          ", ".join(f"{v} {dist[v]} of {tot[v]}" for v in ("base", "A", "B")))
    print("\nPer round (each kernel's median of 5 calls, ratio to the same round's baseline)\n")
    print("\n".join(paired(d)))
    print("\nThe machine at the start of each process\n")
    print("\n".join(machine(d)))
    return 1 if (bad or bad2) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
