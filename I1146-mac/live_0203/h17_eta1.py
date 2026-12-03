#!/usr/bin/env python3
"""Outer 1 ETA of D 50000's h17 (#1146): the history of every outer >= 1 target solve in the far points' rls.log files:
whether its preconditioner was rebuilt, the products and the time, and the previous outer's harmonic step.
Usage: h17_eta1.py ROOT"""
import os, re, sys
root = sys.argv[1]
folders = ["I1098-dh170/ladder/D10000/tail_a", "I1098-mm5/ladder/D20000/tail", "I1098-mm5/ladder/D20000/tail_nk",
           "I1098-mm5/ladder/D50000/tail"]
rows = []
for f in folders:
    lines = open(os.path.join(root, f, "rls.log")).read().splitlines()
    formed = {}
    for l in lines:
        m = re.search(r"preconditioner formed \(.*?kfreeze (\d+), (h\d+ outer \d+ .*?)\): Jacobian ([\d.]+) s", l)
        if m:
            formed[m.group(2)] = (int(m.group(1)), float(m.group(3)))
    prev = {}
    for l in lines:
        m = re.search(r"^\s+(h\d+) outer (\d+): target \|F\| \S+(?: -> \S+)?, harmonic-\d+ step ([^\s,]+)", l)
        if m:
            prev[(m.group(1), int(m.group(2)))] = float(m.group(3))
    for l in lines:
        m = re.search(r"nk (h\d+) outer (\d+) target: (\d+) products, \|r\|/\|b\| (\S+), ([\d.]+) s", l)
        if m:
            h, k, n, rb, t = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4), float(m.group(5))
            tag = f"{h} outer {k} target"
            jf = formed.get(tag)
            rows.append((f.split("/")[2] + "/" + f.split("/")[3], h, k, n, t, jf[1] if jf else 0.0, prev.get((h, k - 1))))
print(f"{'D/folder':<18}{'stage':>6}{'outer':>6}{'prod':>6}{'time s':>9}{'J rebuilt s':>12}{'prev step':>11}{'(time-J)/(prod+25*rebuilt)':>28}")
for r in rows:
    if r[2] == 0: continue
    f, h, k, n, t, j, ps = r
    den = n + (25 if j else 0)
    print(f"{f:<18}{h:>6}{k:>6}{n:>6}{t:>9.0f}{j:>12.0f}{(ps or 0):>11.2e}{(t-j)/den:>28.0f}")

# Band for D 50000's h17 outer 1 target solve. No rebuild: the previous step was <= 3.9e-18 in every row with no rebuild,
# and 1.7e-9 or more in every row with one; h17's outer 0 step was 7.85e-19. Products: the range over the no-rebuild rows.
# Seconds per product at h17: the outer 0 target solve ((time - Jacobian) / (25 GCR + products)) and inner it 1.
import datetime
nr = [r[3] for r in rows if r[2] >= 1 and r[5] == 0]
lg = open(os.path.join(root, folders[-1], "rls.log")).read()
m = re.search(r"nk h17 outer 0 target: (\d+) products, \|r\|/\|b\| \S+, ([\d.]+) s", lg)
jm = re.search(r"preconditioner formed \(.*?h17 outer 0 target\): Jacobian ([\d.]+) s", lg)
tm = re.search(r"h17 outer 0: target \|F\| \S+, harmonic-17 step \S+ \((\d+) s\)", lg)
im = re.search(r"h17 outer 0 lam 1 inner it 1: .*?, (\d+) products, .*?, ([\d.]+) s", lg)
st = re.search(r"h17 outer 1 \(qq Jacobian\) starts (\d\d):(\d\d):(\d\d) UTC", lg)
p_t = (float(m.group(2)) - float(jm.group(1))) / (25 + int(m.group(1)))
p_i = float(im.group(2)) / int(im.group(1))
ovh = float(tm.group(1)) - float(m.group(2))
t0 = datetime.datetime(2026, 12, 3, int(st.group(1)), int(st.group(2)), int(st.group(3)))
lo_p, hi_p = min(nr), max(nr)
print(f"\nh17 seconds per product: outer 0 target {p_t:.1f}, inner it 1 {p_i:.1f}; step overhead {ovh:.0f} s; no-rebuild rows' products {lo_p}-{hi_p}")
for name, n, p in (("early", lo_p, p_t), ("middle", (lo_p + hi_p) / 2, (p_t + p_i) / 2), ("late", hi_p, p_i)):
    s = n * p + ovh
    print(f"  {name:6s}: {n:g} products x {p:.0f} s + {ovh:.0f} s = {s:.0f} s ({s / 3600:.2f} h), outer 1 target ends {(t0 + datetime.timedelta(seconds=s)).strftime('%H:%M')} UTC")
s = float(jm.group(1)) + (25 + int(m.group(1))) * p_t + ovh
print(f"  with a rebuild (not expected): Jacobian {float(jm.group(1)):.0f} s + 25 GCR + {m.group(1)} products at {p_t:.0f} s + {ovh:.0f} s = {s:.0f} s ({s / 3600:.2f} h), ends {(t0 + datetime.timedelta(seconds=s)).strftime('%H:%M')} UTC")
