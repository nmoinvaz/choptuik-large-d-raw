import sys; sys.path.insert(0, '/home/sprite/wac78/solver/matter')
import numpy as np
import fluid_css_modes as fm
bg, sol, r = fm.build('/home/sprite/outac78/ec/ec_k13_za05_d20.json')
N = 40
for mapping in ('lin', 'quad'):
    M0, M1, xn, info = fm.assemble(bg, N, None, mapping)
    n = N + 1
    # exact gauge mode at nodes: need background derivatives; use finite differences of the fields along x via bg.eval
    def fields(x):
        return np.array(fm.to_fields(x, bg.eval(x))[:4])
    y = np.zeros((4, n))
    for j in range(n):
        x = xn[j] if j < N else 1e-9 * bg.xs
        h = 1e-6 * max(x, 1e-3)
        f0 = fields(x)
        if x + h > bg.xs:
            d = (3 * f0 - 4 * fields(x - h) + fields(x - 2 * h)) / (2 * h)
        else:
            d = (fields(x + h) - fields(x - h)) / (2 * h)
        R, V, a, A = f0
        y[:, j] = [2 * R + x * d[0], x * d[1], x * d[2], x * d[3]]
    if mapping == 'quad':
        y[1] = y[1] / np.array([xn[j] if j < N else 1e-9 * bg.xs for j in range(n)])
    res = M0 @ y.reshape(-1) - 1.0 * (M1 @ y.reshape(-1))
    res = res.reshape(4, n)
    print(mapping, 'row-block max residuals (rows scaled by x):', [float(np.max(np.abs(res[i]))) for i in range(4)])
    print('   residual by node for fluid R row:', np.round(res[0][:6], 6), '...', np.round(res[0][-4:], 6))
    print('   V row:', np.round(res[1][:6], 6), '...', np.round(res[1][-4:], 6))
    print('   a row:', np.round(res[2][:6], 6), '...', np.round(res[2][-4:], 6))
    print('   A row:', np.round(res[3][:6], 6), '...', np.round(res[3][-4:], 6))
