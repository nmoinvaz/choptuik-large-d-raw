import sys, numpy as np, scipy.linalg as sl
J, M, rho, CENTRE, Jc, Mc = sys.argv[1:7]
sys.argv = ["nk_point.py", CENTRE, "inf", J, M, f"--rho={rho}", f"--Jc={Jc}", f"--Mc={Mc}"]
sys.path.insert(0, "/home/nathan/Source/choptuik-361nk/solver/inner_conv")
import nk_point as P
cap = {}
orig = np.linalg.inv
def inv(a): cap["a"] = a; return orig(a)
np.linalg.inv = inv
s = P.Point(P.arb(0), P.Fraction(rho), int(J), int(M), lambda *a: None)
full, w, Eh = s.load(CENTRE)
s.defect([[v.mid() for v in p] for p in s.real(full)], P.arb(w).mid(), Eh); s.st.derivative_fields()
X = s.inverse(P.Matrices(s.st, s.J, s.M, max(s.M + 14, 41), s.J + 6, 1e-3))
a = cap["a"]; sv = sl.svdvals(a); print(f"J {J} M {M} rho {rho} n {a.shape[0]}: largest {sv[0]:.3e}, smallest 5: {sv[-5:][::-1]}", "|X'| col max", np.abs(X).sum(0).max())
U, sg, Vh = sl.svd(a)
n = a.shape[0]; half = s.half; inv_half = {v: k for k, v in half.items()}
for k in (-1, -2, -3):
    v = Vh[k].conj(); u = U[:, k]
    print("sv", sg[k])
    for name, vec in (("right", v), ("left", u)):
        idx = np.argsort(-abs(vec))[:6]
        print(" ", name, [(inv_half.get(int(i), "w"), round(float(abs(vec[i])), 3)) for i in idx])
print("profiles by j (max over mu) of smallest-sv vectors: right v, left u")
v = Vh[-1].conj(); u = U[:, -1]
for name, vec in (("v", v), ("u", u)):
    pr = {}
    for i in range(n):
        j = inv_half[i][0] if i in inv_half else -1
        pr[j] = max(pr.get(j, 0), abs(vec[i]))
    print(name, " ".join(f"{j}:{pr[j]:.1e}" for j in sorted(pr) if j in (-1, 0, 1, 2, 5, 10, 15, 20, 25, 28, 29, 30, 35, 40, 45, 50, 59, 60)))
