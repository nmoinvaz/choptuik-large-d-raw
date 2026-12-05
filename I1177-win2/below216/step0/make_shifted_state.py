# the control of #1177's step 0 (plan_below216.md section 8): a copy of a source state with its top part zh multiplied by 1 + 1e-7
import sys
import numpy as np
src, dst = sys.argv[1], sys.argv[2]
d = np.load(src, allow_pickle=False)
out = {k: d[k] for k in d.files}
out['zh'] = out['zh'] * (1 + 1e-7)
np.savez(dst, **out)
