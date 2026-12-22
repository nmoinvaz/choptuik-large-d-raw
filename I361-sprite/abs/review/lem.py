# G1 and G2 checked from the recursion's definitions, with none of route3_abs.py: a^m_l is read from the note's 10.9/10.10
from mpmath import mp, mpf, mpc, sqrt, pi
mp.dps=40
w=2*pi/mpf("1.6438937454"); print("omega",mp.nstr(w,12),"omega^2/4",mp.nstr(w*w/4,6))
# the pair alpha_m, beta_m: sum 3/2 + i m w, product from (3 i w m - w^2 m^2)/4 + c; c cancels in the difference
def num(l,m): return l*1j*w*(m-1)+(3j*w*(m-1)-w**2*(m**2-1))/4
worst=min(abs(num(l,m))/(l*w*(m-1)) for l in range(2,400) for m in range(3,60,2)); print("|num|/(l w (m-1)) min",mp.nstr(worst,8))
g=min((l+1)*(l+2)*mpf(l)/((l-1)*((l+1)**2+w*w/4)) for l in range(2,5000)); print("cubic ratio min",mp.nstr(g,8))
