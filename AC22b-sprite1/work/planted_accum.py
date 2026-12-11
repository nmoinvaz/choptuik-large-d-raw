import sys, math
sys.path.insert(0,'/home/sprite/wac22b/solver/harmony/brownian')
import mpmath as mp, sing
mp.mp.dps=90
# poles at u = -1/(2j), j = 3..40, residues 1/j! scaled: a function analytic except these poles (zero radius)
def extra(u):
    return sum(mp.mpf(8)/mp.factorial(j)/(1 + 2*j*u) for j in range(3, 41))
case=dict(name='accumulating poles', kind='sqrt', s=-mp.mpf(10), pair=False, e=-mp.mpf(1)/2, rho=mp.mpf(10), extra=extra)
for c,r in ((mp.mpf('0.07'),mp.mpf('0.06')),(mp.mpf('0.05'),mp.mpf('0.04')),(mp.mpf('0.1'),mp.mpf('0.08'))):
    fs=sing.sample_case_center(case,c,r,64,mp.mpf('1e-39'))
    b=sing.cauchy([(r,64,fs)],60)[0]
    fn='/home/sprite/outac22b/an/planted_accum_c%s.csv'%mp.nstr(c,3)
    with open(fn,'w') as fh:
        fh.write('k,b_k,err\n')
        for k,v in enumerate(b): fh.write('%d,%s,0\n'%(k,mp.nstr(v,60)))
    # two-step ratios of the origin series from this planted function
a=[mp.mpf(0)]  
