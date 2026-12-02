"""#1129 step 2 diagnostic (no pass/fail): profile_s.dmat_hp (the emulation planted_s2 and s2prec use) against hp's own
d/dtheta matrices hi + lo + c (hpkernel.driver.dmat_odd, form_s.dmat_even, form_s.dmat_corr), entry by entry, summed
exactly at 200 digits; also each against the exact sums. Usage: dmatcmp.py [M]"""
import sys
import mpmath as mp
sys.path.insert(0, "/Users/nathan/Source/choptuik-1129/hp")
sys.path.insert(0, "/Users/nathan/Source/choptuik-large-d/solver/factored_s")
import form_s  # noqa: E402
from hpkernel import driver as drv  # noqa: E402
from profile_s import dmat_hp  # noqa: E402

M = int(sys.argv[1]) if len(sys.argv) > 1 else 48
mp.mp.dps = 200
Do, De, Dox, Dex, rel = dmat_hp(M)
oh, ol = drv.dmat_odd(M)
eh, el = form_s.dmat_even(M)
co, ce = form_s.dmat_corr(M)
for nm, A, X, h, l, c in (("odd", Do, Dox, oh, ol, co), ("even", De, Dex, eh, el, ce)):
    big = max(abs(v) for v in X.flat)
    dhp = dem = dhl = 0
    nd = 0
    for i in range(M):
        for j in range(M):
            H = mp.mpf(float(h[i, j])) + mp.mpf(float(l[i, j])) + mp.mpf(float(c[i, j]))
            d = abs(H - A[i, j])
            if d:
                nd += 1
            dhp = max(dhp, d)
            dem = max(dem, abs(H - X[i, j]))
            dhl = max(dhl, abs(mp.mpf(float(h[i, j])) + mp.mpf(float(l[i, j])) - X[i, j]))
    print(f"{nm}: max|hp (hi + lo + c) - emulation| {mp.nstr(dhp / big, 5)} rel ({nd} entries differ); hp against "
          f"exact {mp.nstr(dem / big, 5)}; hp's hi + lo against exact {mp.nstr(dhl / big, 5)}; largest entry "
          f"{mp.nstr(big, 8)}", flush=True)
