# not a root: every step of dirs, read, controls and forecast on tiny grids, to find coding errors only
import sys
sys.path.insert(0,'/Users/nathan/Source/choptuik-sa-i1023/solver/rt')
import numpy as np, flint
import rt_ladder as R
flint.ctx.prec=R.PREC
st='in/I1023-mac/grids/states/U0_101.npz'
for N in (21,25):
    try: R.newton_root(st,f'smoke/r{N}.npz',N=N,it_max=1)
    except Exception as e: print('ERR',repr(e)); raise
    R.run_dirs(f'smoke/r{N}.npz',f'smoke/d{N}',8,2)
s=[R.load_dirs(f'smoke/d{N}') for N in (21,25)]
r=R.read(s,second='smoke/r25.npz'); print(R.controls(s[0]))
R.forecast(s[1],31)
