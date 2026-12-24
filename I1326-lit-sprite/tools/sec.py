import sys,re
d,line=sys.argv[1],int(sys.argv[2])
L=open(f'/home/sprite/out1326lit/src/{d}/all.tex',errors='replace').read().split('\n')
out=[]
for i in range(line-1,-1,-1):
    m=re.match(r'\s*\\(chapter|section|subsection|subsubsection|paragraph)\*?\{(.*)',L[i])
    if m: out.append((i+1,m.group(1),m.group(2)[:70]))
    if len(out)>=3: break
print(d,line,out)
