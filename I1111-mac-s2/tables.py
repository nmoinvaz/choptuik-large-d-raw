#!/usr/bin/env python3
"""The tables of I1111-mac-s2's README and closing post, from the root records (ell_orth.py root's JSONL).
usage: python3 tables.py A.jsonl B.jsonl [NAME_A NAME_B]: per (lam_ref, floor) the roots of both states, their
difference, n_d and the dropped count; the last root record of each (lam_ref, floor) counts."""
import json
import sys


def roots(fn):
    out = {}
    for l in open(fn):
        if not l.strip():
            continue
        r = json.loads(l)
        if r.get("kind") == "root":
            out[(r["lref"], r["floor"])] = r
    return out


def main():
    a, b = roots(sys.argv[1]), roots(sys.argv[2])
    na, nb = (sys.argv[3], sys.argv[4]) if len(sys.argv) > 4 else ("A", "B")
    print(f"| lam_ref | floor | n_d ({na}) | dropped | root {na} | root {nb} | {nb} - {na} |")
    print("|---|---|---|---|---|---|---|")
    for k in sorted(set(a) | set(b), key=lambda k: (k[0], -k[1])):
        ra, rb = a.get(k), b.get(k)
        fa = f"{ra['root']:.10f}" if ra and ra["root"] is not None else (ra["status"] if ra else "-")
        fb = f"{rb['root']:.10f}" if rb and rb["root"] is not None else (rb["status"] if rb else "-")
        d = (f"{rb['root'] - ra['root']:+.2e}" if ra and rb and ra["root"] is not None and rb["root"] is not None
             else "-")
        print(f"| {k[0]:g} | {k[1]:g} | {ra['n_d'] if ra else '-'} | {ra['n_dropped'] if ra else '-'} | {fa} | {fb} | {d} |")


if __name__ == "__main__":
    main()
