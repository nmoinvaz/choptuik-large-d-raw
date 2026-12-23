import mpmath as mp
mp.mp.dps=30
w=2*mp.pi/mp.mpf('1.64389375')
def ab(k):
    s=1j*k*w
    return (1+s)/2,(2+s)/2
def a(k,j):
    al,be=ab(k); return (j+al)*(j+be)/(j+1)
def psi(nu,j):
    # my closed form: B~ / a^nu_j  (q-part of zeta per unit q_nu), from the i=1 terms with u=q
    z=1j*w*(nu-1)
    c=(2*j+2+1j*nu*w)/(4*(j+1))
    ratio=c*(2*j-1+1j*w)/a(1,j-1)
    B=(a(1,j)-a(nu,j))+z/2+(z/2)*ratio
    return B/a(nu,j)
def psi_closed(nu,j):
    al,be=ab(nu)
    n=(nu-1)*w*(2*w+1j)/2*j+(nu-1)*w**2*(1+1j*(nu+1)*w)/4
    return n/((2*j+1j*w)*(j+al)*(j+be))
for nu in (3,5,21,99,301):
    j0=max(2*nu,10)
    m=max(abs(psi(nu,j))*j*j for j in range(j0,j0+4000,1))
    d=max(abs(psi(nu,j)-psi_closed(nu,j)) for j in range(j0,j0+50))
    print(nu,mp.nstr(m,6),mp.nstr(m/nu,6),mp.nstr(d,3))
