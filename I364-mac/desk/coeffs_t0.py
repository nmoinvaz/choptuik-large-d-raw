"""Desk evaluation for proof/B3_scope.md (#364): t = 0 coefficients that set the scale of B5(1)'s fast-row loop and of
lemma L's transport generator, at Theorem A(1)'s zero and at Theorem A(3)'s centre p^. Numerical evidence only
(double precision), not a certificate. Formulas from proof/B5_inner.md Lemma 2 (G0 at C = 1, Phi = 0, P = 2F) and
proof/B_chain.md section 2.1 (G = [F^2 .] - (3/2 + s), s = i mu w).
  B[mu][nu] = d(t G0_mu)/dP_nu at t = 0 = ([E0 dP] + [[P dP] P] - D2 D dP)_mu / 2, E0 = [PP]/2, D = 1 + s, D2 = 2 + s
  eta0[mu]  = |1 + 2 s_mu|, the -(2 Om + I) part of B8's transport eta~ (b8m_atoms.py)
"""
import numpy as np

W_INF = 2 * np.pi / 1.64389375
CASES = {
    1: dict(A=2.5421480476, wf=0.776994013609, B=[]),                              # proof/A_certify.md, PROOF.md 4
    3: dict(A=2.72647588563088004, wf=1.01560309485773330,                          # proof/A_M.md 6.2, p^
            B=[(3, 0.144419478470076894, 0.0110874258881167086)]),
}


def run(M, A, wf, B):
    odd = [m for m in range(-M, M + 1, 2)]
    even = [k for k in range(-(M + 1), M + 2, 2)]
    F = {m: 0j for m in odd}
    F[1], F[-1] = -0.5j * A, 0.5j * A                                                   # F_{+-1} = -+ i A/2
    for nu, Bn, Cn in B:
        F[nu], F[-nu] = -0.5j * Bn + 0.5 * Cn, 0.5j * Bn + 0.5 * Cn                   # F_{+-nu} = -+ i B/2 + C/2
    P = {m: 2 * F[m] for m in odd}
    w = wf * W_INF

    def prod(f, g, keep):
        out = {k: 0j for k in keep}
        for i, a in f.items():
            for j, b in g.items():
                if i + j in out:
                    out[i + j] += a * b
        return out

    E0 = {k: v / 2 for k, v in prod(P, P, even).items()}
    F2 = prod(F, F, even)
    n = len(odd)
    Bm = np.zeros((n, n), complex)
    G = np.zeros((n, n), complex)
    for c, nu in enumerate(odd):
        dP = {m: (1.0 if m == nu else 0.0) for m in odd}
        t1 = prod(E0, dP, odd)
        t2 = prod(prod(P, dP, even), P, odd)
        for r, mu in enumerate(odd):
            s = 1j * mu * w
            Bm[r, c] = (t1[mu] + t2[mu] - (2 + s) * (1 + s) * dP[mu]) / 2
        Fd = prod(F2, dP, odd)
        for r, mu in enumerate(odd):
            G[r, c] = Fd[mu] - (1.5 + 1j * mu * w) * dP[mu]
    absB = np.abs(Bm)
    perron = max(abs(np.linalg.eigvals(absB)))
    lam = np.linalg.eigvals(G)
    print(f"M = {M}: omega = {w:.6f}, <F^2> = {F2[0].real:.6f}")
    print("  |d(t G0)/dP| at t = 0 (rows, cols mu = " + ", ".join(map(str, odd)) + "):")
    for r in range(n):
        print("    " + "  ".join(f"{absB[r, c]:8.3f}" for c in range(n)))
    print(f"  largest entry {absB.max():.3f}; Perron root of |B| {perron:.3f}; largest row sum {absB.sum(1).max():.3f}")
    print("  eigenvalues of G = [F^2 .] - (3/2 + i mu w): " + ", ".join(f"{z.real:+.5f}{z.imag:+.5f}i" for z in sorted(lam, key=lambda z: z.imag)))
    print(f"  max Re lambda (mu_+) {max(lam.real):.5f}, min Re lambda {min(lam.real):.5f}, delta = max |Re(l_i - l_j)| {max(lam.real) - min(lam.real):.2e}")
    print("  |1 + 2 s_mu| per harmonic (mu > 0): " + ", ".join(f"mu {m}: {abs(1 + 2j * m * w):.3f}" for m in odd if m > 0))
    print("  |3 + 2 s_mu| per harmonic (mu > 0): " + ", ".join(f"mu {m}: {abs(3 + 2j * m * w):.3f}" for m in odd if m > 0))
    return absB.max(), perron, max(abs(1 + 2j * m * w) for m in odd), max(abs(3 + 2j * m * w) for m in odd), max(lam.real)


r1 = run(1, **CASES[1])
r3 = run(3, **CASES[3])
print(f"ratios M = 3 / M = 1: largest entry {r3[0] / r1[0]:.3f}, Perron root {r3[1] / r1[1]:.3f}, max |1 + 2 s| {r3[2] / r1[2]:.3f}, max |3 + 2 s| {r3[3] / r1[3]:.3f}")
