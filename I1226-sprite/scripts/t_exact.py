#!/usr/bin/env python3
"""#1226 second implementation of T(D): reads only record.jsonl and rls13/release_ls.jsonl (no Fraction, no extract_tail code).

    ~/venv/bin/python -I t_exact.py OUT.json RECORD_DIR [RECORD_DIR ...]

T = Delta (last line of record.jsonl) - Delta of the last line of rls13/release_ls.jsonl with accepted true, harm 13, a Delta.
Both are 40-digit decimals, so the difference at precision 120 is exact. Output: T as an exact decimal string per record.
"""
import json
import sys
from decimal import Decimal, getcontext

getcontext().prec = 120


def last_json(path):
    out = None
    with open(path) as fh:
        for ln in fh:
            if ln.strip():
                out = json.loads(ln)
    return out


rows = {}
for d in sys.argv[2:]:
    rec = last_json(f"{d}/record.jsonl")
    m32 = None
    with open(f"{d}/rls13/release_ls.jsonl") as fh:
        for ln in fh:
            if not ln.strip():
                continue
            r = json.loads(ln)
            if r.get("accepted") is True and r.get("harm") == 13 and r.get("Delta") is not None:
                m32 = r["Delta"]
    T = Decimal(rec["Delta"]) - Decimal(m32)
    rows[d] = dict(D_str=rec["D_str"], Delta=rec["Delta"], Delta_M32=m32, T=format(T, ".60f"), T_sci=f"{T:.12e}")
json.dump(rows, open(sys.argv[1], "w"), indent=1)
for d, r in rows.items():
    print(f"{r['D_str']:>10}  T {r['T_sci']}  {d}")
