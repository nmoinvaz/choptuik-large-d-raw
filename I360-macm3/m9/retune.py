"""Shift of harmonics 3..7 from the M = 7 zero to the tuned M = 9 state at the same (A, w), in units of |F9| there."""
import json
import mpmath as mp

mp.mp.dps = 50


def m(s):
    return mp.mpf(str(s).strip("[]").split("+/-")[0] or 0)


a = [m(v) for v in json.load(open("/Users/nathan/Source/choptuik-360n/solver/proof/data/M7_zero_mp.json"))["zero"]]
b = [m(v) for v in json.load(open("tune_r11_final.json"))["p_final"]]


def F(x, nu):
    return (x[2 * ((nu - 3) // 2) + 3] - 1j * x[2 * ((nu - 3) // 2) + 2]) / 2


for nu in (3, 5, 7):
    print(f"|dF{nu}| / |F9| = {mp.nstr(abs(F(b, nu) - F(a, nu)) / abs(F(b, 9)), 3)}")
