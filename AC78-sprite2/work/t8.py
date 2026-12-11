import sys; sys.path.insert(0, '/home/sprite/wac78/solver/matter')
import numpy as np
import fluid_css_modes as fm
bg, sol, r = fm.build(sys.argv[1])
N = 100
M0, M1, xn, info = fm.assemble(bg, N, None, 'lin')
bad = np.argwhere(~np.isfinite(M0))
print('nonfinite entries', len(bad), 'rows', sorted(set(bad[:, 0]))[:10])
n = N + 1
for j in range(n):
    x, R, V, a, A, Rx, Vx = info[j]
    if not all(np.isfinite([x, R, V, a, A, Rx, Vx])):
        print('node', j, info[j])
print(info[0], info[-1])
