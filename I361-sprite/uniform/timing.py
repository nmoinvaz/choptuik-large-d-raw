import sys, time
sys.path.insert(0, '.')
import route3_super as R
N, prec, nmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
M = R.Model(N, prec)
t0 = time.time()
for nu in range(3, nmax+1, 2):
    M.add_order(nu)
    if nu % 10 == 1:
        print(nu, round(time.time()-t0,1), float(M.cerr[nu].upper()) if hasattr(M.cerr[nu],'upper') else M.cerr[nu], flush=True)
