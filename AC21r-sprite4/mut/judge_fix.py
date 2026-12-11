import re, glob, os, json
import mpmath as mp
mp.mp.dps = 100
rs = mp.mpf(json.load(open('REVIEW_OUT/runs/my_rstar.json'))['rstar'])
print("| run (reviewer's honesty check added) | verdict | first failing honesty line | enclosure |")
print("|---|---|---|---|")
for f in sorted(glob.glob('REVIEW_OUT/mut/logs_fix/*.log')):
    t = open(f).read(); nm = os.path.basename(f)[:-4]
    if "exit" not in t.strip().splitlines()[-1]: print(f"| {nm} | running | | |"); continue
    v = re.search(r"^RESULT: (PASS|FAIL)", t, re.M); v = v.group(1) if v else "CRASH"
    ex = t.strip().splitlines()[-1]
    bad = [l for l in t.splitlines() if "honesty" in l and ("False" in l)]
    bad = bad[0].split("] ", 1)[-1][:110] if bad else ("" if v == "PASS" else "")
    m = re.search(r"RESULT: r in \[(\S+), (\S+)\]\s+width (\S+)", t)
    enc = "-"
    if m:
        lo, hi = mp.mpf(m.group(1)), mp.mpf(m.group(2)); enc = f"w {m.group(3)}, r* {'in' if lo < rs < hi else '**OUT**'}"
    print(f"| {nm} | {v} ({ex}) | {bad} | {enc} |")
