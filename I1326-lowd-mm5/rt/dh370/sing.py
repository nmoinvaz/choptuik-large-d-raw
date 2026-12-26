"""sing.py STATE D [ntheta]: where the series of Y, Z, E, c, 1/b and alpha a in v stop converging, at real theta (two-term fits of the coefficients)"""
import sys, gzip, math
import numpy as np, gmpy2
from gmpy2 import mpfr, mpc
gmpy2.get_context().precision = 420
path, D = sys.argv[1], float(sys.argv[2]); nt = int(sys.argv[3]) if len(sys.argv) > 3 else 8
t = (gzip.open(path, "rt") if path.endswith("gz") else open(path)).read().split()
M, J, a, w = int(t[0]), int(t[1]), mpfr(t[2]), mpfr(t[3])
K = (M + 1) // 2
v = np.array([mpfr(x) for x in t[4:4 + 4 * K * (J + 1)]], dtype=object).reshape(J + 1, 2, K, 2)
n = mpfr(sys.argv[2]) - 2; e = 1 / n; e1 = e / (1 - e)
print(f"{path.split('/')[-1]}: M {M} J {J} a {float(a)} w {float(w):.6f} Delta {2*math.pi/float(w):.9f}")
h = lambda x: float(gmpy2.log2(abs(x))) if x else -9e9
for name, f in (("Y", 0), ("Z", 1)):
    print(" ", name, "log2 max over harmonics at power", " ".join(f"{k}:{max(h(x) for x in v[k, f].ravel()):.0f}" for k in range(0, J + 1, max(1, J // 10))))
def two(x, lo, hi):
    """roots 1/v* of the recurrence x_(k+1) = p x_k + q x_(k-1), least squares over lo..hi with each row scaled"""
    A = []; b = []
    for k in range(lo, hi):
        s = max(abs(x[k + 1]), abs(x[k]), abs(x[k - 1]))
        if s == 0: return None
        A.append([float(x[k] / s), float(x[k - 1] / s)]); b.append(float(x[k + 1] / s))
    (p, q), res, *_ = np.linalg.lstsq(np.array(A), np.array(b), rcond=None)
    r = np.roots([1, -p, -q]); z = 1 / r
    z = z[np.argsort(abs(z))]
    return z, float(np.sqrt(res[0] / len(b))) if len(res) else 0
def show(x, J):
    out = []
    for lo, hi in ((J // 2, J * 2 // 3), (J * 2 // 3, J * 5 // 6)):
        r = two(x, lo, hi)
        out.append("none" if r is None else f"|v| {abs(r[0][0]):.4f} arg {abs(math.degrees(np.angle(r[0][0]))):5.1f}{'' if abs(r[0][0].imag)>1e-9 else f' and {abs(r[0][1]):.3f}@{abs(math.degrees(np.angle(r[0][1]))):.0f}'} fit {r[1]:.0e}")
    return "; ".join(out)
def horner(x, z):
    s = mpfr(0)
    for c in reversed(x): s = s * z + c
    return s
conv = lambda x, y, k, l0=0: gmpy2.fsum([x[l] * y[k - l] for l in range(l0, k + 1)])
fields = {}
for i in range(nt):
    th = math.pi * i / nt
    cs = [(gmpy2.cos(mpfr(2 * m + 1) * gmpy2.const_pi() * i / nt), gmpy2.sin(mpfr(2 * m + 1) * gmpy2.const_pi() * i / nt)) for m in range(K)]
    val = lambda f: [2 * gmpy2.fsum([v[k, f, m, 0] * cs[m][0] - v[k, f, m, 1] * cs[m][1] for m in range(K)]) for k in range(J + 1)]
    Y, Z = val(0), val(1)
    N = J
    YY = [conv(Y, Y, k) for k in range(N + 1)]; ZZ = [conv(Z, Z, k) for k in range(N + 1)]
    Q = []; s = mpfr(0)
    for k in range(N + 1): Q.append(YY[k] + e * s); s += a * ZZ[k]
    E, X, U = [], [], [mpfr(0)]; s = mpfr(0)
    for k in range(N + 1):
        r = Q[k] / 2 + (2 * e1 * (k - 1) * E[k - 1] if k else 0) + (e1 * gmpy2.fsum([U[l] * X[k - l] for l in range(1, k + 1)]) if k else 0)
        E.append(r / (1 + 2 * e1 * (1 + k))); X.append(Q[k] / 2 - E[k]); s += E[k]; U.append(a * s)
    c = [mpfr(1)]
    for k in range(1, N + 1): c.append((gmpy2.fsum([U[l] * c[k - l] for l in range(1, k + 1)]) + 2 * (k - 1) * c[k - 1]) / (2 * k))
    b = [1 + 0 * e] + [U[k] / (n - 1) for k in range(1, N + 1)]
    f = [mpfr(1)]
    for k in range(1, N + 1): f.append(-gmpy2.fsum([b[l] * f[k - l] for l in range(1, k + 1)]))
    g = [conv(c, b, k) for k in range(N + 1)]
    fields[i] = (Y, Z, E, c, f, g)
    print(f" theta {th:.3f}")
    for nm, x in zip(("Y", "Z", "E", "c", "1/b", "alpha a"), fields[i]): print(f"   {nm:8s} {show(x, N)}")
# the light cone: w x' = x - c(x^2, theta), run backwards in theta where it is stable, from the series of c by harmonics on nt points
P = 2 * nt
C = [[float(x) for x in fields[i][3]] for i in range(nt)]                  # c has period pi
def cval(xi, th):
    u = xi * xi; vv = u / (u + float(a))
    vals = np.array([np.polynomial.polynomial.polyval(vv, C[i][:J * 2 // 3]) for i in range(nt)])
    F = np.fft.fft(vals) / nt; kk = np.fft.fftfreq(nt, 1 / nt)
    return float(np.real(np.sum(F * np.exp(2j * kk * th))))
xi, th, dt = 1.0, 0.0, -math.pi / 60; W = float(w); track = []
for s in range(60 * 6):
    F = lambda x, t: (x - cval(x, t)) / W
    k1 = F(xi, th); k2 = F(xi + dt / 2 * k1, th + dt / 2); k3 = F(xi + dt / 2 * k2, th + dt / 2); k4 = F(xi + dt * k3, th + dt)
    xi += dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4); th += dt
    if s >= 300: track.append(xi * xi)
vv = [u / (u + float(a)) for u in track]
print(f" light cone (x^2 units u = xi^2): u {min(track):.4f} to {max(track):.4f}, v {min(vv):.4f} to {max(vv):.4f}")
