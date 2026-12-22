"""pole.py: det L_k of the M = 3 horizon recurrence, k = 27, from the polished states, in mpmath and with the 3 x 3 determinant written out (no arb, no join2_radii).
Odd harmonics at the points theta_i = i pi/3: d/dtheta on {cos, sin (1, 3)} needs 3 points of the half period; the matrix is taken from its defining property on e^{i m theta}, m odd."""
import glob, json, sys, os
import mpmath as mp
mp.mp.dps = 40
M = 3
def dmat(odd):
    ms = (-1, 1, 3) if odd else (-2, 0, 2)
    th = [mp.pi * i / M for i in range(M)]
    E = mp.matrix(M, M); DE = mp.matrix(M, M)
    for i in range(M):
        for j, m in enumerate(ms):
            z = mp.expjpi(mp.mpf(m * i) / M); E[i, j] = z; DE[i, j] = (1j * m if m != 3 else 0) * z
    D = DE * E ** -1
    return D.apply(mp.re)
Do, De = dmat(True), dmat(False)
def det27(z, D, k=27):
    n = mp.mpf(D) - 2; mh = z[6:9]; om = 2 * mp.pi / z[9]; q0 = [2 * m * m for m in mh]
    A = om * De - mp.diag([n - 1 + q for q in q0]); X = mp.lu_solve(A, mp.matrix(q0)); G = [-(n - 1) * x / (1 + x) for x in X]
    L = om * Do + mp.diag([k * (1 - g) - (g + n / 2 - 1) for g in G]); a = L
    return a[0,0]*(a[1,1]*a[2,2]-a[1,2]*a[2,1]) - a[0,1]*(a[1,0]*a[2,2]-a[1,2]*a[2,0]) + a[0,2]*(a[1,0]*a[2,1]-a[1,1]*a[2,0]), G
print("odd D", [mp.nstr(Do[0, j], 8) for j in range(3)], "even D", [mp.nstr(De[0, j], 8) for j in range(3)])
pts = []
for f in sorted(glob.glob("dline*/z_*.json")) + ["in/z50_ks320_K620.json"]:
    d = json.load(open(f)); z = [mp.mpf(x.split()[0].strip("[")) if isinstance(x, str) else mp.mpf(x) for x in d["z"]]; v, G = det27(z, d["D"]); pts.append((mp.mpf(d["D"]), v))
pts = sorted(set(p for p in pts if p[0] != mp.mpf("50.2759"))); print("  ".join("%s:%s" % (mp.nstr(a, 7), mp.nstr(b, 4)) for a, b in pts))
near = sorted(pts, key=lambda p: abs(p[0] - mp.mpf("50.276")))[:4]
root = sum(a * mp.fprod(-w[1] / (v - w[1]) for w in near if w[1] != v) for a, v in near); print("zero of det L27 by inverse interpolation on", [mp.nstr(p[0], 7) for p in near], "D* =", mp.nstr(root, 9))
