import sys, math
sys.path.insert(0,'.')
import route3_super as R
from flint import arb
M=R.make_arb(30)
for nu in range(3,100,2): M.add_order(nu)
xN=float(M.X[99][0].upper().log().mid().str(15,radius=False))   # ln x_99 (natural log)
u=[max(float((M.X[m][l]/(M.X[m][0]*arb(m)**(2*l))).upper().str(17,radius=False)) for m in range(61,100,2))*1.02 for l in range(26)]
w=R.W
lt=[0.0]
for j in range(0,6000):
    lt.append(lt[-1]+0.5*math.log(((j+.5)**2+w*w/4)*((j+1)**2+w*w/4))-math.log(j+1))
import json
json.dump(dict(xN=xN,u=u,lt=lt),open('/home/sprite/out361n/level_data.json','w'))
print(xN/math.log(10), u[:3], u[25])
