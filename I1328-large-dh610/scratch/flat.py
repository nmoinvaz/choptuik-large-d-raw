"""Flat-space loss of harmonic m of omega_4: centre value over the largest value on xi 0.5-0.9 of z^-nu J_nu(z)."""
import mpmath as mp
mp.mp.dps=60
MU={4:None}
def mu(D):  # Delta/(4 pi) from delta_all, good to 10%
    import csv
    best=min((abs(float(r['D'])-D),float(r['Delta'])) for r in csv.DictReader(open('/home/nathan/Source/choptuik-1328d/hp/data/delta_all.csv')) if r.get('Delta'))
    return best[1]/(4*mp.pi)
def loss(D,m,m_u):
    nu=mp.mpf(D-3)/2
    c=1/(2**nu*mp.gamma(nu+1))
    g=max(abs(mp.besselj(nu,z)/z**nu) for z in [m*mp.mpf(x)/100/m_u for x in range(50,91,2)])
    return float(mp.log10(c/g))
print('D mu  | log10 loss at half harmonic 7.5(M16) 11.5(M24) 15.5(M32) 23.5(M48) 31.5 (M64)| 5.5 10.5')
for D in (4,6,10,20,30,40,60,100,200,400,1000):
    u=mu(D)
    print(D,round(float(u),4),*(f'{loss(D,m,u):7.2f}' for m in (7.5,11.5,15.5,23.5,31.5,5.5,10.5)))
