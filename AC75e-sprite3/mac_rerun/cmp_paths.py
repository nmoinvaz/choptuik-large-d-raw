import json, sys, mpmath as mp
mp.mp.dps = 50
R, SR = sys.argv[1], sys.argv[2]
for p in 'AB':
    a = [json.loads(l) for l in open(f'{R}/paths/path_{p}_N151.jsonl')]
    b = [json.loads(l) for l in open(f'{SR}/path_{p}_N151.jsonl')]
    a = [x for x in a if 'L' in x]; b = [x for x in b if 'L' in x]
    lam_same = sum(1 for x, y in zip(a, b) if x['lam'] == y['lam'])
    fl = max(abs(x['lam_float'] - y['lam_float']) for x, y in zip(a, b))
    d = max(abs(mp.mpf(x['lam']) - mp.mpf(y['lam'])) for x, y in zip(a, b))
    print(f'path {p}: {len(a)} and {len(b)} points; arb lam strings identical at {lam_same}; max |lam_Mac - lam_sprite| {mp.nstr(d, 3)}; '
          f'max float64 difference {fl:.1e}; end L {a[-1]["L"]} lam {a[-1]["lam"][:30]}')
