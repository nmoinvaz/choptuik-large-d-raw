"""#1119: tables from an instrumented residual's log (MD_SERIES_PROFILE): the last md-prof table (per square side, summed
over the run: calls, cpu seconds, pairs and direct pairs per call, seconds in direct pairs) and the md-sq lines (one per
square of side 2^11 or more: its wall seconds, direct seconds, pairs, blocks, lengths and spreads).

    python3 analyze_profile.py LOG
"""
import collections
import re
import sys

log = open(sys.argv[1]).read().splitlines()
tables, cur = [], None
for l in log:
    if l.startswith("md-prof side"):
        cur = []
        tables.append(cur)
    elif l.startswith("md-prof ") and cur is not None:
        f = l.split()
        cur.append((int(f[1][2:]), int(f[2]), float(f[3]), float(f[4]), float(f[5]), float(f[6]), int(f[7]),
                    float(f[8]), float(f[9]), float(f[10])))
last = tables[-1] if tables else []
tot = sum(r[2] for r in last) or 1.0
print("per square side (md-prof, whole run)")
print("| side | calls | cpu s | share | pairs/call | direct/call | direct s | blocks a/b | digits |")
print("|---|---|---|---|---|---|---|---|---|")
for b, c, cpu, pp, dp, ds, dt, ba, bb, dg in last:
    print(f"| 2^{b} | {c} | {cpu:.1f} | {100 * cpu / tot:.0f}% | {pp:.1f} | {dp:.2f} | {ds:.1f} | {ba:.1f}/{bb:.1f} | {dg:.0f} |")
print(f"| total | | {tot:.1f} | | | | {sum(r[5] for r in last):.1f} | | |")

pat = re.compile(
    r"md-sq prod (\d+) i0 (\d+) j0 (\d+) b (\d+) na (\d+) nb (\d+) n (\d+) wall_s ([\d.]+) direct_s ([\d.]+) "
    r"pairs (\d+) direct (\d+) blocks \((\d+), (\d+)\) lenA\(min,mean,max\) \((\d+), (\d+), (\d+)\) "
    r"lenB \((\d+), (\d+), (\d+)\) spread (\d+) (\d+) digits (\d+)")
sq = [tuple(map(float, m.groups())) for m in map(pat.match, log) if m]
by = collections.defaultdict(list)
for s in sq:
    by[int(s[4])].append(s)
print("\nsquares of side 2^11 and more (md-sq)")
print("| side | squares | wall s | direct s | with direct | pairs (mean) | blocks a/b (mean) | max block len | spread (max) | digits (max) |")
print("|---|---|---|---|---|---|---|---|---|---|")
for na, v in sorted(by.items()):
    n = len(v)
    print(f"| {na} | {n} | {sum(x[7] for x in v):.1f} | {sum(x[8] for x in v):.1f} | {sum(1 for x in v if x[10] > 0)} | "
          f"{sum(x[9] for x in v) / n:.1f} | {sum(x[11] for x in v) / n:.1f}/{sum(x[12] for x in v) / n:.1f} | "
          f"{int(max(max(x[15], x[18]) for x in v))} | {int(max(max(x[19], x[20]) for x in v))} | {int(max(x[21] for x in v))} |")
