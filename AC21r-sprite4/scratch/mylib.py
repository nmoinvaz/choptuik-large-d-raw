"""My own (non-validated) series for the two invariant curves, from the equations alone. mpmath only."""
import mpmath as mp

import os
def _al():
    return mp.mpf(1)/5 + mp.mpf(os.environ.get('MY_ALPHA_SHIFT','0'))      # evaluated at call time, at the caller's precision; the shift is for a control only


def cpoly(r):
    a = _al()
    return (-(2*a + 1), (a - 1)*r - 3*a - 1, -r)        # c(T) = c2 T^2 + c1 T + c0


def Fqt(q, T, r):
    """(q,T)-system (psi time)"""
    a = _al(); c2, c1, c0 = cpoly(r)
    return 2*q*(a*a*q + c2*T*T + c1*T + c0), q*(3*a*a*T + a*(r - 1)) - T*(T + 1)*(T + r)


def Fpt(p, T, r):
    """(p,T)-system (sigma time)"""
    a = _al(); c2, c1, c0 = cpoly(r)
    return -2*a*a*p - 2*(c2*T*T + c1*T + c0)*p*p, 3*a*a*T + a*(r - 1) - p*T*(T + 1)*(T + r)


def Ps(r):
    """P_s from D_Z = 0, N_Z = 0 (my derivation): returns (W, Z, S, T, q)"""
    a = _al()
    aZ, bZ = (1 - a)/2, (1 + 2*a)/2
    cZw, cZz = (1 - a)/2, (1 + a)/2
    # W = -(1 + cZz Z)/cZw ; N_Z = -(r + aZ W + bZ Z) Z + a/2 W^2 = k2 Z^2 + k1 Z + k0
    # W = w0 + w1 Z
    w0, w1 = -1/cZw, -cZz/cZw
    # -(r + aZ (w0 + w1 Z) + bZ Z) Z + a/2 (w0 + w1 Z)^2
    k2 = -(aZ*w1 + bZ) + a/2*w1*w1
    k1 = -(r + aZ*w0) + a*w0*w1
    k0 = a/2*w0*w0
    disc = k1*k1 - 4*k2*k0
    sols = []
    for sg in (1, -1):
        Z = (-k1 + sg*mp.sqrt(disc))/(2*k2)
        W = w0 + w1*Z
        sols.append((W, Z, (W - Z)/2, (W + Z)/2, ((W - Z)/2)**2))
    return sols


def lin_J(F, x, r, h=None):
    """analytic Jacobian of the (q,T)- or (p,T)-field (F is Fqt or Fpt)"""
    a = _al(); c2, c1, c0 = cpoly(r)
    u, T = x
    cT = c2*T*T + c1*T + c0; dc = 2*c2*T + c1
    J = mp.matrix(2, 2)
    if F is Fqt:
        J[0, 0] = 4*a*a*u + 2*cT; J[0, 1] = 2*u*dc
        J[1, 0] = 3*a*a*T + a*(r - 1); J[1, 1] = 3*a*a*u - (3*T*T + 2*(r + 1)*T + r)
    else:
        J[0, 0] = -2*a*a - 4*cT*u; J[0, 1] = -2*dc*u*u
        J[1, 0] = -T*(T + 1)*(T + r); J[1, 1] = 3*a*a - u*(3*T*T + 2*(r + 1)*T + r)
    return J


def lin_J_num(F, x, r):
    J = mp.matrix(2, 2)
    for k in range(2):
        for i in range(2):
            def f(e, i=i, k=k):
                y = list(x); y[k] = y[k] + e
                return F(y[0], y[1], r)[i]
            J[i, k] = mp.diff(f, 0)
    return J


