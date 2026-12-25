import sys, numpy as np
sys.path.insert(0,'solver/rt'); import rt_shoot as rs
def cone(path):
    h,z=rs.read(path,W=True); z=z.sum(axis=0); M=h["M"]; K=len(h["nodes"])
    eps=h["eps"] if h["wvars"] else (h["D"]-3)**.5
    o=3*M+7*M*K; p,m=z[o:o+M],z[o+M:o+2*M]; mu=z[-1]
    k=np.fft.fftfreq(M,1.0/M); pt=np.fft.ifft(1j*k*np.fft.fft(p)).real   # p is 2pi-periodic in t, even
    n2=1+eps**2; s=p+m; d=p-m; hh=2*mu-s
    c=4*(mu*m-pt)+n2*d*d-s*s
    disc=eps**2*hh**2-c
    W=-eps*hh+np.sqrt(np.maximum(disc,0))
    return eps,c,disc,W,hh
for f in sys.argv[1:]:
    eps,c,disc,W,hh=cone(f)
    print(f.split('/')[-1],f"eps {eps:.4f} c in [{c.min():.4f},{c.max():.4f}] disc min {disc.min():.2e} W(1) in [{W.min():.4f},{W.max():.4f}] h in [{hh.min():.3f},{hh.max():.3f}]")
