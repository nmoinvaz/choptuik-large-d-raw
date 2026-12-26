import sys, numpy as np
name=sys.argv[1]; J=int(sys.argv[2]); M=int(sys.argv[3]); q=float(sys.argv[4]); sys.argv=['x']
sys.path.insert(0,'/home/sprite/wmodeheat/solver/inner_conv')
import mode_zeros as mz
bg=mz.DBg(f'/home/sprite/outmodeheat/states/{name}_inf.npz',q=q); w=bg.w; print(name,J,M,'omega',w)
for JJ,MM in ((J,M),(J-8,M),(J,M-4)):
    m=mz.Modes(bg,JJ,MM); print(JJ,MM)
    for i in np.argsort(-m.ev.real):
        z=m.ev[i]
        if z.real>1.0 and -1e-3<z.imag<w*1.001: print('   %+.5f %+.5f  Im/w %.4f'%(z.real,z.imag,z.imag/w))
