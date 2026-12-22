# planted only: lambda from det [B(lambda) | y] = 0 with order + 2 of the c_m, in high precision
import mpmath as mp, sys
mp.mp.dps=60
mu=mp.mpf('0.129106'); lam4=mp.mpf('21.1275')
def series(l,b,m,R=90):
    out=[]
    for v in m:
        t=mp.gammaprod([v-l],[v+l+1]); s=t
        for r in range(R):   # term r -> r+1: b/(r+1) * (2L+2)(2L+1)/2 / ((L+1)^2 - v^2), L = l + r
            L=l+r; t*=mp.mpf(b)/(r+1)*(2*L+2)*(2*L+1)/2/((L+1)**2-v*v); s+=t
        out.append(s)
    return out
def lam(y,m,order,start):
    n=order+2; idx=[round(i*(len(m)-1)/(n-1)) for i in range(n)]
    f=lambda l: mp.det(mp.matrix([[mp.gammaprod([m[i]-l-r],[m[i]+l+r+1])*mp.mpf(m[i])**(2*(l+r)+1) for r in range(order+1)]+[y[i]*mp.mpf(m[i])**(2*l+1)*1] for i in idx]))
    return mp.findroot(f,(start,start+mp.mpc(.1,.1),start+mp.mpc(.1,-.1)),solver='muller',tol=1e-60,verify=False,maxsteps=60)
if __name__=='__main__':
    for k in (.5,2.5):
        for b in (5,20):
            l=mp.mpc(lam4,-k/mu)
            for m in (list(range(75,106)),list(range(80,121))):
                y=series(l,b,m); st=l; row=[]
                for o in range(9):
                    x=lam(y,m,o,mp.mpc(20,-k/mu)); row.append(f'{float(x.real):.3f}{float(x.imag):+.3f}')
                print(k,b,m[0],m[-1],f'true {float(l.real):.3f}{float(l.imag):+.3f}:',' '.join(row),flush=True)
