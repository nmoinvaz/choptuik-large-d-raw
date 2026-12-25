#!/bin/bash
# pdiff.sh BIN D O STATE... : how far apart the starts at D from the last O states and from the last O - 1 are
b=$1 d=$2 o=$3; shift 3; s=("$@"); T=${TMPDIR:-/tmp}/pd_$$
bin/rtshoot-$b predict ${T}_a.rts "${s[@]: -$o}" --to=$d --by=D^-1/2 > /dev/null && bin/rtshoot-$b predict ${T}_b.rts "${s[@]: -$((o - 1))}" --to=$d --by=D^-1/2 > /dev/null
python3 - ${T}_a.rts ${T}_b.rts <<'P'
import struct, sys
def rd(p):
    L = open(p).read().split('\n'); i = next(k for k, l in enumerate(L) if l.startswith('n '))
    return [[struct.unpack('>d', bytes.fromhex(v))[0] for v in l.split()] for l in L[i+1:] if l.strip()]
a, b = map(rd, sys.argv[1:])
d = [abs((x[0] - y[0]) + (x[1] - y[1])) for x, y in zip(a, b)]
print('%.1e' % max(d))
P
rm -f /tmp/pd_$$_a.rts /tmp/pd_$$_b.rts
