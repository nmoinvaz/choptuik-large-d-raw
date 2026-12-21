#!/usr/bin/env python3
"""Forecast for ln n0 = 41..44 from the stored rows at 40, 45 and 50 (I366-mac/lc_chain/), written before the runs.

delta_Phi = remainder + series + eta (b8m_h8.py). The series and eta parts are interpolated linearly in ln n0, the
remainder part log-linearly between 40 and 45: R(L) = R40 (R45/R40)^((L - 40)/5). theta of Lemma LC is extrapolated
linearly in ln n0 from 45 and 50; d0 is taken as the stored value, the same at 45 and 50.
    python3 forecast.py LC_CHAIN_DIR
"""
import json
import math
import sys

d = sys.argv[1]


def h8(L):
    return json.loads(open(f"{d}/h8_{L}_d0.out").read().strip().splitlines()[-1])


def lc(L):
    return json.loads(open(f"{d}/lc{L}.log").read().strip().splitlines()[-1])


a, b = h8(40), h8(45)
R40, R45 = a["delta_R"]["Phi"], b["delta_R"]["Phi"]
T40, T45 = a["delta_T"]["Phi"] + a["delta_eta"]["Phi"], b["delta_T"]["Phi"] + b["delta_eta"]["Phi"]
rate = math.log(R45 / R40) / 5
print(f"stored: delta_Phi 40 = {a['delta']['Phi']:.6g} (remainder {R40:.6g}), 45 = {b['delta']['Phi']:.6g} "
      f"(remainder {R45:.6g}); remainder rate d ln R / d ln n0 = {rate:.5f}")
l45, l50 = lc(45), lc(50)
th45, th50 = l45["lip"]["theta"], l50["lip"]["theta"]
print(f"stored: Lemma LC arc theta 45 = {th45:.6g}, 50 = {th50:.6g}; d0 45 = {l45['diag']['d0']:.8g}, "
      f"50 = {l50['diag']['d0']:.8g}")
print("L0  delta_Phi  (H8)(ii)  LC theta  LC  B8 arc d0=1e7")
for L in (40, 41, 42, 43, 44, 45):
    R = R40 * math.exp(rate * (L - 40))
    T = T40 + (T45 - T40) * (L - 40) / 5
    dp = R + T
    th = th45 + (th45 - th50) * (45 - L) / 5
    print(f"{L}  {dp:9.4f}  {'proved' if dp <= 200 else 'fails'}    {th:.4f}    closes  closes")
Lc = 40 + math.log((200 - T40) / R40) / rate
print(f"crossing delta_Phi = 200 by this form: ln n0 = {Lc:.3f}")
