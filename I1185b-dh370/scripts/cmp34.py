"""cmp34.py ROOT_A ROOT_B: lam_fold()'s items from hp/data of two trees: value A, value B, quoted, unit, |B-A|/unit, pass"""
import os
import sys

sys.path.insert(0, os.getcwd())
import check_numbers as cn

rows = {}
for tag, root in (("A", sys.argv[1]), ("B", sys.argv[2])):
    cn.ROOT = root
    rows[tag] = cn.lam_fold()
print(f"{'item':38s} {'A':>12s} {'B':>12s} {'quoted':>10s} {'unit':>7s} {'|B-A|/u':>8s} A  B")
bad = 0
for a, b in zip(rows["A"], rows["B"]):
    assert a[0] == b[0]
    q, u = a[2], a[3]
    pa, pb = abs(a[1] - q) <= u, abs(b[1] - q) <= u
    bad += not pb
    print(f"{a[0]:38s} {a[1]:12.6g} {b[1]:12.6g} {q:10.6g} {u:7.1g} {abs(b[1] - a[1]) / u:8.2f} {'ok' if pa else 'NO'} {'ok' if pb else 'NO'}")
print(len(rows["B"]), "items;", bad, "fail in B")
