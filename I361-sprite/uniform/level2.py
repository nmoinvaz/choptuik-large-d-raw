import json, math
d=json.load(open('/home/sprite/out361n/level_data.json'))
xN=d['xN']; u=d['u']; lt=d['lt']; w=3.82213589362426
def lvl(nu,L0,mu,q,P=2,N0=99):
    # ln [T_nu(L0)/t_L0]
    lu=math.log(u[25])
    for i in range(25,L0): lu+=math.log(mu*w*w/(4*(i+1)))
    if L0<=25: lu=math.log(u[L0])
    return xN+(nu-N0)/2*math.log(q)+P*math.log(N0/nu)+lu+2*L0*math.log(nu)-lt[L0]
Kx={4.2:0.27017,5:0.2,6:1/6}
def best(nu,mu,q,K):
    b=-1e9; bl=0
    for L0 in range(26,min(5900,int(3.5*nu))):
        v=lvl(nu,L0,mu,q)-(math.log(Kx[K])+nu*math.log(K)-2*math.log(nu))
        if v>b: b,bl=v,L0
    return b/math.log(10),bl
for K in (4.2,5,6):
  print('K=',K,'  columns: mu, q ; entries: log10(level/bound) at best L0 (L0/nu)')
  for mu in (0.54,0.8,0.9,0.95,0.99):
    for q in (0.02,0.035):
      row=[]
      for nu in (101,151,251,301,501,1001,2001):
          b,bl=best(nu,mu,q,K)
          row.append(f"{b:7.1f}({bl/nu:.2f})")
      print(f" mu {mu} q {q}:", ' '.join(row))
