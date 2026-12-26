#!/usr/bin/env python3
import re,sys
dev=open('/home/sprite/outleandiag/dev/Dev.lean').read().split('\n')
marks=[]
for i,l in enumerate(dev):
    m=re.match(r'-- ===== (\S+) =====',l)
    if m: marks.append((i+1,m.group(1)))
def where(n):
    cur=None
    for ln,name in marks:
        if ln<=n: cur=(ln,name)
    return cur[1], n-cur[0]  # line within file's body (offset incl. removed import lines unknown)
src=sys.argv[1] if len(sys.argv)>1 else '/home/sprite/outleandiag/dev/partial.txt'
txt=open(src).read()
txt=txt.split('\n',1)[1]
blocks=re.split(r'\n\n(?=(?:error|warning|info|hint) \d+:\d+:)',txt)
maxn=int(sys.argv[2]) if len(sys.argv)>2 else 40
sev=sys.argv[3] if len(sys.argv)>3 else 'error'
k=0
for b in blocks:
    m=re.match(r'(error|warning|info|hint) (\d+):(\d+): (.*)',b,re.S)
    if not m or m.group(1)!=sev: continue
    f,off=where(int(m.group(2)))
    first=m.group(4).split('\n')[0]
    print(f"[{f}+{off}] dev {m.group(2)}:{m.group(3)} {first[:160]}")
    k+=1
    if k>=maxn: break
