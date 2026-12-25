"""spectrum of d4(0) of state minus the one from its earlier states only (O of them): python3 loo2.py BIN LIST O"""
import struct, subprocess, sys, tempfile
import mpmath as mp
mp.mp.dps = 50
b, h, O = sys.argv[1], sys.argv[2], int(sys.argv[3]); S = open(h).read().split()
def rd(p):
    L = open(p).read().split('\n'); i = next(k for k, l in enumerate(L) if l.startswith('n '))
    return [l.split()[1] for l in L[:i] if l.startswith('D ')][0], [mp.fsum(struct.unpack('>d', bytes.fromhex(v))[0] for v in l.split()) for l in L[i+1:] if l.strip()]
t = tempfile.mkdtemp() + '/p.rts'
def spec(u): return [abs(mp.fsum(u[j]*mp.expjpi(-(k+.5)*j/16) for j in range(32))/16) for k in range(16)]
for k in range(O, len(S)):
    d, z = rd(S[k])
    subprocess.run([f'bin/rtshoot-{b}', 'predict', t, *S[k-O:k], f'--to={d}', '--by=D^-1/2'], check=True, stdout=subprocess.DEVNULL)
    _, p = rd(t)
    print(d, 'max %.1e' % max(abs(x-y) for x, y in zip(z, p)), '| d4(0) state', ' '.join('%.0e' % float(v) for v in spec(z[64:96])[8:]), '| diff', ' '.join('%.0e' % float(v) for v in spec([x-y for x, y in zip(z[64:96], p[64:96])])[4:]), flush=True)
