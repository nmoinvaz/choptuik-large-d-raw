"""Bit comparison of hpkernel.driver states (#1149): the first file against each other, zh and zl as raw 64-bit words.
Exit 0 when every file after the first but the last equals the first bit for bit (the last is the stored reference,
reported only); with one comparison file it must equal. --mutate flips the last bit of the second file's Delta lo word
(a control: the comparison must then fail, exit 1). --noref: no stored reference, every file must equal the first."""
import json
import sys

import numpy as np

mutate = "--mutate" in sys.argv
noref = "--noref" in sys.argv
fs = [a for a in sys.argv[1:] if a not in ("--mutate", "--noref")]


def load(f):
    d = np.load(f)
    return d["zh"].copy(), d["zl"].copy(), json.loads(str(d["meta"]))


ah, al, am = load(fs[0])
print(f"{fs[0]}: n {len(ah)}, Delta hi {ah[-1]!r} lo {al[-1]!r}, |F| {am.get('F')}")
bad = 0
for i, f in enumerate(fs[1:], 1):
    bh, bl, bm = load(f)
    if mutate and i == 1:
        bl.view(np.uint64)[-1] ^= np.uint64(1)
    same = len(bh) == len(ah) and np.array_equal(ah.view(np.uint64), bh.view(np.uint64)) and \
        np.array_equal(al.view(np.uint64), bl.view(np.uint64))
    ref = not noref and len(fs) > 2 and i == len(fs) - 1
    dz = np.max(np.abs((bh - ah) + (bl - al))) if len(bh) == len(ah) else float("nan")
    nd = int(np.sum((ah.view(np.uint64) != bh.view(np.uint64)) | (al.view(np.uint64) != bl.view(np.uint64)))) \
        if len(bh) == len(ah) else -1
    dD = (bh[-1] - ah[-1]) + (bl[-1] - al[-1])
    print(f"{f}: {'equal bit for bit' if same else 'DIFFERS'}; words differing {nd} of {len(ah)}, max |dz| {dz:.3e}, "
          f"Delta hi {bh[-1]!r} lo {bl[-1]!r}, dDelta {dD:+.3e}, |F| {bm.get('F')}" + (" (stored reference)" if ref else ""))
    if not same and not ref:
        bad = 1
print("exit", bad)
sys.exit(bad)
