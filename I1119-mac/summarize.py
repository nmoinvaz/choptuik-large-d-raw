"""#1119: the table of README.md from relaxed_profile_*.log (one row per square side)."""
import collections
import glob
import re

by = collections.defaultdict(list)
for f in sorted(glob.glob("relaxed_profile_*.log")):
    for line in open(f):
        m = re.match(r"(.+?)\s+s\s+(\d+) m 3 (T )?\s*([\d.]+) s\s+([\d.]+) ns/term pairs\s+(\d+) direct\s+(\d+) ", line)
        assert m, line
        by[int(m[2])].append((float(m[4]), float(m[5]), int(m[6]), int(m[7])))
print("| side | squares | seconds | ns/term | block pairs | direct pairs |")
print("|---|---|---|---|---|---|")
for s, v in sorted(by.items()):
    r = lambda i, f="{}": f"{f.format(min(x[i] for x in v))}-{f.format(max(x[i] for x in v))}"
    print(f"| {s} | {len(v)} | {r(0, '{:.3f}')} | {r(1, '{:.1f}')} | {r(2)} | {r(3)} |")
