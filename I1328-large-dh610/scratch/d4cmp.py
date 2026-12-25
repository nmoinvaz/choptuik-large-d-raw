"""harmonics of d4(0) of two or more states and their differences from the first: python3 d4cmp.py STATE STATE..."""
import struct, sys
import mpmath as mp
mp.mp.dps = 50
def rd(p):
    L = open(p).read().split('\n'); i = next(k for k, l in enumerate(L) if l.startswith('n ')); M = int(next(l for l in L if l.startswith('M ')).split()[1])
    z = [mp.fsum(struct.unpack('>d', bytes.fromhex(v))[0] for v in l.split()) for l in L[i+1:] if l.strip()][2*M:3*M]
    return [mp.fsum(z[j]*mp.expjpi(-2*(k+mp.mpf(1)/2)*j/mp.mpf(M)) for j in range(M))*2/M for k in range(16)]
a = [rd(p) for p in sys.argv[1:]]
print('state', ' '.join('%.0e' % abs(v) for v in a[0]))
for p, b in zip(sys.argv[2:], a[1:]): print('diff ', ' '.join('%.0e' % abs(x-y) for x, y in zip(a[0], b)), p)
