import sys, math, numpy as np
sys.argv=["x","--P=512"]; sys.path.insert(0,"/home/sprite/wballrev/solver/inner_conv")
import review_mode_tail as r
rho, om, Yc, MF = r.load_centre("/home/sprite/in361b/centre_36_m131.json")
Yv=np.zeros((131,r.P),complex); Yv[:131]=r.to_grid(Yc,MF).T
Fx=r.series_fields(Yv.T.copy(),rho,om,MF)
for J in (40,80):
    nb=J+1; nus,Lam=r.head_system(Fx,rho,om,nb,60); D=r.diagD(nb)
    M0=r.monodromy(Lam,nus,D,om,64,K=26)
    for eps in (1e-6,):
        M1=r.monodromy(Lam,nus,D,om*(1+eps),64,K=26)
        dM=(M1-M0)/(om*eps)      # d M / d omega
        # bounds: |Abar| <= sum_nu |C_nu| + max D ; e^I0J from the log norm
        Abar=sum(np.linalg.norm(L,2) for L in Lam)+D.max()
        print(f"J={J}: |dM/domega| = {np.linalg.norm(dM,2):.4e}; |M| {np.linalg.norm(M0,2):.1f}; |Abar| bound {Abar:.1f}; pi |Abar| e^I0J/omega^2 (I0J=8.725) = {math.pi*Abar*math.exp(8.725)/om**2:.3e}")
