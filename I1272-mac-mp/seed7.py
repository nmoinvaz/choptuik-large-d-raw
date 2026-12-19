"""The M = 7 seed: the M = 5 zero of a run record, with B7, C7 from the summed amplitude series at that zero's A
(F_nu = sum_k f[k_nu] A^k, and B_nu = -2 Im F_nu, C_nu = 2 Re F_nu, the map that takes the series' F3, F5 at A 3.66,
w/w_inf 1.10 to hier_nb's M = 5 harmonics there to 0.3% and 10%), or zero.

    python3 seed7.py M5_RECORD SERIES_JSON [--zero]       prints the --p string for m7_zero_mp.py run --M=7

SERIES_JSON: I82-win2/sigF_w1.10_K45_J1500_p1280.json of this repository.
"""
import json
import sys

import mpmath as mp

mp.mp.dps = 60


def series_F(d, nu, A):
    s = mp.mpc(0)
    for k in range(nu, d["K"] + 1, 2):
        key = f"{k}_{nu}"
        if key in d["f"]:
            re, im = d["f"][key]
            s += mp.mpc(re, im) * A ** k
    return s


def main(rec, series, zero=False):
    with open(rec) as fh:
        z = json.load(fh)
    assert z["M"] == 5, "an M = 5 record"
    p = list(z["zero"])
    with open(series) as fh:
        d = json.load(fh)
    A = mp.mpf(p[0])
    for nu in (3, 5, 7):
        F = series_F(d, nu, A)
        print(f"# series at A {mp.nstr(A, 12)}, w/w_inf {d['wf']}: nu {nu}: B {mp.nstr(-2 * F.imag, 10)}, "
              f"C {mp.nstr(2 * F.real, 10)}", file=sys.stderr)
    if zero:
        b7, c7 = "0", "0"
    else:
        F7 = series_F(d, 7, A)
        b7, c7 = mp.nstr(-2 * F7.imag, 12), mp.nstr(2 * F7.real, 12)
    print(",".join(p + [b7, c7]))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], "--zero" in sys.argv)
