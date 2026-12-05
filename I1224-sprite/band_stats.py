import sys; sys.argv=[sys.argv[0], '/home/sprite/w1224/hp/data']
exec(open('/home/sprite/out1224/row_sensitivity.py').read().split('if __name__')[0])
import itertools
def band(t, lo, hi, kinds=None, label=''):
    xs=[x for x in out[t] if lo<=x[1]<=hi and (kinds is None or x[2] in kinds)]
    zs=[abs(x[5]) for x in xs if x[5]==x[5]]
    print(f"{label or t:36} D {lo}-{hi}: n {len(xs):5d} max|dDelta| {max((abs(x[3]) for x in xs),default=0):.2e} max|z| {max(zs,default=float('nan')):.2e} z>1 {sum(z>1 for z in zs)} z>.1 {sum(z>.1 for z in zs)}")
band('delta_dd.csv',3,8.25,label='delta_dd lowD rows')
band('delta_dd.csv',8.25,67.8,label='delta_dd continuation')
band('delta_dd.csv',10,61.03,label='delta_dd 10-61.03 (dd_fits)')
band('delta_dd.csv',4,67.78,label='delta_dd 4-67.78 (formula_refit)')
band('delta_all.csv',8.25,67.8,{'dd'},'all dd 8.25-67.8')
band('delta_all.csv',67,74,{'qd'},'all qd')
band('delta_all.csv',67,74,{'pinned'},'all pinned')
band('delta_all.csv',74,216,{'chain_fit'},'all chain_fit')
band('delta_all.csv',216,60000,{'direct'},'all direct')
band('delta_all.csv',216,60000,{'ladder_fit'},'all ladder_fit')
band('delta_qd.csv',60,80,label='delta_qd table')
band('delta_kf21.csv',60,80,label='delta_kf21 table')
