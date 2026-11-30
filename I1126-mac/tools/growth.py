"""#1126: growth per order of a profile_s.py series, from its log_norm, against 1/|t| of nearby singular images.

For a = hmob the image of z = infinity is t = -1/a and of z = 0 is t = 1, so a series dominated by z = infinity grows
by a per order and one dominated by z = 0 (E's own radius) by 1. The slope of ln|y_k| is fitted over order windows.
--mutate=shift adds 0.5 k to ln|y_k|, which must move every slope by 0.5 and so fail the |rate - a| <= 0.1 a test.

    python3 growth.py PROFILE.json [--mutate=shift]
"""
import json
import sys

import numpy as np

d = json.load(open(sys.argv[1]))
mut = "--mutate=shift" in sys.argv
a = float(d["a"])
ok = True
for k, v in d["log_norm"].items():
    v = np.array(v, dtype=float)
    ks = np.arange(len(v))
    if mut:
        v = v + 0.5 * ks
    out = []
    for lo, hi in ((10, 100), (300, 600), (600, len(v) - 1)):
        s = np.polyfit(ks[lo:hi], v[lo:hi], 1)[0]
        good = abs(np.exp(s) - a) <= 0.1 * a
        ok &= good
        out.append("orders %d-%d: e^%.4f = %.3f %s" % (lo, hi, s, np.exp(s), "near a" if good else "not a"))
    print("%s (a %g): %s" % (k, a, "; ".join(out)))
print("growth per order within 10%% of a = %g in every window: %s" % (a, "PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
