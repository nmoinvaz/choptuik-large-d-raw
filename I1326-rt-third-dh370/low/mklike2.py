import sys, json, numpy as np
src, D, out = sys.argv[1:4]
z = dict(np.load(src, allow_pickle=True)); m = json.loads(str(z['meta']))
m.update(D=float(D), D_str=D, nodes=[0.07, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8], kc=400, ks=1100)
z['meta'] = json.dumps(m); np.savez(out, **z)
