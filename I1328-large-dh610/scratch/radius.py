"""The radius of the light cone's series from its last terms at orders 200 and 300, last node 0.7 and 0.6; and its fit in D."""
import re, subprocess, os, numpy as np
R='bin/rtshoot-s'
rows=[]
for D,f in [(20.043653,'n_20.043653_qd'),(30.464812,'n_30.464812_qd'),(40.020065,'n_40.020065_qd'),(55.972648,'n_55.972648_qd'),(69.314901,'n_69.314901_qd'),(86,'n_86_qd'),(100,'n_100_qd'),(105,'n_105_qd')]:
    out=[]
    for L in ('0.7','0.6'):
        p=f'bench/rad_{D:g}_{L}.rts'
        subprocess.run(['/home/nathan/Source/venv-1274/bin/python','scratch/drop_nodes.py',f'st/{f}.rts',p,L],check=True,stdout=subprocess.DEVNULL)
        t=[]
        for ks in (200,300):
            o=subprocess.run([R,'resid',p,'--prec=q','--plan_tol=1e-42','--kt=50','--kc=90',f'--ks={ks}'],capture_output=True,text=True,env=dict(os.environ,RAYON_NUM_THREADS='4')).stdout
            t.append(float(re.search(r'light cone ([0-9.e+-]+)',o)[1]))
        out.append((1-float(L))*(t[0]/t[1])**0.01)
    rows.append((D,*out)); print(f'{D:9.4f} radius {out[0]:.3f} (from .7) {out[1]:.3f} (from .6)',flush=True)
a=np.array(rows); r=a[:,1:].mean(1)
for lo in (30,55):
    k=a[:,0]>=lo; x,y=np.log(a[k,0]),np.log(r[k]); c=np.polyfit(x,y,1)
    p=lambda D:np.exp(np.polyval(c,np.log(D)))
    q=np.polyfit(1/a[k,0],r[k],1); m=np.polyfit(a[k,0]**-.5,r[k],1); e=np.polyfit(a[k,0],1/r[k],1)
    print(f'D>={lo}: power {c[0]:.2f}: 250 {p(250):.3f}, 1000 {p(1000):.3f}; a+b/D: {np.polyval(q,1/250):.3f}, {np.polyval(q,1/1000):.3f}; a+b/sqrt D: {np.polyval(m,250**-.5):.3f}, {np.polyval(m,1000**-.5):.3f}; 1/(a+bD): {1/np.polyval(e,250):.3f}, {1/np.polyval(e,1000):.3f}')
