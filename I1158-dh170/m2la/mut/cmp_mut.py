#!/usr/bin/env python3
"""cmp_mut.py STORED RERUN: per entry name, compare the stored mutations_cheap.log line with a rerun's line on exit code, verdict
(OK/MISMATCH) and the first 100 characters of the tail (the seconds are not compared: another machine). Both formats are read:
mutations_M.py's own ("name expected X exit N: OK   (s s)  tail") and run_at.sh's ("sha name exit N OK (s s) tail").
Prints one row per common name and the count of rows that differ; exit 1 when any differ (so a rerun equal to the stored log exits 0)."""
import re
import sys


def parse(path):
    rows = {}
    for ln in open(path, encoding="utf-8"):
        m = re.match(r"(\S+)\s+expected\s+\S+\s+exit (\d+): (OK|MISMATCH)\s+\(([\d.]+) s\)\s+(.*)$", ln.rstrip("\n"))
        if m:
            rows[m[1]] = (int(m[2]), m[3], m[5][:100])
            continue
        m = re.match(r"\S+\s+(\S+)\s+exit (\d+) (OK|MISMATCH) \(([\d.]+) s\) (.*)$", ln.rstrip("\n"))
        if m:
            rows[m[1]] = (int(m[2]), m[3], m[5][:100])
    return rows


a, b = parse(sys.argv[1]), parse(sys.argv[2])
names = [n for n in a if n in b]
nd = 0
for n in names:
    same = a[n] == b[n]
    nd += not same
    print(f"{n:15s} {'equal ' if same else 'DIFFER'}  stored: exit {a[n][0]} {a[n][1]:8s} | rerun: exit {b[n][0]} {b[n][1]}")
print(f"{len(names)} common entries ({len(a)} stored, {len(b)} rerun), {nd} differ")
sys.exit(1 if nd else 0)
