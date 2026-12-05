import sys
exec(open('/home/sprite/out1224/premise_test.py').read().split('# ---------------- P1')[0])
def scan(name, names, kmin=8, kmax=14):
    t = rd(name); t = [r for r in t if all(r.get(n, '') != '' for n in names[:2])]
    # one row per D
    seen = {}; 
    for r in t:
        seen.setdefault(Fraction(Decimal(r['D'])), r)
    Dex = sorted(seen); rows = [seen[d] for d in Dex]
    y = [mpf_of(total_parts(r, names)) for r in rows]
    xX = [mpf_of(d) for d in Dex]; xF = [mp.mpf(float(r['D'])) for r in rows]
    dd = [slope(Dex[i]) * float(Fraction(float(rows[i]['D'])) - Dex[i]) for i in range(len(rows))]
    big = [j for j, d in enumerate(dd) if abs(d) >= 1e-17]
    print(f"{name}: {len(rows)} D, {len(big)} with |dDelta|>=1e-17 (max {max(abs(d) for d in dd):.2e}); D {float(Dex[0]):.3f}-{float(Dex[-1]):.3f}")
    for k in range(kmin, kmax + 1):
        rX = cheb_fit(xX, y, k); rF = cheb_fit(xF, y, k)
        print(f"   k {k:2d}: rms(big) X {rms([rX[j] for j in big]):.2e}  F {rms([rF[j] for j in big]):.2e}")
scan('delta_kf21.csv', ['Delta_q0', 'Delta_q1', 'Delta_q2', 'Delta_q3'])
