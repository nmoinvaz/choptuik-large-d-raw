"""A form-S state as a form-A npz (zh, zl, meta) for rt_shoot_map.py."""
import sys, json, numpy as np
sys.path.insert(0, sys.argv[1] + '/hp')
import form_s
from octo_corrector import load_o
z, m = load_o(sys.argv[2])
hi, lo = form_s.form_a_dd(z, m)
m = {k: v for k, v in m.items() if k not in ('segs', 'gauges')}; m['form'] = 'A'
np.savez(sys.argv[3], zh=np.asarray(hi), zl=np.asarray(lo), meta=json.dumps(m, default=str))
print('unknowns', len(hi), 'nodes', m['nodes'], 'M', m['M'], 'ks', m['ks'], 'kc', m['kc'], sorted(m))