def series_qt(r, NT, which=1, norm='max'):
    """analytic slow manifold of P_s in the (q,T) chart: F(x_eq + y(u)) = mu u y'(u), y = sum_{j>=1} a_j u^j.
    a_1 = eigenvector of the smaller |eigenvalue|, scaled so that max(|a11|,|a12|) = 1 (norm='max') or Euclid 1.
    Returns (xeq, mu, lam_f, J, a) with a[j] = (a1j, a2j), a[0] = (0,0)."""
    W, Z, S, T, q = Ps(r)[which]
    xeq = (q, T)
    J = lin_J(Fqt, xeq, r)
    # eigen by closed form of 2x2
    tr = J[0, 0] + J[1, 1]; det = J[0, 0]*J[1, 1] - J[0, 1]*J[1, 0]
    d = mp.sqrt(tr*tr - 4*det)
    l1, l2 = (tr - d)/2, (tr + d)/2
    mu, lf = (l1, l2) if abs(l1) < abs(l2) else (l2, l1)
    # eigenvector (J - mu) v = 0
    v = [J[0, 1], mu - J[0, 0]]
    if abs(v[0]) + abs(v[1]) < mp.mpf(10)**(-mp.mp.dps//2):
        v = [mu - J[1, 1], J[1, 0]]
    nv = max(abs(v[0]), abs(v[1])) if norm == 'max' else mp.sqrt(v[0]**2 + v[1]**2)
    if v[0] < 0:
        nv = -nv                # u > 0 = q growing
    v = [v[0]/nv, v[1]/nv]
    a1 = _al(); a2 = a1*a1
    c2, c1, c0 = cpoly(r)
    A = [[mp.mpf(0)]*(NT + 1) for _ in range(2)]            # A[0] = y1 coeffs, A[1] = y2 coeffs
    A[0][1], A[1][1] = v
    # series for Q = q + y1, X = T + y2 ; products stored as full coefficient lists
    Q = [mp.mpf(0)]*(NT + 1); X = [mp.mpf(0)]*(NT + 1)
    Q[0], X[0] = xeq
    Q[1], X[1] = v
    QX = [mp.mpf(0)]*(NT + 1); X2 = [mp.mpf(0)]*(NT + 1); QX2 = [mp.mpf(0)]*(NT + 1)
    QQ = [mp.mpf(0)]*(NT + 1); X3 = [mp.mpf(0)]*(NT + 1)

    def conv(P1, P2, j):
        return mp.fsum(P1[i]*P2[j - i] for i in range(j + 1))

    def update(j):
        QQ[j] = conv(Q, Q, j); QX[j] = conv(Q, X, j); X2[j] = conv(X, X, j)
        X3[j] = conv(X2, X, j); QX2[j] = conv(Q, X2, j)

    def Fj(j):
        # j-th coefficient of F(Q, X), products must be filled to order j
        Fq = 2*a2*QQ[j] + 2*(c2*QX2[j] + c1*QX[j] + (c0*Q[j]))
        Ft = 3*a2*QX[j] + a1*(r - 1)*Q[j] - (X3[j] + (r + 1)*X2[j] + r*X[j])
        return Fq, Ft
    # fill order 0 and 1
    update(0)
    update(1)
    for j in range(2, NT + 1):
        Q[j] = X[j] = mp.mpf(0)
        update(j)
        n1, n2 = Fj(j)                                    # = [N]_j  (a_j = 0)
        # solve (j mu - J) a_j = n
        m11, m12, m21, m22 = j*mu - J[0, 0], -J[0, 1], -J[1, 0], j*mu - J[1, 1]
        dt = m11*m22 - m12*m21
        x1 = (m22*n1 - m12*n2)/dt; x2 = (-m21*n1 + m11*n2)/dt
        Q[j], X[j] = x1, x2
        A[0][j], A[1][j] = x1, x2
        update(j)
    return dict(xeq=xeq, mu=mu, lf=lf, J=J, A=A, W=W, Z=Z)


def series_pt(r, NT, norm='max'):
    """stable curve of P_0 in the (p,T)-chart (sigma time): mu = -2 alpha^2. y = (p, T - T*) = sum a_j s^j"""
    a = _al(); a2 = a*a
    c2, c1, c0 = cpoly(r)
    Ts = -(r - 1)/(3*a)
    xeq = (mp.mpf(0), Ts)
    J = lin_J(Fpt, xeq, r)
    mu = -2*a2
    v = [mp.mpf(1), J[1, 0]/(mu - J[1, 1])]       # (J - mu) v = 0, J12 = 0
    nv = max(abs(v[0]), abs(v[1])) if norm == 'max' else mp.sqrt(v[0]**2 + v[1]**2)
    v = [v[0]/nv, v[1]/nv]
    P = [mp.mpf(0)]*(NT + 1); X = [mp.mpf(0)]*(NT + 1)
    P[0], X[0] = xeq
    P[1], X[1] = v
    A = [[mp.mpf(0)]*(NT + 1) for _ in range(2)]
    A[0][1], A[1][1] = v
    PP = [mp.mpf(0)]*(NT + 1); PX = [mp.mpf(0)]*(NT + 1); PX2 = [mp.mpf(0)]*(NT + 1)
    X2 = [mp.mpf(0)]*(NT + 1); PXX = [mp.mpf(0)]*(NT + 1); PX3 = [mp.mpf(0)]*(NT + 1)
    X3 = [mp.mpf(0)]*(NT + 1)
    PPX = [mp.mpf(0)]*(NT + 1); PPX2 = [mp.mpf(0)]*(NT + 1)

    def conv(P1, P2, j):
        return mp.fsum(P1[i]*P2[j - i] for i in range(j + 1))

    def update(j):
        PP[j] = conv(P, P, j); PX[j] = conv(P, X, j); X2[j] = conv(X, X, j)
        X3[j] = conv(X2, X, j); PX2[j] = conv(P, X2, j); PPX[j] = conv(PP, X, j)
        PPX2[j] = conv(PP, X2, j)

    # F_p = -2 a^2 p - 2 (c2 T^2 + c1 T + c0) p^2 = -2a^2 p - 2 c2 PPX2 - 2 c1 PPX - 2 c0 PP
    # F_T = 3a^2 T + a(r-1) - p T (T+1)(T+r) = ... - (PX3 + (r+1) PX2 + r PX)
    def update_b(j):
        PX3[j] = conv(P, X3, j)

    update(0); update_b(0); update(1); update_b(1)

    def Fj(j):
        Fp = -2*a2*P[j] - 2*(c2*PPX2[j] + c1*PPX[j] + c0*PP[j])
        Ft = 3*a2*X[j] + (a*(r - 1) if j == 0 else 0) - (PX3[j] + (r + 1)*PX2[j] + r*PX[j])
        return Fp, Ft
    for j in range(2, NT + 1):
        P[j] = X[j] = mp.mpf(0)
        update(j); update_b(j)
        n1, n2 = Fj(j)
        m11, m12, m21, m22 = j*mu - J[0, 0], -J[0, 1], -J[1, 0], j*mu - J[1, 1]
        dt = m11*m22 - m12*m21
        x1 = (m22*n1 - m12*n2)/dt; x2 = (-m21*n1 + m11*n2)/dt
        P[j], X[j] = x1, x2
        A[0][j], A[1][j] = x1, x2
        update(j); update_b(j)
    return dict(xeq=xeq, mu=mu, J=J, A=A)


def peval(A, u, n=None):
    n = len(A[0]) - 1 if n is None else n
    return [mp.polyval(A[i][:n + 1][::-1], u) for i in range(2)]


def dpeval(A, u, n=None):
    n = len(A[0]) - 1 if n is None else n
    return [mp.polyval([j*A[i][j] for j in range(1, n + 1)][::-1], u) for i in range(2)]
