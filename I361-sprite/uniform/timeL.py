import sys, time
sys.path.insert(0,'.')
import route3_super as R
L0=int(sys.argv[1]); nmax=int(sys.argv[2])
t0=time.time()
M=R.make_arb(L0)
print('N',M.N,'L0',M.L0)
for nu in range(3,nmax+1,2):
    M.add_order(nu)
    if nu%10==1 or nu==nmax: print(nu, round(time.time()-t0,1), M.X[nu][0].upper().str(5,radius=False), flush=True)
