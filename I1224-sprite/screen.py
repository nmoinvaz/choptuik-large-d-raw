#!/usr/bin/env python3
"""Screen: for each (c)-candidate reader, its input rows, its sigma rule, and max |dDelta|/sigma, rms z over rows (dDelta = slope * (float(D) - D))."""
import sys
exec(open('/home/sprite/out1224/row_sensitivity.py').read().split('if __name__')[0])
import math
A = rd('delta_all.csv'); REP = rd('delta_replaced.csv')
def dD(r):
    De = Fraction(Decimal(r['D'])); return slope(De) * float(Fraction(float(r['D'])) - De)
def stat(name, rows, sig):
    zs = []; ds = []
    for r in rows:
        s = sig(r)
        if s is None: continue
        d = dD(r); ds.append(abs(d)); zs.append(abs(d) / s)
    n = len(zs)
    if not n: print(f"{name:34} no rows"); return
    zs2 = sorted(zs)
    print(f"{name:34}{n:>6} rows  max|dDelta| {max(ds):9.2e}  max z {max(zs):9.2e}  rms z {math.sqrt(sum(z*z for z in zs)/n):9.2e}  rows z>0.1: {sum(z>0.1 for z in zs):>4}  z>1: {sum(z>1 for z in zs):>4}")
fl = lambda r, k='err': float(r[k]) if r.get(k) not in ('', None) else None
D_ = lambda r: float(r['D'])
# track_c: in_series: dd D>=8.25, qd, chain_fit, D <= 245.64
tr = [r for r in A + [x for x in REP if x['kind']=='chain_fit'] if D_(r) <= 245.64 + 1e-9 and (r['kind'] in ('qd','chain_fit') or (r['kind']=='dd' and D_(r) >= 8.25))]
stat('track_c.py (sigma max(err,1e-16))', tr, lambda r: max(fl(r) or 0, 1e-16))
# algfit
ok = [r for r in A + REP if D_(r) <= 245.64 + 1e-9 and ((r['kind']=='dd' and r['err_kind'] in ('check','dM','dM neighbours')) or r['kind'] in ('qd','pinned') or (r['kind']=='chain_fit' and r['err_kind'].startswith('fits d')))]
stat('algfit.py (max(err,1e-15))', ok, lambda r: max(fl(r) or 0, 1e-15))
# formula_refit
fr = [r for r in A if r['kind']=='dd' and 4 <= D_(r) <= 67.78]
stat('formula_refit.py (max(err,1e-12))', fr, lambda r: max(fl(r) or 0, 1e-12))
# formula_cut_fit on delta_dd + lowD best
dd = rd('delta_dd.csv')
stat('formula_cut_fit.py delta_dd (>=1e-15)', [r for r in dd if 'unresolved' not in r['run']], lambda r: max(fl(r,'Delta_err') or 1e-12, 1e-15))
# sing_core inputs: qd (delta_all), kf21 rows, dd, chain, ladder
stat('sing_core qd rows (max(err,1e-16))', [r for r in A if r['kind']=='qd'], lambda r: max(fl(r) or 0, 1e-16))
stat('sing_core kf21 rows (1e-16)', rd('delta_kf21.csv'), lambda r: 1e-16)
stat('sing_core dd rows sigma_eff 1e-16', [r for r in A if r['kind']=='dd' and D_(r)>=8.25], lambda r: 1e-16)
stat('sing_core dd rows sigma_eff 4e-15..', [r for r in A if r['kind']=='dd' and D_(r)>=8.25], lambda r: 1e-15)
stat('sing_core ladder_fit rows (err)', [r for r in A if r['kind']=='ladder_fit'], lambda r: fl(r))
stat('direct rows (err)', [r for r in A if r['kind']=='direct'], lambda r: fl(r))
stat('qd_remainder qd rows (compare to dd fit sd ~1e-17)', rd('delta_qd.csv'), lambda r: 1e-17)
stat('dd_fits_mp rows D10-61.03 (unweighted, vs 1e-15 resid)', [r for r in dd if not r['run'].startswith('lowD') and 10 <= D_(r) <= 61.03], lambda r: 1e-15)
