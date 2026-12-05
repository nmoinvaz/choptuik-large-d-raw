#!/usr/bin/env python3
"""#1221 step 1: the M 48 tail's total shift of Delta per D, from the stored full solves.

    ~/venv/bin/python -I extract_tail.py RAW OUT.csv [OUT_split.txt]

T(D) = Delta_full (record.jsonl, M 48, h23) - Delta_M32 (last accepted Delta of rls13/release_ls.jsonl, M 32, h13).
T_M  = Delta after the tail's h13 re-converge at M 48 - Delta_M32      (the M 32 -> M 48 step)
T_h  = Delta_full - Delta after the re-converge                       (h15..h23 at M 48)
D and every Delta are parsed as exact decimals (Fraction(Decimal(s))); Delta_M32 is also rebuilt from the f64 parts of
rls13/direct_s.jsonl and must agree with the string to 1e-39.
Rows are those record.jsonl under RAW's I1177-* and I1087-* folders; copies (same Delta string) are dropped.
"""
import csv
import glob
import json
import os
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 80
RAW, OUT = sys.argv[1], sys.argv[2]
SPLIT = sys.argv[3] if len(sys.argv) > 3 else None


def fr(s):
    return Fraction(Decimal(s))


def lines(p):
    with open(p) as fh:
        return [json.loads(x) for x in fh if x.strip()]


def fstr(x, nd=45):
    """exact Fraction -> decimal string (x is a multiple of 1e-40 or an f64 sum: nd digits are plenty)"""
    s = Decimal(x.numerator) / Decimal(x.denominator)
    return format(s, f".{nd}f")


files = sorted(glob.glob(os.path.join(RAW, "I1177-*", "**", "record.jsonl"), recursive=True)
               + glob.glob(os.path.join(RAW, "I1087-*", "D*", "record.jsonl")))
rows, seen, notes = [], set(), []
for f in files:
    d = os.path.dirname(f)
    rel = os.path.relpath(d, RAW)
    rec = lines(f)
    if len(rec) != 1:
        notes.append(f"{rel}: {len(rec)} records in record.jsonl, used the last")
    rec = rec[-1]
    need = [os.path.join(d, p) for p in ("rls13/release_ls.jsonl", "rls13/direct_s.jsonl", "tail/release_ls.jsonl")]
    miss = [os.path.relpath(p, RAW) for p in need if not os.path.exists(p)]
    if miss:
        notes.append(f"{rel}: no split (missing {', '.join(miss)})")
        continue
    if rec["Delta"] in seen:
        notes.append(f"{rel}: copy of an earlier record (same Delta string), dropped")
        continue
    seen.add(rec["Delta"])
    Df = fr(rec["D_str"])
    Dfull = fr(rec["Delta"])
    r13 = lines(need[0])
    acc13 = [r for r in r13 if r.get("accepted") and r.get("harm") == 13 and "Delta" in r]
    D32 = fr(acc13[-1]["Delta"])
    p32 = lines(need[1])[-1]
    D32_parts = sum((Fraction(x) for x in p32["Delta_parts"]), Fraction(0))
    chk32 = float(abs(D32 - D32_parts))
    tl = lines(need[2])
    acc = [r for r in tl if r.get("accepted") and "Delta" in r]
    h13 = [r for r in acc if r["harm"] == 13]
    Dre = fr(h13[-1]["Delta"])           # after the h13 re-converge at M 48
    last = fr(acc[-1]["Delta"])          # after the last accepted step of the tail
    chk_last = float(abs(last - Dfull))
    T, TM, Th = Dfull - D32, Dre - D32, Dfull - Dre
    ph = rec["per_harmonic"]
    ph_sum = sum(Fraction(ph[k]["change"]) for k in ph if k != "h13")  # f64 changes, ~1e-16 relative
    krec = lines(os.path.join(d, "rls13", "direct_s.jsonl"))[-1]
    trec = lines(os.path.join(d, "tail", "direct_s.jsonl"))[-1]
    rows.append(dict(
        folder=rel, D_str=rec["D_str"], D=float(Df), T=float(T), T_M=float(TM), T_h=float(Th),
        T_exact=fstr(T), D_exact=fstr(Df, 20), Delta=rec["Delta"], Delta_M32=acc13[-1]["Delta"],
        err_sum=rec["err_sum"], err_tail=rec["err_tail"], err_resid=rec["err_resid"],
        err_xcheck_M=rec["err_xcheck_M"], F_final=rec["F_final"],
        h15=ph.get("h15", {}).get("change"), h17=ph.get("h17", {}).get("change"), h19=ph.get("h19", {}).get("change"),
        h21=ph.get("h21", {}).get("change"), h23=ph.get("h23", {}).get("change"),
        chk_parts_vs_str=chk32, chk_last_vs_record=chk_last, chk_Th_vs_ph=float(abs(Th - ph_sum)),
        commit=trec.get("commit"), machine=trec.get("machine"), kernel_M32=krec.get("commit"),
        utc_tail=trec.get("utc"), M_start=krec["M"], M_end=trec["M"], kstar=rec.get("kstar")))
rows.sort(key=lambda r: Fraction(Decimal(r["D_str"])))
with open(OUT, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
msg = [f"{len(rows)} rows from {len(files)} record.jsonl files"] + notes
for r in rows:
    msg.append(f"D {r['D_str']:>22}  T {r['T']:+.6e}  T_M {r['T_M']:+.3e}  T_h {r['T_h']:+.6e}  err_sum {r['err_sum']:.2e}  "
               f"chk(parts {r['chk_parts_vs_str']:.1e}, last {r['chk_last_vs_record']:.1e}, T_h-ph {r['chk_Th_vs_ph']:.1e})  "
               f"{r['machine']} {r['commit']}  {r['folder']}")
print("\n".join(msg))
if SPLIT:
    with open(SPLIT, "w") as fh:
        fh.write("\n".join(msg) + "\n")
bad = [r for r in rows if r["chk_parts_vs_str"] > 1e-39 or r["chk_last_vs_record"] > 1e-39]
sys.exit(1 if bad else 0)
