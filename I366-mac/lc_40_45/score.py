#!/usr/bin/env python3
"""Score the forecast (forecast.out, written before the runs) against the scan's records in this folder.
Rules (README): a verdict is a hit if it matches; delta_Phi if within 1% of the run's value; theta within 0.0005;
d0 if it is 3.586e6 to four digits.
    python3 score.py DIR LC_CHAIN_DIR
"""
import json
import sys

d, lcc = sys.argv[1], sys.argv[2]
fc = {}
for line in open(f"{d}/forecast.out"):
    p = line.split()
    if p and p[0].isdigit():
        fc[int(p[0])] = dict(dphi=float(p[1]), h8=p[2], theta=float(p[3]), lc=p[4], b8=p[5])


def last(path):
    return json.loads([ln for ln in open(path).read().splitlines() if ln.startswith("{")][-1])


hits = tot = 0


def score(ok):
    global hits, tot
    tot += 1
    hits += bool(ok)
    return "hit" if ok else "MISS"


rows = []
for L in (40, 41, 42, 43, 44):
    f = fc[L]
    lc = last(f"{d}/lc{L}.log")
    lc_ok = bool(lc.get("closes")) and bool(lc.get("lip", {}).get("contraction"))
    th, d0 = lc["lip"]["theta"] if lc_ok else None, lc["diag"]["d0"] if lc_ok else None
    lcv = "closes" if lc_ok else "fails"
    row = [L, f"{lcv} ({score(lcv == f['lc'])})"]
    row.append(f"d0 {d0:.6g} ({score(f'{d0:.4g}' == '3.586e+06')})" if d0 else "-")
    row.append(f"theta {th:.4f} vs {f['theta']:.4f} ({score(abs(th - f['theta']) <= 5e-4)})" if th else "-")
    row.append(f"d0 <= 1e7: {d0 <= 1e7}" if d0 else "-")
    if L == 40:
        b8 = last(f"{lcc}/arc40_d0.jsonl")
        h8 = last(f"{lcc}/h8_40_d0.out")
        tag = "stored"
    else:
        b8 = last(f"{d}/arc{L}_d0.jsonl")
        h8 = last(f"{d}/h8_{L}_d0.out")
        tag = "run"
    b8v = "closes" if b8.get("closes") else "fails"
    hv = "proved" if h8["ok"] else "fails"
    dp = h8["delta"]["Phi"]
    if L == 40:
        row += [f"{b8v} ({tag})", f"{dp:.6g} ({tag})", f"{hv} ({tag})", f"{h8['closes']}"]
    else:
        row += [f"{b8v} ({score(b8v == f['b8'])})", f"{dp:.6g} vs {f['dphi']:.6g} ({score(abs(dp - f['dphi']) <= 0.01 * dp)})",
                f"{hv} ({score(hv == f['h8'])})", f"{h8['closes']}"]
    row.append(all([lc_ok, d0 is not None and d0 <= 1e7, b8.get("closes"), h8["ok"], h8["closes"]]))
    rows.append(row)
print("| ln n0 | Lemma LC arc | d0 | theta | d0 <= 1e7 | B8 arc d0=1e7 | delta_Phi | (H8)(ii) | re-verified | B8 side |")
print("|---|---|---|---|---|---|---|---|---|---|")
for r in rows:
    print("| " + " | ".join(str(c) for c in r) + " |")
print(f"forecast score: {hits} of {tot} hits")
held = [r[0] for r in rows if r[-1]]
print("B8 side holds at: " + (", ".join(map(str, held)) if held else "none of 40-44") + "; stored: 45, 50 hold")
