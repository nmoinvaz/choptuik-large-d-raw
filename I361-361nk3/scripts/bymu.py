"""bymu.py REPO_INNER_CONV STATE CENTRE...: the check's weighted difference by harmonic and by power"""
import sys
sys.path.insert(0, sys.argv[1]); import third_361_check as T
mp = T.mp; M, J, a, ws, Ys = T.read_state(sys.argv[2]); K = (M + 1) // 2; Jmax = 60
U = [[Ys[0][k]] + [mp.fsum(Ys[n][k] * (T.comb(j - 1, n - 1) * (-1) ** (j - n)) for n in range(1, j + 1)) / a ** j for j in range(1, Jmax + 1)] for k in range(K)]
for path in sys.argv[3:]:
    cen, wc, rho = T.read_centre(path); turn = 1j if abs(1j * U[0][0] - cen[0, 1]) < abs(-1j * U[0][0] - cen[0, 1]) else -1j
    d = [[abs(U[k][j] * turn ** (2 * k + 1) - cen.get((j, 2 * k + 1), 0)) * rho ** j for j in range(Jmax + 1)] for k in range(K)]
    print(path, "rho", mp.nstr(rho, 6))
    print("  by mu:", " ".join(f"{2 * k + 1}:{mp.nstr(2 * mp.fsum(d[k]), 2)}" for k in range(0, K, 2)), f"{M}:{mp.nstr(2 * mp.fsum(d[K - 1]), 2)}")
    print("  by j:", " ".join(f"{j}:{mp.nstr(2 * mp.fsum(d[k][j] for k in range(K)), 2)}" for j in range(0, Jmax + 1, 6)))
    for top in (21, 31, 39): print(f"  sum over mu <= {top}: {mp.nstr(2 * mp.fsum(mp.fsum(d[k]) for k in range((top + 1) // 2)), 3)}")
