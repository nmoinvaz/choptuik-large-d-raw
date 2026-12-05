import re,sys,subprocess,os
N=sys.argv[1]; notes=sys.argv[2:]
RAW=os.path.expanduser("~/Source/rawpush.old300")
tree=set(l.strip() for l in open(N+"/raw_tree.txt") if l.strip())
fileref=re.compile(r"\b(I\d{2,4}(?:-[A-Za-z0-9]+)+/[A-Za-z0-9_./\-]*[A-Za-z0-9_]\.(?:log|json|jsonl|csv|txt|out|tsv|md|sh|py))")
num=re.compile(r"(?<![\w.])[-+−]?\d+\.\d{3,}(?:\s*(?:e[-+−]?\d+|×\s*10[⁻⁻⁺−\-]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+))?")
def digits(x): 
    m=re.match(r"[-+−]?(\d+)\.(\d+)",x); return (m.group(1)+m.group(2)).lstrip("0") if m else ""
cache={}
def blob(p):
    if p not in cache:
        r=subprocess.run(["git","-C",RAW,"show","origin/main:"+p],capture_output=True)
        cache[p]=r.stdout.decode("utf8","replace") if r.returncode==0 and len(r.stdout)<30_000_000 else None
    return cache[p]
for n in notes:
    txt=open(os.path.join(os.path.expanduser("~/Source/choptuik-1071n"),n)).read()
    paras=re.split(r"\n\s*\n",txt); tot=hit=0; miss=[]; refs=set(); big=set()
    for para in paras:
        fs=[f for f in fileref.findall(para) if f in tree]
        if not fs: continue
        refs.update(fs)
        bl=[(f,blob(f)) for f in fs]; bl=[(f,b) for f,b in bl if b]
        if not bl: big.update(fs); continue
        allt=" ".join(b for f,b in bl); dg=re.sub(r"[^0-9]","",allt) 
        for x in num.findall(para):
            d=digits(x)
            if len(d)<4: continue
            tot+=1
            if d[:4] in dg and (d[:6] in dg or len(d)<6): hit+=1
            else: miss.append((x.strip(),fs[0]))
    print(f"== {n}: {len(refs)} raw files cited, {tot} numbers in the citing paragraphs, {hit} found in the cited files' digits, {len(miss)} not found; unfetched {len(big)}")
    for x,f in miss[:25]: print("    not found:",x,"| cited",f)
