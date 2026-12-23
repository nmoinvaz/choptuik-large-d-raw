import sys, random
sys.path.insert(0,'/home/sprite/w364w/solver/proof'); sys.argv=[sys.argv[0]]
import j1_h2_second as J
import mpmath as mp
from flint import acb, ctx
ctx.prec=320
rnd=random.Random(3)
def rc(s): return acb(rnd.uniform(-s,s), rnd.uniform(-s,s))
Mo=J.Model(acb("3.88"))
z=acb("0.004","0.003")
tau=acb("0.003","-0.004")*acb("0.1")
P=J.zeros(4,1); Phit=J.zeros(4,1); Cc=J.zeros(5,1); vt=J.zeros(5,1)
for i in range(4): P[i,0]=rc(.3); Phit[i,0]=rc(.5)
for i in range(5): Cc[i,0]=rc(.02)+(1 if J.EVEN[i]==0 else 0); vt[i,0]=rc(.1)
st=dict(zb=z,P=P,Phit=Phit,Cc=Cc,vt=vt)
g,zXi=J.g_exact(Mo,st,tau)
Phi=J.zeros(4,1)
for i in range(4): Phi[i,0]=z*Phit[i,0]
eps=tau*z
Pz,Phiz,Cz,Xi,Q=J.field_exact(Mo,z,J.AD(J.zeros(1,1)+eps),J.AD(P),J.AD(Phi),J.AD(Cc),J.AD(vt))
print("g vs z*Phi'  max abs diff", max(float(abs(g.v[i,0]-z*Phiz.v[i,0])) for i in range(4)), "size", max(float(abs(g.v[i,0])) for i in range(4)))
print("zXi vs z*Xi", max(float(abs(zXi.v[i,0]-z*Xi.v[i,0])) for i in range(5)))
