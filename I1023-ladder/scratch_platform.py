# the Mac's 32 x 101 root and x_i against the cloud's
import sys; sys.path.insert(0,'/Users/nathan/Source/choptuik-sa-i1023/solver/rt')
import numpy as np, flint, rt_ladder as R, rt_mpsolve as mps
flint.ctx.prec=R.PREC
a=R.unpack_arb(np.load('roots/101.npz')['z']); b=R.unpack_arb(np.load('cloud/roots/101x86.npz')['z'])
print(f"root: max|z - z'| / max|z| {mps.amax(a-b)/mps.amax(a):.2e}")
for i in range(5):
    x=R.unpack_arb(np.load(f'dirs/101/rough{i}.npz')['x']); y=R.unpack_arb(np.load(f'cloud/dirs/101x86/rough{i}.npz')['x'])
    print(f"rough {i}: max|x| {mps.amax(x):.5e} {mps.amax(y):.5e}, max|x - y| / max|x| {mps.amax(x-y)/mps.amax(x):.2e}")
