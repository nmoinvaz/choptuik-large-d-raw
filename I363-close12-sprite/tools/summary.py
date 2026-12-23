import json,cmath,sys
R="/home/sprite/raw363t/I363-close12-sprite/R12K16/"
base12=20  # records of the old file + walk.jsonl
for name,f,skip in (("sector 12","sector_R12_K16_12.jsonl",20),("sector 13","sector_R12_K16_13.jsonl",6)):
    L=[json.loads(l) for l in open(R+f)]
    new=L[skip:]
    acc=[q for q in new if q['stage'].startswith('arc')]
    fail=[q for q in new if q['stage']=='fail']
    stops=[q for q in new if q['stage'].startswith('stop')]
    sec_acc=sum(q['sec'] for q in acc); sec_fail=sum(q.get('sec',0) for q in fail)
    a0=cmath.phase(complex(*L[skip-1]['x'])); a1=cmath.phase(complex(*acc[-1]['x']))
    print(name,"new records",len(new),"accepted",len(acc),"failed",len(fail),"stops",len(stops))
    print("  from arg %.5f to %.5f (%.5f rad)"%(a0,a1,abs(a1-a0)),"accepted sec %.0f failed sec %.0f"%(sec_acc,sec_fail),"=> per radian (point time only) %.0f s, with failed steps %.0f s"%(sec_acc/abs(a1-a0),(sec_acc+sec_fail)/abs(a1-a0)))
    prev=None
    for q in L[skip-1:]:
        if q['stage'].startswith('arc') and q.get('contour')!=prev:
            x=complex(*q['x']); print("  contour",q.get('contour'),"from record at arg %.5f |x| %.3f"%(cmath.phase(x),abs(x)),"switched" if q.get('switched') else "")
            prev=q.get('contour')
    offc=[q for q in L[skip:] if q['stage'].startswith('arc') and abs(abs(complex(*q['x']))-12)>1e-9*12]
    print("  off-circle records",len(offc), "radius range",(min(abs(complex(*q['x'])) for q in offc),max(abs(complex(*q['x'])) for q in offc)) if offc else None)
    print("  dx range",min(q['dx'] for q in acc),max(q['dx'] for q in acc),"max ge %.1e"%max(q.get('guess_err',0) for q in acc))
