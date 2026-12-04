"""Compare two plan.json files of plan_probe.py: the planned Taylor segment ends, bit for bit.

    python3 -I plan_compare.py A.json B.json

Prints both hashes and, for each end that differs, the node, the index and the distance in ulps (B - A). Exits 1 if the
plans differ. A plan that differs (hp's `plan_path` takes libm `powf` roots) changes M, so read the det comparison after it.
"""
import json
import struct
import sys


def key(x):
    # monotone integer image of a double, so that a difference is a count of ulps
    i = struct.unpack("<q", struct.pack("<d", x))[0]
    return i if i >= 0 else -(i & 0x7FFFFFFFFFFFFFFF)


def main():
    a, b = (json.load(open(p)) for p in sys.argv[1:3])
    print(f"A {sys.argv[1]}: sha256 {a['sha256'][:16]}, hpkernel {a['hpkernel']}")
    print(f"B {sys.argv[2]}: sha256 {b['sha256'][:16]}, hpkernel {b['hpkernel']}")
    sa, sb = a["segs"], b["segs"]
    if [len(n) for n in sa] != [len(n) for n in sb]:
        print(f"PLAN DIFFERS: segments per node {[len(n) for n in sa]} against {[len(n) for n in sb]}")
        sys.exit(1)
    diff = [(i, j, key(float.fromhex(y)) - key(float.fromhex(x)))
            for i, (na, nb) in enumerate(zip(sa, sb)) for j, (x, y) in enumerate(zip(na, nb)) if x != y]
    n = sum(len(x) for x in sa)
    if not diff:
        print(f"PLAN EQUAL: all {n} ends equal in bits")
        return
    print(f"PLAN DIFFERS: {len(diff)} of {n} ends differ")
    for i, j, u in diff:
        print(f"  node {i} end {j}: {u:+d} ulp")
    sys.exit(1)


main()
