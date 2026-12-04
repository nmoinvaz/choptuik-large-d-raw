#!/usr/bin/env python3
"""check_bias313.py OUT --quote=old|new [--mutate=quote]: the figures of notes/BIAS.md "The 1.1e-10 at D 215" against the
"#313:" line of a `track_c.py real` output. Each quoted number must equal the printed one rounded to the quoted digits.
Exit 0 when all pass. --mutate=quote changes the first quoted figure by one unit of its last digit: must exit 1."""
import re
import sys

OLD = dict(distance=1.1e-10, d_1D16=-1.06e-10, others_hi=4.0e-12, others_lo=-1.7e-9, spread=1.8e-9, meets=2e-13)
NEW = dict(distance=1.2e-10, d_1D16=-1.18e-10, others_hi=8.1e-11, others_lo=-1.8e-9, spread=1.9e-9, meets=2e-13)


def sig(x, n):
    return float(f"{x:.{n - 1}e}")


def main():
    pos = [a for a in sys.argv[1:] if not a.startswith("--")]
    opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
    q = dict(OLD if opt.get("quote") == "old" else NEW)
    if opt.get("mutate") == "quote":
        q["distance"] += 1e-11
    line = next(l for l in open(pos[0]) if "#313:" in l)
    nums = [float(v) for v in re.findall(r"[-+]\d\.\d+e[-+]\d+", line.split("20): ")[1].split("; spread")[0])]
    spread = float(re.search(r"spread (\d\.\d+e[-+]\d+)", line).group(1))
    meets = float(re.search(r"there: ([-+]\d\.\d+e[-+]\d+)", line).group(1))
    assert len(nums) == 6, nums
    others = nums[1:]
    # 1/D 18 is the first of the others: the old text's upper end; the new text's is the largest of the others
    hi = nums[1] if q is not NEW and opt.get("quote") == "old" else max(others)
    got = dict(distance=abs(nums[0]), d_1D16=nums[0], others_hi=hi, others_lo=min(others), spread=spread, meets=meets)
    digits = dict(distance=2, d_1D16=3, others_hi=2, others_lo=2, spread=2, meets=1)
    ok = True
    for k, v in q.items():
        good = sig(got[k], digits[k]) == v
        ok &= good
        print(f"{k:<10} quoted {v:+.2e}  printed {got[k]:+.3e}  {'OK' if good else 'FAIL'}")
    print("verdict:", "all quoted figures hold" if ok else "FAIL")
    return 0 if ok else 1


sys.exit(main())
