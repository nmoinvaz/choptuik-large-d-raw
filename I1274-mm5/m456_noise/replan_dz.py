# read-only: how far the R5 replan moved each block of the state (gain of J^-1 on a 3e-19 equation change)
import numpy as np, glob, sys
M=320; K=22
def blocks():
    out=[("p1",0,1),("c0",M,0)]
    for i in range(K):
        for j,(f,par) in enumerate((("p",1),("m",1),("a",0),("c",0))):
            out.append((f"n{i}.{f}",2*M+4*M*i+j*M,par))
    out+= [("m_h",2*M+4*M*K,1),("a_h",3*M+4*M*K,0)]
    return out
for a,b,lab in (("W66","W66_r5","W66 kept -> W66r (own-plan |F| 2.9e-19)"),("W65","W65_r5","W65 kept -> W65r (8.6e-20)")):
    pa=[p for p in glob.glob(a+"/nh*_M320.npz") if "ckpt" not in p and "wc_" not in p]
    pb=glob.glob(b+"/nh*_M320.npz")
    assert len(pa)==1 and len(pb)==1,(pa,pb)
    za=np.load(pa[0],allow_pickle=True); zb=np.load(pb[0],allow_pickle=True)
    va=za['zh']+za['zl']; vb=zb['zh']+zb['zl']
    d=vb-va
    print(lab, "len",len(va),"|dDelta|",abs(d[-1]),"max|dz| (all but Delta)",np.abs(d[:-1]).max())
    th=np.pi*np.arange(M)/M
    worst=[]
    for name,s0,par in blocks():
        x=d[s0:s0+M]
        ks=np.arange(par,M,2)
        c=np.exp(-1j*np.outer(ks,th))@x*(2/M)
        worst.append((np.abs(x).max(),name,ks[np.argmax(np.abs(c))],np.abs(c).max()))
    worst.sort(reverse=True)
    print("   largest block changes (max|dz| grid, block, k of the largest harmonic change, its size):")
    for w in worst[:5]: print(f"     {w[0]:.2e} {w[1]} k{w[2]} {w[3]:.2e}")
    print("   smallest:",f"{worst[-1][0]:.2e} {worst[-1][1]}")
