import sys, os, json, csv
sys.path.insert(0, '/home/sprite/wac78b/solver/matter')
import numpy as np
import fluid_css_det as fd
out = []
for k in ['0.75','0.76','0.77','0.78','0.79','0.8','0.81','0.82','0.83','0.84','0.85','0.86','0.87','0.88','0.885','0.888','0.889']:
    sf = os.path.expanduser('~/outac78b/ec/sol/ec_k%s.json' % k)
    m, _ = fd.build_model(sf, 'R1', None, 3.0)
    p = m.poles(3)
    out.append(dict(k=k, kappa_pole_1=float(p[0]), kappa_pole_2=float(p[1]), kappa_pole_3=float(p[2])))
    print(out[-1], flush=True)
with open(os.path.expanduser('~/outac78b/ec/ec_sonic_poles.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
