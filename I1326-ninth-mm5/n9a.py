import sys,numpy as np,glob,os
sys.path.insert(0,os.path.expanduser('~/Source/choptuik-1326n9/solver/inner_conv'))
from conv_v import ConvV
r=os.path.expanduser('~/Source/out-1326n9/raw/I1326-series-win2/states/')
for p in [r+f'bl74_{n}.npz' for n in range(3,8)]+[r+f'table/i{n}_D74_25_{j}.npz' for n,j in ((6,130),(7,130),(8,150))]+[r+f'table/i{n}_D74_17_{j}.npz' for n,j in ((6,130),(7,130),(8,150))]:
    z=np.load(p); s=ConvV(int(z['M']),int(z['J']),float(z['a']),float(z['e'])); x=z['x']; Y=s.unpack(x)[0][0,s.o[s.p]]
    h=s.report(x)
    print(os.path.basename(p),s.M,s.J,s.a,round(2+1/s.e,4),'R %.1e'%np.linalg.norm(s.res(x)),'Delta %.8f A %.6f h3 %.5f h5/h3 %.4f radius %.4f'%(h['Delta'],abs(Y[0]),abs(Y[1]/Y[0]),abs(Y[2]/Y[1]),h['radius']),flush=True)
