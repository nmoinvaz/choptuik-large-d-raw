import sys, numpy as np
sol=sys.argv[1]; J=int(sys.argv[2]); M=int(sys.argv[3]); sys.argv=[sys.argv[0]]
sys.path.insert(0,'/home/sprite/wmodeheat/solver/inner_conv')
import mode_tensor as mt
bg = mt.Bg(f'/home/sprite/outmodeheat/states/{sol}_inf.npz'); w=bg.w; print(sol,bg.J, bg.M, w, 'Delta',2*np.pi/w)
op = mt.Op(bg,0,J,M,'odd'); ev,vec = mt.spectrum(op); c = mt.centre(op,vec)
k = [i for i in np.argsort(-ev.real) if ev[i].real>-2.6 and abs(c[i])<1.5 and ev[i].imag>-1e-6 and ev[i].imag<w+1e-6]
print(J,M,op.N)
for i in k: print('  %+.8f %+.8f  c=%+.3f   Im/w=%.5f'%(ev[i].real,ev[i].imag,c[i],ev[i].imag/w))
