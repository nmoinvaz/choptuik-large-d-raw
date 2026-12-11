import json, sys, mpmath as mp
mp.mp.dps = 90
def load(files):
    out = {}
    for f in files:
        for l in open(f):
            if l.startswith('{'):
                r = json.loads(l)
                if 'd' in r and 'label' in r and r['label'] in ('f0', 'f1'): out[(r['d'], r['label'])] = r
    return out
run = sys.argv[1]  # run80 or run60
import glob
files = sorted(glob.glob(f'/home/sprite/outac25/{run}/w*_*.jsonl'))
R = load(files)
ds = sorted({k[0] for k in R}, key=lambda s: mp.mpf(s))
print('d, a=f1\'(0), b=f1\'(1), c=f1(1), lambda1 (digits), pole (d-3)/2, lambda1-pole')
for d in ds:
    r = R.get((d, 'f1'))
    if not r: continue
    lam = mp.mpf(r['lambda1']); dd = mp.mpf(d)
    print(d, mp.nstr(mp.mpf(r['a']), 20), mp.nstr(mp.mpf(r['b']), 20), mp.nstr(mp.mpf(r['c']), 20), mp.nstr(lam, 50), mp.nstr((dd-3)/2, 8), mp.nstr(lam-(dd-3)/2, 8))
