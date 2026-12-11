"""x^2 S0(x)/2 - 1 of the stored profile tables (eig2/p2_D<D>.json) at multiples of the core scale z^-1/2 and at fixed x
(S0 from the table's outward Taylor segments, float64; NaN inside the centre series' x1, not used).   python3 profile_shape.py D [D ...]"""
import json, sys
for D in sys.argv[1:]:
    T = json.load(open('/home/sprite/outac23c/eig2/p2_D%s.json' % D))
    outs = [(float(a), float(b), [float(c) for c in cc]) for a, b, cc in T['outs']]
    def S(x):
        for xj, h, a in outs:
            if xj <= x <= xj + h + 1e-15:
                t = x - xj
                return sum(a[k]*t**k for k in range(len(a)))
        return float('nan')
    z = float(T['z'])
    print('D %s: z = %.4g, S0(0) = %.4g, core scale z^-1/2 = %.3g' % (D, z, float(T['S0']), z**-0.5))
    for x in (3*z**-0.5, 10*z**-0.5, 30*z**-0.5, 1e-3, 1e-2, 0.1, 1.0, 2.0):
        print('   x = %.3g: x^2 S0/2 - 1 = %+.3e' % (x, x*x*S(x)/2 - 1))
