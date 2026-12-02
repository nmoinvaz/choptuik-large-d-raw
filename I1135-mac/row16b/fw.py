from fractions import Fraction as Fr
# rational upper bounds from Route3Tail: om, t1, t2, t3
om = Fr(9555341, 2500000)
t1 = Fr(4260711, 1000000)
t2 = t1 * Fr(16801147, 5000000)
t3 = t2 * Fr(18655071, 5000000)
def invk(x, k):
    p = Fr(1)
    for q in range(k + 1):
        p *= 1 - (Fr(q) - Fr(1, 2)) * x
    return 1 / p
def Bx(x, xd=None):
    # xd: value used in decreasing factors (0 for factor-wise sup); x in increasing ones
    if xd is None: xd = x
    gam = 3 * (2 + t1) / 8
    cj = (2 + 2 * x + om * x) / (4 * (1 + x))
    A = (gam / 3 * t2 * (2 - 5 * xd + om * x) * invk(x, 3) + gam / 4 * (2 + om * x) * (1 - 6 * xd) * t3 * invk(x, 4)
         + gam * (5 + om) * t2 * x * x / (1 - 2 * x) * invk(x, 3) + gam * (3 + om) * t1 * x / (1 - x) * invk(x, 2)
         + gam * (1 + om) * invk(x, 1)) * cj
    B = gam / 3 * t2 * invk(x, 2) + gam / 4 * t3 * (1 - 5 * xd) * invk(x, 3) + gam * t2 * x / (1 - x) * invk(x, 2) + gam * t1 * invk(x, 1)
    C = Fr(3, 8) / (1 + xd) * (2 * t1 * invk(x, 1) + (1 - 3 * xd) * t2 * invk(x, 2))
    return A + B + C
for J in (800, 1600, 200, 10):
    x = Fr(1, J)
    print(J, float(Bx(x)), float(Bx(x, 0)), float(Bx(0)))
def invk_lo(X, k):
    p = Fr(1)
    for q in range(1, k + 1):
        p *= 1 - (Fr(q) - Fr(1, 2)) * X
    return 1 / p
invk_save = invk
invk = lambda x, k: invk_lo(x, k)
for J in (800, 1600):
    print('lo', J, float(Bx(Fr(1, J), 0)), Bx(Fr(1, J), 0) <= Fr(1103, 10))
