#!/usr/bin/env python3
"""Instruction mix and hottest instructions of a perf annotate --no-source listing of one function.
usage: python3 annotate_mix.py <annotate.txt> [top_n]"""
import re, sys, collections
rows = []
for l in open(sys.argv[1]):
    m = re.match(r"\s+([\d.]+) :\s+([0-9a-f]+):\s+(\S+)\s*(.*)$", l)
    if m: rows.append((float(m[1]), m[2], m[3], m[4].strip()))
tot = sum(r[0] for r in rows)
def cls(op):
    o = op.lstrip("v")
    if re.match(r"(add|sub)(pd|sd)", o) or re.match(r"(add|sub)p", o): return "add/sub"
    if re.match(r"mul(pd|sd)", o): return "mul"
    if re.match(r"f(n)?m(add|sub)\d+(pd|sd)", o): return "fma"
    if re.match(r"(mov|broadcast|insert|extract|perm|blend|unpck|shuf|pxor|xorp|andp|andnp|orp|cvt|round|max|min|cmp|div|sqrt)", o):
        return "div/sqrt" if re.match(r"(div|sqrt)", o) else ("load/store/shuffle/logic")
    return "other (scalar, branch, address)"
n = len(rows); print(f"{sys.argv[1]}: {n} instructions, listed sum {tot:.2f}%")
mix = collections.Counter(); cnt = collections.Counter()
for p, a, op, rest in rows:
    c = cls(op); mix[c] += p; cnt[c] += 1
for c, p in mix.most_common(): print(f"  {c:34s} {cnt[c]:5d} instr  {p:6.2f}% of the function's samples")
top = int(sys.argv[2]) if len(sys.argv) > 2 else 10
print(f"hottest {top} instructions:")
for p, a, op, rest in sorted(rows, reverse=True)[:top]: print(f"  {p:5.2f}%  {a}  {op} {rest[:60]}")
# 64-instruction windows
win = collections.Counter()
for i, (p, a, op, rest) in enumerate(rows): win[i // 64] += p
print("hottest 5 windows of 64 instructions (first address, share):")
for w, p in win.most_common(5): print(f"  {rows[w*64][1]}  {p:5.2f}%")
