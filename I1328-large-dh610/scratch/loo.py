"""leave one out: each state of the list against the others' interpolation in D^-1/2, and which unknown is worst. python3 loo.py BIN LIST [O]"""
import os, struct, subprocess, sys, tempfile
from fractions import Fraction as F
b, h = sys.argv[1:3]; O = int(sys.argv[3]) if len(sys.argv) > 3 else 14
S = open(h).read().split()
def rd(p):
    L = open(p).read().split('\n'); i = next(k for k, l in enumerate(L) if l.startswith('n '))
    return [l.split()[1] for l in L[:i] if l.startswith('D ')][0], [sum(F(struct.unpack('>d', bytes.fromhex(v))[0]) for v in l.split()) for l in L[i+1:] if l.strip()]
t = tempfile.mkdtemp() + '/p.rts'
for k in range(6, len(S)):
    o = sorted((s for s in S if s != S[k]), key=lambda s: abs(S.index(s) - k))[:O]
    d, z = rd(S[k])
    subprocess.run([f'bin/rtshoot-{b}', 'predict', t, *sorted(o, key=S.index), f'--to={d}', '--by=D^-1/2'], check=True, stdout=subprocess.DEVNULL)
    _, p = rd(t)
    e = [abs(float(x - y)) for x, y in zip(z, p)]; w = sorted(range(len(e)), key=lambda i: -e[i])[:3]
    print(d, '%.1e' % e[w[0]], w, 'of', len(e), 'Delta %.1e' % e[-1], flush=True)
