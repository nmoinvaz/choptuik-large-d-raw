#!/usr/bin/env python3
import re,sys
txt=open('/home/sprite/outleandiag/dev/partial.txt').read()
blocks=re.split(r'\n\n(?=(?:error|warning|info|hint) \d+:\d+:)',txt)
errs=[b for b in blocks if b.startswith('error')]
lo,hi=int(sys.argv[1]),int(sys.argv[2])
for i,b in enumerate(errs):
    if lo<=i<hi:
        print('-----',i); print('\n'.join(l for l in b.split('\n') if not re.match(r"^[\w'₀₁₂₃✝]+( [\w'₀₁₂₃✝]+)* :",l))[:int(sys.argv[3]) if len(sys.argv)>3 else 900])
