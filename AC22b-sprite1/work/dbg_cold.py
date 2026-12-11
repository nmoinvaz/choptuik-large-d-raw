import sys, time
sys.path.insert(0,'/home/sprite/wac22b/solver/harmony/brownian')
import flint
from flint import arb, acb
import sp_bvp2 as B
import sweep_path as SP
import sweep_circle as SC
prec=int(sys.argv[1]); flint.ctx.prec=prec; N=int(sys.argv[3])
D=acb(arb(sys.argv[2])); zc=2*D/(D-2)
P,X,xm=SP.make_problem(D,prec,N,0.5,1.0,prec*0.30103,1,zc)
cnt=[0]
oF=P.F
def F(z,A,al):
    cnt[0]+=1
    return oF(z,A,al)
P.F=F
tol=arb(2)**(-prec+20)
t=time.time()
z0=4+(arb(41)/2-6*arb(2).log())/D; al0=2+1/(2*D)+arb(11)/(16*D*D)
hh=arb(2)**(-prec//2)
A1=P.A_guess(z0,al0); So1,_=P.out(z0,al0)
for it in range(60):
    Si,_=P.inn(A1,al0); Sj,_=P.inn(A1+hh,al0)
    dA=-(So1-Si)/(-(Sj-Si)/hh)
    if abs(dA)>abs(A1)/5: dA=dA*abs(A1)/5/abs(dA)
    A1=B.mid(A1+dA)
    if abs(dA)<arb(2)**(-prec//2): break
print('1-D Newton its',it,'A1',A1.real.str(15),'S mismatch',abs(So1-Si).str(3),'%.1fs'%(time.time()-t),flush=True)
# trace alpha_of_z_c
import types
h=arb(2)**(-prec//2)
u,v=acb(A1),acb(al0)
z=z0
f1,f2=P.F(z,u,v); nf=abs(f1)+abs(f2)
print('F0',nf.str(3),flush=True)
for it in range(40):
    a1,a2=P.F(z,u+h,v); b1,b2=P.F(z,u,v+h)
    J11,J21=(a1-f1)/h,(a2-f2)/h; J12,J22=(b1-f1)/h,(b2-f2)/h
    det=J11*J22-J12*J21
    du=-(J22*f1-J12*f2)/det; dv=-(-J21*f1+J11*f2)/det
    cap=max(float((abs(du)/abs(u)/arb('0.2')).mid()),float((abs(dv)/arb('0.05')).mid()),1.0)
    lam=arb(1)/cap
    for k in range(12):
        un,vn=B.mid(u+lam*du),B.mid(v+lam*dv)
        g1,g2=P.F(z,un,vn); ng=abs(g1)+abs(g2)
        if ng<nf or ng<tol: break
        lam=lam/2
    u,v,f1,f2,nf=un,vn,g1,g2,ng
    print('it',it,'Fcalls',cnt[0],'lam',lam.str(3),'|F|',nf.str(3),'alpha',v.real.str(18),'A',u.real.str(10),'%.0fs'%(time.time()-t),flush=True)
    if lam*(abs(du)+abs(dv))<tol: break
