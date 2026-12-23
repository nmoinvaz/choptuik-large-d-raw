import sys, numpy as np
sys.path.insert(0, '.')
from octo_corrector import load_o
R = 'D:/choptuik-large-d-raw/I1326-win2/'
for p in sys.argv[1:]:
    z8, m = load_o(R + p)
    print(p, {k: (v if not isinstance(v, (list, dict)) else f'<{type(v).__name__} {len(v)}>') for k, v in m.items() if k in ('D_str','M','kc','ks','kt','kfreeze','form','Fmax','F','Delta','harm','source')}, [a.shape for a in z8] if isinstance(z8, tuple) else z8.shape)
