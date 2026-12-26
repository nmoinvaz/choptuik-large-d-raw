import glob, math, sys, numpy as np, re
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-1326s89/solver/inner_conv")
import ladder_n as L

def u_series(F, m_max):                       # coefficients of t^m, t = u/a, from those of v^j, v = t/(1 + t)
    out = [F[0]]
    for m in range(1, m_max + 1):
        out.append(sum(F[j] * ((-1) ** (m - j) * math.comb(m - 1, j - 1)) for j in range(1, m + 1)))
    return np.array(out)

def roots(c, lo, hi):                         # c_m = p c_(m-1) + q c_(m-2), m in [lo, hi), each row scaled by its size
    A = np.array([[c[m - 1], c[m - 2]] for m in range(lo, hi)]); b = c[lo:hi]
    w = 1 / np.abs(b)
    p, q = np.linalg.lstsq(A * w[:, None], b * w, rcond=None)[0]
    r = np.roots([1, -p, -q]); r = r[np.argmax(np.abs(r))]
    return 1 / r, np.linalg.norm((A @ [p, q] - b) * w) / math.sqrt(len(b))

for path in sys.argv[1:]:
    M, J, a, w, Y, Z = L.read(path)
    c = u_series(Y[:61, 0], 60)
    out = []
    for lo, hi in ((20, 35), (28, 43), (36, 51)):
        t, res = roots(c, lo, hi)
        u = t * a
        out.append(f"{abs(u):.4f}@{math.degrees(math.atan2(u.imag, u.real)):+.0f} -2Re {-2 * u.real:.4f} (res {res:.0e})")
    print(re.sub(r".*[\\/]", "", path)[:30].ljust(30), " | ".join(out))
