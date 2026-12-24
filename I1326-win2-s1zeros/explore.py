"""zeros of S1 in x near 13.5, 19 and 24.4 at the stored nodes, by a few approximants (a look, to choose new nodes)"""
import sys, glob, re
sys.path.insert(0, '/Users/nathan/Source/choptuik-large-d/solver/independent_second_zero')
import mpmath as mp, lapl, statistics as st
mp.mp.dps = 60
f = sys.argv[1]
sig, d = lapl.load_sigma(f)
w = re.search(r'w(1\.\d+)_', f).group(1)
c = lapl.laplace_coeffs(sig)
n = len(c)
print(f"w {w}: {n} coefficients", flush=True)
for tot in ([n - 2, n - 3]):
    trip = [(p, q, tot - p - q) for p in range(4, 10) for q in range(4, 10) if 4 <= tot - p - q <= 9]
    trip = sorted(trip, key=lambda t: max(t) - min(t))[:5]
    for t in trip:
        ct, info = lapl.qhp_extend(c[:tot + 2], *t, 200)
        r = []
        for x0 in (7.4, 13.5, 19.0, 24.4):
            x, zi = lapl.find_zero(ct, x0, maxit=25)
            r.append(f"{float(x.real):8.4f} {float(x.imag):+8.4f}" if zi["converged"] else "   -   ")
        print(w, tot + 2, t, "growth %.2f" % float(lapl.growth(ct, 200)), " | ".join(r), flush=True)
