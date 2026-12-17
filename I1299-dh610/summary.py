"""#1299: summarize ab.sh's runs of one tag and score them against the issue's bars.

    python3 summary.py OUT TAG
"""
import glob
import os
import re
import statistics
import sys

out, tag = sys.argv[1], sys.argv[2]
rows = []
for log in sorted(glob.glob(os.path.join(out, f"{tag}_*[AB].log")), key=lambda p: int(re.search(r"_(\d+)[AB]\.log$", p)[1])):
    n, arm = re.search(r"_(\d+)([AB])\.log$", log).groups()
    t = open(log).read()
    g = lambda pat: (m := re.search(pat, t)) and m[1]  # noqa: E731
    mem = open(log[:-4] + ".mem").read() if os.path.exists(log[:-4] + ".mem") else ""
    rss = [int(x) for x in re.findall(r"Rss: (\d+) kB", mem)]
    ahp = [int(x) for x in re.findall(r"AnonHugePages: (\d+) kB", mem)]
    rows.append(dict(n=int(n), arm=arm, res=float(g(r"residual ([\d.]+) s") or "nan"), sha=g(r"sha256 (\w+)"),
                     user=float(g(r"User time \(seconds\): ([\d.]+)") or "nan"),
                     sys=float(g(r"System time \(seconds\): ([\d.]+)") or "nan"),
                     minor=int(g(r"Minor \(reclaiming a frame\) page faults: (\d+)") or -1),
                     maxrss=int(g(r"Maximum resident set size \(kbytes\): (\d+)") or -1),
                     hp=max(ahp, default=0), rss=max(rss, default=0)))
print("| run | arm | residual s | user s | sys s | sys/user | minor faults | max RSS MB | peak huge MB | huge/RSS | sha256 |")
print("|---|---|---|---|---|---|---|---|---|---|---|")
for r in rows:
    print(f"| {r['n']} | {r['arm']} | {r['res']:.2f} | {r['user']:.1f} | {r['sys']:.1f} | {r['sys'] / r['user']:.2%} | "
          f"{r['minor']:,} | {r['maxrss'] / 1024:,.0f} | {r['hp'] / 1024:,.0f} | {r['hp'] / max(r['rss'], 1):.0%} | {r['sha']} |")
A = [r for r in rows if r["arm"] == "A"]
B = [r for r in rows if r["arm"] == "B"]
ok_hp = bool(A) and bool(B) and all(r["hp"] >= 0.25 * r["rss"] > 0 for r in B) and all(r["hp"] < 0.05 * max(r["rss"], 1) for r in A)
ok_bits = all(r["sha"] for r in rows) and len({r["sha"] for r in rows}) == 1  # a run without a result fails
print(f"control huge pages (B >= 25% of RSS, A < 5%): {'pass' if ok_hp else 'FAIL'}")
print(f"control same bits in every run: {'pass' if ok_bits else 'FAIL'}")
# pairs in run order: (1,2), (3,4), ... each holding one A and one B
pairs = [(rows[i], rows[i + 1]) for i in range(0, len(rows) - 1, 2)]
ds = []
for p, q in pairs:
    a, b = (p, q) if p["arm"] == "A" else (q, p)
    if a["arm"] == "A" and b["arm"] == "B":
        ds.append((b["res"] - a["res"]) / a["res"])
ta = [r["res"] for r in A]
s = (max(ta) - min(ta)) / statistics.mean(ta) if len(ta) > 1 else float("nan")
d = statistics.median(ds) if ds else float("nan")
print(f"pairs (B - A)/A: {', '.join(f'{x:+.2%}' for x in ds)}; median d {d:+.2%}; A spread s {s:.2%}")
if not (ok_hp and ok_bits):
    v = "VOID (a control failed)"
elif d <= -0.03 and abs(d) > 2 * s:
    v = "WORTH PURSUING"
elif d > -0.01:
    v = "NO GAIN"
else:
    v = "INCONCLUSIVE"
print(f"verdict: {v}")
if not (ok_hp and ok_bits):
    sys.exit(1)
