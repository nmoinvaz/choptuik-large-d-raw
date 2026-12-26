import sys, json, numpy as np
sys.path.insert(0, '/home/nathan/Source/choptuik-1326rt3/hp')
from form_s import s_to_a
src, out = sys.argv[1:3]
z = np.load(src, allow_pickle=True); m = json.loads(str(z['meta']))
zs = sum(np.asarray(z[k], float) for k in ('zh', 'zl', 'z2', 'z3', 'z4', 'z5', 'z6', 'z7'))
D = float(m['D_str']); M = int(m['M']); nodes = list(m['nodes'])
za = np.ascontiguousarray(s_to_a(zs, D, M, len(nodes), nodes))
print('len S', len(zs), 'len A', len(za), 'Delta', zs[-1], za[-1])
m2 = dict(D=D, D_str=m['D_str'], M=M, nodes=nodes, kt=m.get('kt', 36), kc=m['kc'], ks=m['ks'], form='A', source='series_to_grid + form_s.s_to_a')
np.savez(out, zh=za, zl=np.zeros_like(za), meta=json.dumps(m2))
