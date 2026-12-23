import sys, subprocess
import numpy as np
sys.path.insert(0, '.')
from hpkernel.driver import load
from modecount_common import build_solver, resid
S = 'C:/Users/nathan/Source/out-1326c/states/'
for name in sys.argv[1:]:
    zh, zl, meta = load(S + name)
    for kf in (13,):
        s = build_solver(meta, zh, zl, meta['M'], kf, 1)
        print(name, 'kf', kf, 'nodes', meta['nodes'], 'ks', meta['ks'], 'F', resid(s, zh, zl), flush=True)
