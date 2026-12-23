"""Delta(1291) = Delta* + Delta_1/1289 for Z1 and Z2, Delta* = Delta_inf/(w/w_inf) with w/w_inf from the M = 7 value to the M = 7 value
minus 0.3 of the M 5 to 7 shift; the second solution goes through the same formula as the yardstick for the omitted 1/n^2 term."""
import json
import os
import sys

import mpmath as mp

mp.mp.dps = 40
OUT, RAW = sys.argv[1], sys.argv[2]  # the folder with slopes/, and I1326-mm5/third of the raw-data repository
DINF, N = mp.mpf("1.6438937454"), 1289
W = {"z1": ("1.1955292", "1.1855918358"), "z2": ("1.281204291", "1.2669262207")}   # w/w_inf at M = 5, 7
res = {}
for z, (w5, w7) in W.items():
    d1 = mp.mpf(json.load(open(f"{OUT}/slopes/tuned_{z}_r0.09.json"))["delta1"])
    d1b = mp.mpf(json.load(open(f"{OUT}/slopes/tuned_{z}_r0.10.json"))["delta1"])
    assert abs(d1 - d1b) < mp.mpf("1e-6")
    w7, w5 = mp.mpf(w7), mp.mpf(w5)
    ends = sorted(DINF / w + d1 / N for w in (w7, w7 - mp.mpf("0.3") * (w7 - w5)))
    res[z] = {"delta1": mp.nstr(d1, 15), "radii_differ_by": mp.nstr(d1b - d1, 3), "delta_lo": mp.nstr(ends[0], 7), "delta_hi": mp.nstr(ends[1], 7)}
s = mp.mpf(json.load(open(RAW + "/inputs/slope7_second_r0.10.json"))["delta1"])
got = mp.mpf("1.509092157644954039179862846")
res["second_minus_formula"] = {"w_M7": mp.nstr(got - DINF / mp.mpf("1.097717518") - s / N, 3), "w_series": mp.nstr(got - DINF / mp.mpf("1.0988427") - s / N, 3)}
w5, w7 = mp.mpf("1.102974183"), mp.mpf("1.097717518")
ends = sorted(DINF / w + s / N for w in (w7, w7 - mp.mpf("0.3") * (w7 - w5)))
res["second_range_same_rule"] = {"lo": mp.nstr(ends[0], 7), "hi": mp.nstr(ends[1], 7), "solved": mp.nstr(got, 7), "inside": bool(ends[0] < got < ends[1])}
json.dump(res, open(OUT + "/forecast_delta.json", "w"), indent=1)
print(json.dumps(res, indent=1))
