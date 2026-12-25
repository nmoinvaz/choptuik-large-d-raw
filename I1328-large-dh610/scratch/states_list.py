import sys, glob, json
sys.path.insert(0, sys.argv[1] + '/hp')
from octo_corrector import load_o
import numpy as np
for p in sys.argv[2:]:
    try:
        z, m = load_o(p); print(m.get('form', 'A'), 'D', m.get('D_str') or m['D'], 'M', m['M'], 'nodes', len(m['nodes']), 'kf', m.get('kfreeze'), 'mob', m.get('hmob'), 'F', m.get('F'), 'segs', sum(len(g) - 1 for g in m.get('segs') or []), 'ks', m.get('ks'), 'kc', m.get('kc'), p[-90:])
    except Exception as e: print('ERR', type(e).__name__, str(e)[:80], p[-90:])
