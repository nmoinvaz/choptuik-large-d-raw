import sys, json, numpy as np
src, D, out = sys.argv[1], sys.argv[2], sys.argv[3]
z = dict(np.load(src, allow_pickle=True)); m = json.loads(str(z['meta'])); m['D'] = float(D); m['D_str'] = D; z['meta'] = json.dumps(m)
np.savez(out, **z)
