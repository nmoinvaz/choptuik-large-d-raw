"""python3 pow_samples.py > pow_samples.txt

The two float powers of the route 3 scripts that round to an int sample point (route3_cancel.py wmax, route3_growth.py measure),
against mpmath at 60 digits: does the rounded point agree, and how far is the exact value from a half-integer, in ulps of the
float? A libm pow is within 1 ulp, so a distance of more than a few ulps means no libm can move the point."""
import math
from mpmath import mp, mpf, floor

mp.dps = 60


def point(exact):
    return int(floor(exact + mpf(1) / 2))


def gap_ulps(exact):
    frac = abs((exact - floor(exact)) - mpf(1) / 2)
    return frac, float(frac / (mpf(math.ulp(float(exact)))))


rows = []
for J in (200, 400, 600, 800, 1000, 1200, 1600, 2000):
    for lo, hi in ((J // 8, J // 4), (J // 2, J)):
        for k in range(9):
            f = int(round(lo * (hi / lo) ** (k / 8)))
            e = mpf(lo) * (mpf(hi) / lo) ** (mpf(k) / 8)
            fr, u = gap_ulps(e)
            rows.append(("cancel", f"J={J} lo={lo} hi={hi} k={k}", f, point(e), fr, u))
for J in (600, 1600):
    for k in range(128):
        f = int(round(J / 4 * 4 ** (k / 127)))
        e = mpf(J) / 4 * mpf(4) ** (mpf(k) / 127)
        fr, u = gap_ulps(e)
        rows.append(("growth", f"J={J} k={k}", f, point(e), fr, u))

print("# kind  site  float_point  mpmath60_point  |exact - nearest half-integer|  that in ulps of the float")
for r in rows:
    print(f"{r[0]} {r[1]} {r[2]} {r[3]} {mp.nstr(r[4], 4)} {r[5]:.3g}")
bad = [r for r in rows if r[2] != r[3]]
pairs = len({(r[1].split(" k=")[0]) for r in rows if r[0] == "cancel"})
mn = min(rows, key=lambda r: r[4])
print(f"# {len(rows)} points, {pairs} (J, lo, hi) pairs and {len({r[1].split(' k=')[0] for r in rows if r[0] == 'growth'})} growth J; "
      f"{len(bad)} where the float point differs from mpmath's")
print(f"# nearest to a half-integer: {mn[0]} {mn[1]}, {mp.nstr(mn[4], 4)} away = {mn[5]:.3g} ulps")
