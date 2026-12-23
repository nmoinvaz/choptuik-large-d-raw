"""Whether two radii give the same zero: -J^-1 r from tuned jac.py records at one (A, w), r in hier.py's units, J the
S of fdS.py (raw, rho 0.10) in the same units. radius.py REC10.json REC09.json fdS.json 
Exit 1 unless the two points differ by <= 1e-7 in A and in w/w_inf. r1 in these units depends on the radius, so S is
exact only at rho 0.10: the check is for records at the zero, where r1 is near 0. The control is a rho 0.09 record at
another point (the M = 7 zero), which must exit 1.
"""
import json, sys
import numpy as np
sys.path.insert(0, '/Users/nathan/Source/choptuik-1326z9/solver/inner_stokes')
import zeros_by_M as Z

args = [a for a in sys.argv[1:] if not a.startswith('--')]
S = [[Z.mid(v) for v in r] for r in json.load(open(args[2]))['S']]
pts = []
for path in args[:2]:
    x, J, rho, M = Z.record(path)
    norm = lambda j1, radius: Z.normalised(x, {nu: (j1 if nu == 1 else 0j) for nu in range(1, M + 1, 2)}, radius, M)[0]
    cols = [norm(S[0][k] + 1j * S[1][k], 0.10) for k in (0, 1)]
    Jn = np.array([[c.real for c in cols], [c.imag for c in cols]])
    r = norm(J[1], rho)
    d = -np.linalg.solve(Jn, [r.real, r.imag])
    pts.append((x[0] + d[0], x[1] + d[1]))
    print(f"{path}: rho {rho} |r_1| {abs(r):.6e} d {d[0]:+.6e} {d[1]:+.6e} zero {x[0] + d[0]:.10f} {x[1] + d[1]:.10f}")
diff = [pts[1][k] - pts[0][k] for k in (0, 1)]
ok = max(map(abs, diff)) <= 1e-7
print(f"difference dA {diff[0]:+.3e} dw {diff[1]:+.3e}", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
