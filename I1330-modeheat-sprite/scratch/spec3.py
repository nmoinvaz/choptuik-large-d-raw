import sys, numpy as np, pickle
sol=sys.argv[1]; sizes=[tuple(map(int,a.split(','))) for a in sys.argv[2:]]; sys.argv=[sys.argv[0]]
sys.path.insert(0,'/home/sprite/wmodeheat/solver/inner_conv')
import mode_zeros as mz, mode_tensor as mt
bg = (mz.DBg if "--direct" in sys.argv_ else mt.Bg)(f'/home/sprite/outmodeheat/states/{sol}_inf.npz'); w=bg.w
for J,M in sizes:
    m = mz.Modes(bg,J,M); print(J,M,m.op.N)
    for i in m.pick(-2.6): print('  %+.8f %+.8f  c=%+.2f'%(m.ev[i].real,m.ev[i].imag,m.c[i]))
