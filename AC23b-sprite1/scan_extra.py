"""Extra points of the continuation table: build Delta's table, real zeros, node counts, winding in (-0.2, L) and (0, L).
   python3 scan_extra.py PROFILE D [Y]   (z, A from data/ks_continuation.csv)"""
import sys, csv, json, time, os
import numpy as np
sys.path.insert(0, '/home/sprite/wac23b/solver/harmony/brownian')
import ks_det as K
prof, Dstr = sys.argv[1], sys.argv[2]
rows = {(r['profile'], r['D']): r for r in csv.DictReader(open('/home/sprite/wac23b/solver/harmony/brownian/data/ks_continuation.csv'))}
r = rows[(prof, Dstr)]
START = {'2': '1.6', '3': '1.3'}
A0 = r['A'] or START[prof]
t0 = time.time()
T = K.build(Dstr, prof, prec=110, X='13', xm='2', N=26, steptol=62, zA=(r['z'], A0))
out = '/home/sprite/outac23b/extra'
os.makedirs(out, exist_ok=True)
tab = '%s/p%s_D%s.json' % (out, prof, Dstr)
json.dump(T, open(tab, 'w'))
det = K.Det(T)
zs, _, _, _ = K.real_zeros(det, -0.5, 4000, 1500)
top = max(zs)
Lam = max(3.0, 1.25*top)
nodes = {str(l): int(c) for l, c in zip([-0.2, 0.0, 0.99, 1.01, Lam], det.nodes(np.array([-0.2, 0.0, 0.99, 1.01, Lam])))}
rec = dict(profile=prof, D=Dstr, z=T['z'], real_zeros=[float(z) for z in zs], nodes=nodes, Lambda=Lam, secs=round(time.time() - t0, 1))
print(json.dumps(rec), flush=True)
J = '/home/sprite/outac23b/extra/extra_runs.jsonl'
with open(J, 'a') as fh:
    fh.write(json.dumps(rec) + '\n')
Y = float(sys.argv[3]) if len(sys.argv) > 3 else (25.0 if Lam > 80 else 12.0)
h0 = 0.4 if Lam < 50 else 2.0
for (a, b, tag, fit) in ((-0.2, Lam, 'extra_full', None), (0.0, Lam, 'extra_re_gt_0', None), (-0.2, 0.0, 'extra_strip', (-0.2, Lam))):
    h = 0.2 if tag == 'extra_strip' else h0
    K.wind(tab, a, b, Y, h0=h, tag=tag, jsonl=J, fit=fit)
