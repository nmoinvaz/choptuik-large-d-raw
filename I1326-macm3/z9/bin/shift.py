"""Where the zero of a record at another radius lies from its own (A, w): -J^-1 r, both in hier.py's units.
shift.py REC.json S.json RHO_S [--mutate=sign]. J is the raw S of S.json mapped at radius RHO_S."""
import json, sys
import numpy as np
sys.path.insert(0, '/Users/nathan/Source/choptuik-1326z9/solver/inner_stokes')
import zeros_by_M as Z

rec, sfile, rho_s = sys.argv[1], sys.argv[2], float(sys.argv[3])
x, J, rho, M = Z.record(rec)
S = [[Z.mid(v) for v in r] for r in json.load(open(sfile))['S']]
norm = lambda j1, radius: Z.normalised(x, {nu: (j1 if nu == 1 else 0j) for nu in range(1, M + 1, 2)}, radius, M)[0]
cols = [norm(S[0][j] + 1j * S[1][j], rho_s) for j in (0, 1)]
if '--mutate=sign' in sys.argv:
    cols = [-c for c in cols]
Jn = np.array([[c.real for c in cols], [c.imag for c in cols]])
r = norm(J[1], rho)
d = -np.linalg.solve(Jn, [r.real, r.imag])
print(f"{rec}: M {M} rho {rho} A {x[0]!r} w {x[1]!r} |r_1| {abs(r):.6e} shift dA {d[0]:+.3e} dw {d[1]:+.3e}")
