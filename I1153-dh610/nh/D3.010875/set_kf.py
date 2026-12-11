#!/usr/bin/env python3
"""#1153: a copy of a pilot state with kfreeze (p1 harmonics above it pinned to 0 in the solve) set in its meta; every array is the state's, bit for bit.

    python3 set_kf.py STATE.npz OUT.npz --kf 346
    python3 set_kf.py --selftest [--mutate=arrays|meta]

The solve pins p1's harmonics above kfreeze to 0 and drops the matching rows of p; the arrays are not touched, so the copy
is the same point with that formulation set. The check reloads OUT and requires every array equal to STATE's and every meta key
but kfreeze equal; --mutate=arrays flips one bit of zh and --mutate=meta changes ks as well: each makes the check fail (exit 1).
"""
import json
import sys

import numpy as np


def convert(src, dst, kf, mutate=""):
    z = np.load(src, allow_pickle=True)
    d = {k: z[k] for k in z.files}
    m = json.loads(str(d["meta"]))
    old = m["kfreeze"]
    m["kfreeze"] = kf
    if mutate == "meta":
        m["ks"] += 1
    if mutate == "arrays":
        d["zh"] = d["zh"].copy(); d["zh"][5] = np.nextafter(d["zh"][5], np.inf)
    d["meta"] = np.array(json.dumps(m))
    np.savez(dst, **d)
    w = np.load(dst, allow_pickle=True)
    ok = all(np.array_equal(z[k], w[k]) for k in z.files if k != "meta") and set(z.files) == set(w.files)
    m0, m1 = json.loads(str(z["meta"])), json.loads(str(w["meta"]))
    ok &= all(m0[k] == m1[k] for k in m0 if k != "kfreeze") and m1["kfreeze"] == kf and set(m0) == set(m1)
    return ok, old


def main():
    a = sys.argv
    mutate = next((x.split("=")[1] for x in a if x.startswith("--mutate=")), "")
    if "--selftest" in a:
        import os, tempfile
        d = tempfile.mkdtemp()
        np.savez(d + "/s.npz", zh=np.arange(8.0), zl=np.zeros(8), meta=np.array(json.dumps({"kfreeze": None, "ks": 250, "M": 4})))
        ok, _ = convert(d + "/s.npz", d + "/o.npz", 346, mutate)
        print("selftest", "passed" if ok else "FAILED", f"(mutate {mutate or 'none'})")
        return 0 if ok else 1
    ps = [x for x in a[1:] if x.endswith(".npz")]
    ok, old = convert(ps[0], ps[1], int(a[a.index("--kf") + 1]))
    print(f"{ps[1]}: kfreeze {old} -> {a[a.index('--kf') + 1]}, arrays and the other meta keys identical: {ok}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
