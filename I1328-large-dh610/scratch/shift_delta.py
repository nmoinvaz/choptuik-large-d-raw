"""A state with mu moved so that Delta moves by e: python3 shift_delta.py STATE OUT e"""
import math, struct, sys
L = open(sys.argv[1]).read().split('\n'); k = max(i for i, l in enumerate(L) if l.strip())
v = [struct.unpack('>d', bytes.fromhex(x))[0] for x in L[k].split()]
print('mu', v[0], 'moved by', float(sys.argv[3]) / (4 * math.pi))
v[0] += float(sys.argv[3]) / (4 * math.pi)
L[k] = ' '.join(struct.pack('>d', x).hex() for x in v)
open(sys.argv[2], 'w').write('\n'.join(L))
