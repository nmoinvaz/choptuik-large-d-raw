import re,glob,sys
rows={}
for f in sorted(glob.glob(sys.argv[1]+'.[123].txt')):
    for l in open(f):
        m=re.match(r'cal (\w+) la (\d+) lg (\d+) h (\d+) t (\d+) nq (\d+) b (\d+) secs (\S+) fixed (\S+) bfly (\S+) prod (\S+)',l)
        if not m: continue
        k=(m[1],int(m[2]))
        v=dict(secs=float(m[8]),fixed=float(m[9]),bfly=float(m[10]),prod=float(m[11]))
        if k not in rows or v['secs']<rows[k]['secs']: rows[k]=v
def fit(keys):
    # weighted (1/y) least squares on y = x0*bfly + x1*prod
    s00=s01=s11=r0=r1=0.0
    for k in keys:
        v=rows[k]; y=v['secs']-v['fixed']; w=1/y
        a,b=v['bfly']*w,v['prod']*w; t=y*w
        s00+=a*a;s01+=a*b;s11+=b*b;r0+=a*t;r1+=b*t
    d=s00*s11-s01*s01
    return ((r0*s11-r1*s01)/d,(s00*r1-s01*r0)/d)
x=fit(list(rows))
print('fit all: BFLY %.3e PROD %.3e'%x)
for k,v in rows.items():
    pred=x[0]*v['bfly']+x[1]*v['prod']+v['fixed']
    print(k,'meas %.4e pred %.4e ratio %.3f'%(v['secs'],pred,pred/v['secs']))
for name in ('dd','qd','od'):
    print(name,'BFLY %.3e PROD %.3e'%fit([k for k in rows if k[0]==name]))
