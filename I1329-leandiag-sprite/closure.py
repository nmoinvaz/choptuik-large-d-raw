import sys,os,re
roots=sys.argv[1:]
libs={'Mathlib':'/home/sprite/wleanwhole/lean/.lake/packages/mathlib','DSS':'/home/sprite/wleandiag/lean'}
pk='/home/sprite/wleanwhole/lean/.lake/packages'
def src(mod):
    top=mod.split('.')[0]
    rel=mod.replace('.','/')+'.lean'
    cands=[]
    if top=='DSS': cands=['/home/sprite/wleandiag/lean/'+rel]
    else:
        for p in os.listdir(pk):
            cands.append(f'{pk}/{p}/{rel}')
    for c in cands:
        if os.path.exists(c): return c
    return None
def olean(mod):
    top=mod.split('.')[0]
    rel=mod.replace('.','/')+'.olean'
    if top=='DSS': return '/home/sprite/wleanwhole/lean/.lake/build/lib/lean/'+rel
    for p in os.listdir(pk):
        c=f'{pk}/{p}/.lake/build/lib/lean/{rel}'
        if os.path.exists(c): return c
    if top in('Init','Std','Lean'):
        return None
    return None
seen=set(); stack=list(roots)
while stack:
    m=stack.pop()
    if m in seen: continue
    seen.add(m)
    f=src(m)
    if not f: continue
    for line in open(f):
        mm=re.match(r'(?:public\s+|meta\s+)*import\s+(?:all\s+)?(\S+)',line)
        if mm: stack.append(mm.group(1))
        elif re.match(r'(namespace|theorem|lemma|def |section|open |variable|universe|set_option|noncomputable)',line): break
tot=0;files=[]
for m in sorted(seen):
    o=olean(m)
    if o and os.path.exists(o):
        files.append(o); tot+=os.path.getsize(o)
print(len(seen),len(files),tot/1e6,'MB',file=sys.stderr)
print('\n'.join(files))
