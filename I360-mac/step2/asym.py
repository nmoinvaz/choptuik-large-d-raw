"""asymmetry of the finite differences' D2 in the outer pair: D2[i][0][1] (from the k = 1 points) against D2[i][1][0]
(from k = 0), raw and as Y (D2_01 - D2_10) per row, and the chart's (z, oo) residual Y D2chart"""
import json, sys
sys.path.insert(0, '.')
from flint import arb, arb_mat, ctx
import certify_M as CM, certify_M2_fd as CFD
fdf, chf = sys.argv[1], sys.argv[2]
ctx.prec = CM.KPREC
fd = json.load(open(fdf))
_, T = CFD.chart1('data/M7_zero_mp_check.json', False, 7)
D1 = CFD.centre_D1('data/M7_zero_mp_check.json', T, 7)
ctx.prec = CM.KPREC
D2 = CFD.d2_arb(fd)
Y = D1.inv()
names = ['A', 'w', 'B3', 'C3', 'B5', 'C5', 'B7', 'C7']
a = arb_mat([[D2[i][0][1] - D2[i][1][0]] for i in range(8)])
ya = Y * a
G = [[arb(x) for x in r] for r in json.load(open(chf))['Gamma']]
D2c = CFD.chart_D2_arb(D2, D1, G, 7)
for i in range(8):
    rel = float(abs(a[i, 0]).mid()) / max(float(abs(D2[i][0][1]).mid()), 1e-300)
    yc = [float((Y * arb_mat([[D2c[r][j][k]] for r in range(8)]))[i, 0].mid()) for j, k in ((0, 0), (0, 1), (1, 0), (1, 1))]
    print(f'{names[i]:3s} D2_01 {float(D2[i][0][1].mid()):+.6e}  |D2_01 - D2_10| / |D2_01| {rel:.2e}  '
          f'Y(D2_01 - D2_10) {float(ya[i, 0].mid()):+.2e}  Y D2chart (00, 01, 10, 11) ' + ' '.join(f'{v:+.2e}' for v in yc))
