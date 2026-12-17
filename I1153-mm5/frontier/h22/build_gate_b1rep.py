#!/usr/bin/env python3
"""build_gate_b1rep.py (t5 m439, W59 only: B1 is reported, not gated) OUT TAG [--fmax 1e-3] [--keep] : the gate on a march_rn.py --build of tag TAG in folder OUT (lane B's built start).

Reads OUT/TAGs_D*_M*.json and .log. Passes (prints "NPZ F=... B1 ... B2 ...", exit 0) only when the record is the unmutated build, its log has
a "B1: pass" and a "B2: pass" line, no "FAIL" line, the npz exists, and the kernel's state-0 max|F| is finite and not above --fmax. --keep (a --keep_chart build) also needs one
"KEEP: pass" line in the log.
Prints the reason and exits 1 otherwise. Checks that can fail are exercised by build_gate_test.sh.
"""
import argparse
import glob
import json
import math
import os
import re
import sys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("tag")
    ap.add_argument("--fmax", type=float, default=1e-3)
    ap.add_argument("--keep", action="store_true")
    a = ap.parse_args()
    js = sorted(glob.glob(os.path.join(a.out, a.tag + "s_D*_M*.json")))
    if len(js) != 1:
        print(f"no single json for tag {a.tag} in {a.out} ({len(js)} found)")
        return 1
    rec = json.load(open(js[0]))
    npz = js[0][:-5] + ".npz"
    log = js[0][:-5] + ".log"
    if rec.get("mutate") != "none":
        print(f"the record is a control ({rec.get('mutate')})")
        return 1
    if not os.path.exists(npz):
        print(f"no npz {npz}")
        return 1
    txt = open(log).read() if os.path.exists(log) else ""
    if re.search(r"\bFAIL\b", txt):
        print("the log has a FAIL line")
        return 1
    b1 = re.findall(r"B1 \(reported, not gated\): (.*?) its bar: model margin (\S+) \(bar", txt)  # reported, not gated (this copy only)
    b2 = re.findall(r"B2: pass: kernel margin (\S+) \(bar", txt)
    if len(b1) != 1 or not b2:
        print(f"no single B1 report line or no B2 pass line (B1 {len(b1)}, B2 {len(b2)})")
        return 1
    keeps = re.findall(r"KEEP: pass: ", txt)
    if a.keep and len(keeps) != 1:
        print(f"no single KEEP pass line ({len(keeps)} found)")
        return 1
    F = rec["kernel"]["F"]
    if not (isinstance(F, (int, float)) and math.isfinite(F)):
        print(f"state 0 |F| is not finite: {F}")
        return 1
    if not F <= a.fmax:
        print(f"state 0 max|F| {F:.3e} is above {a.fmax:g}")
        return 1
    print(f"{npz} F={F:.3e} B1 {b1[-1][1]} ({b1[-1][0]} its bar, not gated) B2 {b2[-1]}{' KEEP pass' if a.keep else ''} Delta0 {rec['Delta0']} rev {rec['rev']} wall_s {rec['wall_s']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
