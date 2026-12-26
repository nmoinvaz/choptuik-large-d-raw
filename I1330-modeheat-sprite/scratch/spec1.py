import sys, numpy as np
sys.argv=[sys.argv[0]]
sys.path.insert(0,'/home/sprite/wmodeheat/solver/inner_conv')
import mode_tensor as mt
bg = mt.Bg('/home/sprite/outmodeheat/states/first_inf.npz'); print(bg.J, bg.M, bg.w, bg.rho)
for par in ('odd','even'):
  for J,M in ((46,17),(38,13)):
    op = mt.Op(bg,0,J,M,par); ev,vec = mt.spectrum(op); c = mt.centre(op,vec)
    k = [i for i in np.argsort(-ev.real) if abs(c[i])<0.6 and ev[i].real>-3 and abs(ev[i].imag)<bg.w*1.01]
    print(par,J,M,op.N)
    for i in k: print('  %+.8f %+.8f  c=%+.2f'%(ev[i].real,ev[i].imag,c[i]))
