"""d = 3 acceptance: the pilot's lambda_1 (47 printed decimals) against the 60-digit (N 170) and 80-digit (N 240) runs."""
import json, sys
import mpmath as mp
mp.mp.dps = 100
PILOT = mp.mpf('6.33362532561945580975120280364780688460159137952')   # as printed in notes/HARMONY.md: 47 decimals, truncated
PILOT_A = mp.mpf('21.75741418187837883369727765489414698471872536097')
def get(f):
    for l in open(f):
        if l.startswith('{'):
            r = json.loads(l)
            if r['label'] == 'f1': return r
d = '/home/sprite/outac25/acc/'
r60, r80 = get(d + 'out_wavemap_60_170.txt'), get(d + 'out_wavemap_80_240.txt')
l60, l80 = mp.mpf(r60['lambda1']), mp.mpf(r80['lambda1'])
print('pilot decimals:', len(str(PILOT).split('.')[1]) if False else 47)
print('|lam60 - pilot| =', mp.nstr(abs(l60 - PILOT), 3), ' |lam80 - pilot| =', mp.nstr(abs(l80 - PILOT), 3), '(pilot truncated at 47 decimals: <= 1e-47 expected)')
print('|lam60 - lam80| =', mp.nstr(abs(l60 - l80), 3), ' |a60 - a80| =', mp.nstr(abs(mp.mpf(r60['a']) - mp.mpf(r80['a'])), 3), '(pilot reports 3e-51)')
print('|a80 - pilot f1\'(0)| =', mp.nstr(abs(mp.mpf(r80['a']) - PILOT_A), 3))
ok = abs(l60 - PILOT) < mp.mpf('1e-47') and abs(l80 - PILOT) < mp.mpf('1e-47') and abs(l60 - l80) < mp.mpf('1e-48') \
    and abs(mp.mpf(r80['a']) - PILOT_A) < mp.mpf('1e-47')
print('ACCEPTANCE d = 3:', 'pass' if ok else 'FAIL')
sys.exit(0 if ok else 1)
