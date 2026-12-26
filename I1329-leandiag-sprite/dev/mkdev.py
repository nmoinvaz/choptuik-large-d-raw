#!/usr/bin/env python3
# concatenates my modules into one dev file (imports hoisted)
import re,sys
D='/home/sprite/wleandiag/lean/DSS/'
mods=sys.argv[1:] or ['StripDiagCR','StripDiagGlue','StripDiagInt','StripDiagOp','StripDiagHolo','StripDiagBdry','StripDiagInst','StripDiagStep3']
imports=[]; bodies=[]
for m in mods:
    txt=open(D+m+'.lean').read()
    body=[]
    for line in txt.split('\n'):
        mm=re.match(r'import (\S+)',line)
        if mm:
            if not mm.group(1).startswith('DSS.StripDiag') and mm.group(1) not in imports: imports.append(mm.group(1))
        else: body.append(line)
    bodies.append(f'-- ===== {m} =====\n'+'\n'.join(body))
out='\n'.join('import '+i for i in imports)+'\n\n'+'\n'.join(bodies)
open('/home/sprite/outleandiag/dev/Dev.lean','w').write(out)
print(len(out),'bytes', len(imports),'imports')
