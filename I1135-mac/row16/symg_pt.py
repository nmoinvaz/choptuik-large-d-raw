"""symG(ω, J) of Route3Cancel.lean at a few points (for the MustFail docstrings)."""
from mpmath import mp, mpc, mpf
mp.dps = 30
I = mpc(0, 1)
def A(w, lam, l):
    al = (1 + I*lam*w)/2; be = (2 + I*lam*w)/2
    return (l + al)*(l + be)/(l + 1) if l + 1 != 0 else mpc(0)
def inv(z): return 1/z if z != 0 else mpc(0)
def symG(w, J):
    J = mpc(J); w = mpf(w)
    c = (2*J + 2 + I*w)/(4*(J + 1))
    return (-(c*(mpf(1)/8*(-I*-I))*(2*J - 1 - I*w)*I)*inv(A(w,1,J)*A(w,-1,J-1))
            - (mpf(1)/8*(-I*-I)*I)*inv(A(w,1,J))
            - (c*(mpf(1)/16*(-I*-I*(A(w,1,0) + A(w,1,0))))*(2*J - 3 - I*w)*I)*inv(A(w,1,J)*A(w,-1,J-1)*A(w,-1,J-2))
            - (mpf(1)/16*(-I*-I*(A(w,1,0) + A(w,1,0)))*I)*inv(A(w,1,J)*A(w,-1,J-1))
            + (-(-I*-I*I))/(8*(J + 1))*inv(A(w,1,J)) + (-(-I*I*-I))/(8*(J + 1))*inv(A(w,1,J))
            + inv(8*I*w)*I*(A(w,-1,J)/A(w,1,J) - 1))
def phi(w, j):
    al = (1 + I*w)/2; be = (2 + I*w)/2
    return -I*w*(2*j + mpf(3)/2)/((j + al)*(j + be))
for J in range(5):
    g = symG(1, J); print(J, mp.nstr(g, 12), 'Q =', mp.nstr(g/phi(1, J), 12))
print('j^2 G at 10^6:', mp.nstr(mpf(10)**12*symG(1, 10**6), 10), 'limit', mp.nstr(I*(7 - 1 + 5*I)/16, 10))
