# experiment: does a planted ball with delta ~ 0.01-0.3 tell a dropped eps (X_0 = I) from the clean enclosure?
import sys, random
sys.path.insert(0, sys.argv[1])  # solver/proof of the code worktree
import lemma6_jump_M as L
from fractions import Fraction
from flint import acb_mat, acb, arb, ctx, fmpq, fmpq_mat
ctx.prec = 320
rng = random.Random(413)
n, S = 13, 2 ** 10
def entry():
    return Fraction(rng.randint(-S, S), S), Fraction(rng.randint(-S, S), S)
A = [[entry() for _ in range(n)] for _ in range(n)]
for i in range(6):
    A[i] = [(16 * a, 16 * b) for a, b in A[i]]
A[n - 1] = [(a + Fraction(rng.randint(-S, S), S * S), b + Fraction(rng.randint(-S, S), S * S)) for a, b in A[n - 2]]
def exact_inv(P):
    q = lambda x: fmpq(x.numerator, x.denominator)
    big = [[None] * (2 * n) for _ in range(2 * n)]
    for i in range(n):
        for j in range(n):
            a, b = P[i][j]
            big[i][j], big[i][n + j], big[n + i][j], big[n + i][n + j] = q(a), q(-b), q(b), q(a)
    W = fmpq_mat(2 * n, 2 * n, [x for row in big for x in row]).inv()
    fr = lambda x: Fraction(int(x.p), int(x.q))
    return [[(fr(W[i, j]), fr(W[n + i, j])) for j in range(n)] for i in range(n)]
def noeps(G, steps):
    n = G.nrows()
    eye = acb_mat([[1 if i == j else 0 for j in range(n)] for i in range(n)])
    R = G.mid().solve(eye, algorithm="approx").mid()
    E = eye - R * G
    X = eye
    for _ in range(steps):
        X = eye + E * X
    return X * R
for e in (34, 30, 28, 27, 26, 20, 18, 17, 16):
    r = Fraction(1, 1 << e)
    G = acb_mat([[acb(arb(a.numerator) / a.denominator + arb(0, arb((1, -e))), arb(b.numerator) / b.denominator + arb(0, arb((1, -e)))) for a, b in row] for row in A])
    X, d = L.inv_precond(G)
    if X is None:
        print(e, "delta", float(d), "not < 1"); continue
    Y = noeps(G, 3)
    cnt = [0, 0]
    for k in range(40):
        V = [[(a + rng.choice((-1, 1)) * r, b + rng.choice((-1, 1)) * r) for a, b in row] for row in A]
        Q = exact_inv(V)
        cnt[0] += all(L.contains_exact(X[i, j], *Q[i][j]) for i in range(n) for j in range(n))
        cnt[1] += all(L.contains_exact(Y[i, j], *Q[i][j]) for i in range(n) for j in range(n))
    print(f"2^-{e}: delta {float(d):.3e}, rad {L.max_rad(X):.3e}, noeps rad {L.max_rad(Y):.3e}; vertices inside: clean {cnt[0]}/40, noeps {cnt[1]}/40")
