from fractions import Fraction as Fr
OM = Fr(9555341, 2500000); T1 = Fr(4260711, 1000000)
T2 = T1 * Fr(16801147, 5000000); T3 = T2 * Fr(18655071, 5000000)
def BHi(X):
    gam = 3 * (2 + T1) / 8
    cj = Fr(1, 2) + OM * X / 4
    I1 = 1 / (1 - X / 2); I2 = I1 / (1 - 3 * X / 2); I3 = I2 / (1 - 5 * X / 2); I4 = I3 / (1 - 7 * X / 2)
    A = (gam / 3 * T2 * (2 + OM * X) * I3 + gam / 4 * (2 + OM * X) * T3 * I4 + gam * (5 + OM) * T2 * X * X / (1 - 2 * X) * I3
         + gam * (3 + OM) * T1 * X / (1 - X) * I2 + gam * (1 + OM) * I1)
    B = gam / 3 * T2 * I2 + gam / 4 * T3 * I3 + gam * T2 * X / (1 - X) * I2 + gam * T1 * I1
    C = Fr(3, 8) * (2 * T1 * I1 + T2 * I2)
    return A * cj + B + C
for J in (800, 1600, 400):
    v = BHi(Fr(1, J)); print(J, float(v), v <= Fr(1103, 10))
