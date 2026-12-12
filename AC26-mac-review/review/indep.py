# Reviewer's own series code for the d = 3 profile ODE, independent of wavemap_f1_enclose.py: second-order form,
# sin(2f) from e = exp(2 i f) by e' = 2 i f' e, matched at r_m by Newton with difference quotients. Point values.
import sys, time
from flint import arb, acb, ctx
ctx.prec = int(sys.argv[5]) if len(sys.argv) > 5 else 400
I = acb(0, 1)

def m(x):
    return x.mid()

def centre(a, n):
    # (1 - r^2)(r^2 f')' = sin 2f, f_0 = 0, f_1 = a
    f = [arb(0), a]
    e = [acb(1), I * 2 * a]          # exp(2 i f)
    for k in range(2, n + 1):
        t = acb(0)
        for j in range(1, k):
            t += j * 2 * f[j] * e[k - j]
        rest = (I * t / k).imag       # [sin 2f]_k without its 2 f_k
        fk = m(((k - 1) * (k - 2) * f[k - 2] + rest) / (k * (k + 1) - 2))
        f.append(fk)
        e.append(m(I * 2 * fk + I * t / k) if True else None)
    return f

def cone(p, n):
    # x(2-x)((1-x)^2 phi')' + sin 2 phi = 0, phi_0 = 0, phi_1 = p; u = (1-x)^2 phi'
    phi = [arb(0), p]
    u = [p]
    e = [acb(1)]
    for k in range(1, n):
        t = acb(0)
        for j in range(1, k + 1):
            t += j * 2 * phi[j] * e[k - j]
        ek = I * t / k
        e.append(m(ek))
        Sk = ek.imag
        uk = m(((k - 1) * u[k - 1] - Sk) / (2 * k))
        u.append(uk)
        phi.append(m((uk + 2 * k * phi[k] - (k - 1) * phi[k - 1]) / (k + 1)))
    return phi

def ev(c, x):
    v = arb(0); d = arb(0)
    for k in range(len(c) - 1, -1, -1):
        v = v * x + c[k]
    for k in range(len(c) - 1, 0, -1):
        d = d * x + k * c[k]
    return v, d

def G(a, b, rm, NL, NR):
    fl, flp = ev(centre(a, NL), rm)
    ph, php = ev(cone(-b, NR), 1 - rm)
    return [fl - arb.pi() / 2 - ph, flp + php]

if __name__ == "__main__":
    rm = arb(sys.argv[1]); NL = int(sys.argv[2]); NR = int(sys.argv[3]); mode = sys.argv[4]
    if mode == "radii":
        a = arb("21.757414181878378833697277654894146984718725360975")
        b = arb("-0.305664411406801704432259612604392122956512305607")
        f = centre(a, NL); ph = cone(-b, NR)
        for k in (NL // 4, NL // 2, NL - 1):
            print("centre k", k, "|f_k|^(-1/k)", (abs(f[k]) ** (arb(-1) / k)).str(6))
        for k in (NR // 4, NR // 2, NR - 1):
            print("cone k", k, "|phi_k|^(-1/k)", (abs(ph[k]) ** (arb(-1) / k)).str(6))
        sys.exit()
    z = [arb("21.7574141818783788"), arb("-0.3056644114068017")]
    h = arb(10) ** -40
    for it in range(4):
        g0 = G(z[0], z[1], rm, NL, NR)
        ga = G(z[0] + h, z[1], rm, NL, NR); gb = G(z[0], z[1] + h, rm, NL, NR)
        J = [[(ga[0] - g0[0]) / h, (gb[0] - g0[0]) / h], [(ga[1] - g0[1]) / h, (gb[1] - g0[1]) / h]]
        det = J[0][0] * J[1][1] - J[0][1] * J[1][0]
        da = (J[1][1] * g0[0] - J[0][1] * g0[1]) / det
        db = (-J[1][0] * g0[0] + J[0][0] * g0[1]) / det
        z = [m(z[0] - da), m(z[1] - db)]
        print(it, "|G|", max(abs(g0[0]), abs(g0[1])).str(3), "step", abs(da).str(3), flush=True)
    print("a", z[0].str(60, radius=False))
    print("b", z[1].str(60, radius=False))
