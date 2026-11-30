"""#1133: sympy cross-check of the formulas stated in lean/DSS/FactoredBand1.lean, sharing no code with Lean.

  1. split map, with Lean's natural-number subtraction (N + j - i - 1 floored at 0): the coefficients of
     E_N A_1 = ((1 + a) t/(1 - t))^N sum_i b_i t^i are 0 below N and (1 + a)^N sum_(i<=j) b_i C(N + j - i - 1, j - i)
     at N + j, for N = 0..7, j = 0..N + 2 (derive_band1.py check 4 tries N = 2..7, j < N)
  2. the inverse b_j = (1 + a)^-N sum_(l<=j) (-1)^l C(N, l) y_(N+j-l) on the same range
  3. the log-derivative N/(t (1 - t)) for symbolic real N
  4. the numbers quoted in the controls' docstrings, at their rational points
Exit 1 on any FAIL. --mutate=pow|binom|sign|lam breaks one formula; each must make a check fail."""
import sys
import sympy as sp

MUT = next((x.split("=")[1] for x in sys.argv[1:] if x.startswith("--mutate=")), None)
a, t = sp.symbols("a t")
Nr = sp.Symbol("N", positive=True)
fails = 0


def report(name, ok):
    global fails
    print(("PASS" if ok else "FAIL"), name)
    fails += 0 if ok else 1


def nsub(x):
    return max(x, 0)


def splitY(N, b, j):
    pw = N - 1 if MUT == "pow" else N
    sh = 0 if MUT == "binom" else 1
    return (1 + a) ** pw * sum(b[i] * sp.binomial(nsub(N + j - i - sh), j - i) for i in range(j + 1))


def splitB(N, z, j):
    sg = (lambda l: 1) if MUT == "sign" else (lambda l: (-1) ** l)
    return sum(sg(l) * sp.binomial(N, l) * z[j - l] for l in range(j + 1)) / (1 + a) ** N


ok1 = ok2 = True
for N in range(8):
    J = N + 3
    b = sp.symbols("b0:%d" % J)
    ser = sp.series(((1 + a) * t / (1 - t)) ** N * sum(bi * t**i for i, bi in enumerate(b)), t, 0, N + J).removeO()
    y = [sp.expand(ser.coeff(t, k)) for k in range(N + J)]
    ok1 = ok1 and all(y[k] == 0 for k in range(N))
    ok1 = ok1 and all(sp.simplify(y[N + j] - splitY(N, b, j)) == 0 for j in range(J))
    z = y[N:]
    ok2 = ok2 and all(sp.simplify(splitB(N, z, j) - b[j]) == 0 for j in range(J))
report("1 split map, N = 0..7, j = 0..N+2, natural-number subtraction", ok1)
report("2 inverse, N = 0..7, j = 0..N+2", ok2)

EN = ((1 + a) * t / (1 - t)) ** Nr
lam = Nr / t if MUT == "lam" else Nr / (t * (1 - t))
report("3 d ln E_N/dt = N/(t (1 - t)), real N", sp.simplify(sp.diff(EN, t) / EN - lam) == 0)

h = sp.Rational(1, 2)
E1 = (lambda s: s / (1 - s))  # E_N at a = 0, N = 1
dE1 = sp.diff(E1(t), t).subs(t, h)
c = [
    ("hasDerivAt_EN_control: E_N' = 4, E_N N/t = 2", dE1 == 4 and E1(h) * 1 / h == 2),
    ("conj_EN_control: L[E_N] = 4, E_N * N/t = 2", dE1 == 4 and E1(h) * (0 + 1 / h) == 2),
    ("split_map_control_pow: y_1 = 2 at a = 1, N = 1, b = 1, against 1",
     sp.series(2 * t / (1 - t) * (1 / (1 - t)), t, 0, 2).removeO().coeff(t, 1) == 2),
]
y1 = sp.series(t / (1 - t) / (1 - t), t, 0, 4).removeO()  # a = 0, N = 1, b = 1: E_N A_1 = t/(1 - t)^2
c.append(("split_map_control_binom: y_2 = 2 at a = 0, N = 1, b = 1, j = 1; C(N+j-i, j-i) gives 3",
          y1.coeff(t, 2) == 2 and sum(sp.binomial(1 + 1 - i, 1 - i) for i in range(2)) == 3))
c.append(("split_inv_control_sign: without (-1)^l, b_1 = y_2 + y_1 = 3, not 1",
          y1.coeff(t, 2) + y1.coeff(t, 1) == 3))
for name, ok in c:
    report("4 " + name, bool(ok))
print("fails", fails)
sys.exit(1 if fails else 0)
