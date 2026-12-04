"""Compare modecount_pivots.py's --json outputs item by item: python3 -I compare_kf22.py STORED.json A.json [B.json ...]

The items are `plain.*`, `mnorm` and `shifts.<part><shift>.*`, the numbers the run measures (the inputs, `consistency` and
`determinism` are not). For each item the stored value and, per later file, whether it equals it in bits. Exits 1 if a
later file differs from the stored one at any item. An item the stored file lacks (`darg` and `arg` of a shift, added
after it was made) is listed and not counted.
"""
import json
import sys


def flat(d, pre=""):
    out = {}
    for k, v in d.items():
        if k in ("state", "D", "M", "kf", "n", "lam", "entry", "consistency", "determinism"):
            continue
        if isinstance(v, dict):
            out.update(flat(v, pre + k + "."))
        else:
            out[pre + k] = v
    return out


def main():
    files = sys.argv[1:]
    stored, *runs = [flat(json.load(open(f))) for f in files]
    bad = [0] * len(runs)
    n = 0
    for k, sv in stored.items():
        n += 1
        row = [f"{k:28s} stored {sv!r:24.24}"]
        for i, r in enumerate(runs):
            same = r.get(k) == sv
            bad[i] += not same
            row.append(f"run{i + 1} {r.get(k)!r:24.24} {'==' if same else '!='}")
        print("  ".join(row))
    extra = sorted(set(runs[0]) - set(stored)) if runs else []
    print(f"{n} stored items; items only in the runs (not counted): {extra}")
    for i, f in enumerate(files[1:]):
        print(f"{f}: equal to the stored in {n - bad[i]} of {n}")
    sys.exit(1 if any(bad) else 0)


main()
