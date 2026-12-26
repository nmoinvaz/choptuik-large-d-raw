#!/usr/bin/env python3
import re,sys
D='/home/sprite/wleandiag/lean/DSS/'
dev=open('/home/sprite/outleandiag/dev/Dev.lean').read().split('\n')
marks=[(i+1,re.match(r'-- ===== (\S+) =====',l).group(1)) for i,l in enumerate(dev) if l.startswith('-- ===== ')]
txt=open('/home/sprite/outleandiag/dev/result.txt').read()
txt=txt.split('\n',1)[1]
blocks=re.split(r'\n\n(?=(?:error|warning|info|hint) \d+:\d+:)',txt)
errs=[b for b in blocks if b.startswith(sys.argv[3] if len(sys.argv)>3 else 'error')]
lo,hi=int(sys.argv[1]),int(sys.argv[2])
lim=int(sys.argv[4]) if len(sys.argv)>4 else 700
for i,b in enumerate(errs):
    if lo<=i<hi:
        m=re.match(r'\w+ (\d+):(\d+)',b); n=int(m.group(1))
        cur=[x for x in marks if x[0]<=n][-1]
        src=dev[n-1]
        print(f'----- {i} [{cur[1]}:{n-cur[0]}] col {m.group(2)}: {src.strip()[:110]}')
        print('\n'.join(l for l in b.split('\n')[0:] if not re.match(r"^[\w'₀₁₂₃✝]+( [\w'₀₁₂₃✝]+)* :",l))[:lim])
