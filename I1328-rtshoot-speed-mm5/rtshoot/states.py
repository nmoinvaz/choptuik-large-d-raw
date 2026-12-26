"""states.py A B: the largest difference of two rtshoot states, and where"""
import struct, sys
from fractions import Fraction
num = lambda s: Fraction(struct.unpack(">d", bytes.fromhex(s))[0])
def read(p):
    L = open(p).read().split("\n"); i = next(k for k, l in enumerate(L) if l.startswith("n "))
    return L[:i + 1], [sum(map(num, l.split())) for l in L[i + 1:] if l.strip()]
(ha, a), (hb, b) = read(sys.argv[1]), read(sys.argv[2])
assert ha == hb and len(a) == len(b) == int(ha[-1].split()[1])
d = [abs(float(x - y)) for x, y in zip(a, b)]
i = max(range(len(d)), key=d.__getitem__)
print(f"{len(d)} values, {sum(x > 0 for x in d)} differ; largest difference {d[i]:.2e} at {i} (value {float(a[i]):.3e}); largest value {max(abs(float(x)) for x in a):.3e}")
