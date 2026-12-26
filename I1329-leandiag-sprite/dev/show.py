#!/usr/bin/env python3
import re,sys
txt=open('/home/sprite/outleandiag/dev/partial.txt').read()
blocks=re.split(r'\n\n(?=(?:error|warning|info|hint) \d+:\d+:)',txt)
errs=[b for b in blocks if b.startswith('error')]
for w in [int(x) for x in sys.argv[1:]]:
    print('-----',w); print(errs[w][:1800])
