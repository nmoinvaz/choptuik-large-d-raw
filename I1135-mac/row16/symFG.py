"""symF, symG as transcribed in Route3Cancel.lean; numerators over the five linear factors, x = 1/J forms."""
import sympy as sp
I = sp.I
w, J, x = sp.symbols('w J x')
def al(lam): return (1 + I*lam*w)/2
def be(lam): return (2 + I*lam*w)/2
def A(lam, l): return (l + al(lam))*(l + be(lam))/(l + 1)
symF = (-((2*J + 2 + I*w)/(4*(J + 1))*(sp.Rational(1, 8)*(-I*I + I*-I))*(2*J - 1 + I*w)*-I)/(A(1, J)*A(1, J - 1))
    + -(sp.Rational(1, 8)*(-I*I + I*-I)*-I)/A(1, J)
    + -((2*J + 2 + I*w)/(4*(J + 1))*(sp.Rational(1, 16)*(-I*I*(A(-1, 0) + A(1, 0)) + I*-I*(A(1, 0) + A(-1, 0))))*(2*J - 3 + I*w)*-I)
      / (A(1, J)*A(1, J - 1)*A(1, J - 2))
    + -(sp.Rational(1, 16)*(-I*I*(A(-1, 0) + A(1, 0)) + I*-I*(A(1, 0) + A(-1, 0)))*-I)/(A(1, J)*A(1, J - 1))
    + -(-I*-I*I)/(8*(J + 1))/A(1, J)
    + -(-I*I*-I)/(8*(J + 1))/A(1, J)
    + -(I*-I*-I)/(8*(J + 1))/A(1, J)
    + -(I*-I*-I)/(8*(J + 1))/A(1, J)
    + sp.Rational(1, 4)*-I*(1/(J + (1 + I*w)/2) + 1/(J + (2 + I*w)/2)))
symG = (-((2*J + 2 + I*w)/(4*(J + 1))*(sp.Rational(1, 8)*(-I*-I))*(2*J - 1 + -I*w)*I)/(A(1, J)*A(-1, J - 1))
    + -(sp.Rational(1, 8)*(-I*-I)*I)/A(1, J)
    + -((2*J + 2 + I*w)/(4*(J + 1))*(sp.Rational(1, 16)*(-I*-I*(A(1, 0) + A(1, 0))))*(2*J - 3 + -I*w)*I)
      / (A(1, J)*A(-1, J - 1)*A(-1, J - 2))
    + -(sp.Rational(1, 16)*(-I*-I*(A(1, 0) + A(1, 0)))*I)/(A(1, J)*A(-1, J - 1))
    + -(-I*-I*I)/(8*(J + 1))/A(1, J)
    + -(-I*I*-I)/(8*(J + 1))/A(1, J)
    + 1/(8*I*w)*I*(A(-1, J)/A(1, J) - 1))
DF = 2*(-2*I*J + w)*(-2*I*J + w - 2*I)*(-2*I*J + w - I)*(-2*I*J + w + I)*(-2*I*J + w + 2*I)
DG = 4*(2*I*J + w)*(-2*I*J + w - 2*I)*(-2*I*J + w - I)*(2*I*J + w - 2*I)*(2*I*J + w - I)
for name, S, D in (('F', symF, DF), ('G', symG, DG)):
    N = sp.cancel(sp.together(S*D))
    n, d = sp.fraction(N)
    assert sp.simplify(d - 1) == 0 or sp.Poly(d, J).degree() == 0, (name, d)
    N = sp.expand(n/d)
    P = sp.Poly(N, J)
    print(name, 'deg', P.degree())
    cs = P.all_coeffs()[::-1]
    for k, c in enumerate(cs):
        print(f'  J^{k}:', sp.factor(sp.expand(c)))
    # x-form: x^3 N(1/x), x^5 D(1/x)
    Nx = sp.expand(x**3*N.subs(J, 1/x))
    Dx = sp.expand(x**5*D.subs(J, 1/x))
    lim = sp.simplify(Nx.subs(x, 0)/Dx.subs(x, 0))
    print('  lim', sp.factor(lim))
    # check at random points
    import random
    for _ in range(3):
        wv = sp.Rational(random.randint(1, 50), 7); Jv = sp.Rational(random.randint(3, 90), 1)
        v1 = sp.N((S).subs({w: wv, J: Jv}), 30); v2 = sp.N((N/D).subs({w: wv, J: Jv}), 30)
        assert abs(v1 - v2) < 1e-25, (v1, v2)
    print('  numeric check ok')
