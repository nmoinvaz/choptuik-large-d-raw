import re,sys,os,subprocess
root=os.path.expanduser("~/Source/choptuik-1071n"); N=sys.argv[1]
raw=set(); rawdirs=set()
for l in open(N+"/raw_tree.txt"):
    p=l.strip()
    if not p: continue
    raw.add(p)
    parts=p.split("/")
    for i in range(1,len(parts)): rawdirs.add("/".join(parts[:i]))
notes=sys.argv[2:]
tracked=set(subprocess.run(["git","ls-files"],cwd=root,capture_output=True,text=True).stdout.split("\n"))
trackeddirs=set()
for p in tracked:
    q=p.split("/")
    for i in range(1,len(q)): trackeddirs.add("/".join(q[:i]))
pathre=re.compile(r"`?((?:hp|solver|notes|proof|lean|data|paper|papers|docs)/[A-Za-z0-9_./\-]+?)`?(?=[\s,;:)\]`]|$|\.\s|\.$)")
rawre=re.compile(r"\b(I\d{2,4}(?:-[A-Za-z0-9]+)+|T\d+(?:-[A-Za-z0-9]+)+)(/[A-Za-z0-9_./\-*]+)?")
numre=re.compile(r"\d\.\d+\s*(?:e[-+−]?\d+|×\s*10[⁻⁺−\-]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+|·\s*10[⁻⁺−\-]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+)|\b\d+\.\d{4,}\b")
for n in notes:
    txt=open(os.path.join(root,n)).read()
    bad_repo=set(); bad_raw=set(); nrepo=nraw=0
    for m in pathre.finditer(txt):
        p=m.group(1).rstrip(".,;:)")
        if "*" in p or "<" in p or "$" in p or "{" in p: continue
        nrepo+=1
        if p in tracked or p in trackeddirs or p.rstrip("/") in trackeddirs: continue
        # allow path relative to a note's own folder mention: try suffix match
        if any(t.endswith("/"+p) or t==p for t in tracked): continue
        bad_repo.add(p)
    for m in rawre.finditer(txt):
        f=m.group(1); rest=(m.group(2) or "").rstrip(".,;:)`")
        nraw+=1
        if f not in rawdirs and f not in raw: bad_raw.add(f); continue
        if rest and "*" not in rest:
            full=f+rest
            if full not in raw and full not in rawdirs and full.rstrip("/") not in rawdirs:
                # suffix tolerant
                if not any(r.startswith(full) for r in raw): bad_raw.add(full)
    # sections with numbers and no citation
    secs=re.split(r"(?m)^(#{1,4} .*)$",txt); out=[]
    for i in range(1,len(secs),2):
        head=secs[i]; body=secs[i+1]
        nn=len(numre.findall(body))
        cited=bool(pathre.search(body) or rawre.search(body) or re.search(r"\b[0-9a-f]{7,40}\b",body) or re.search(r"#\d{3,4}",body))
        if nn>=3 and not cited: out.append((head[:70],nn))
    print(f"== {n}: {nrepo} repo paths, {len(bad_repo)} missing; {nraw} raw refs, {len(bad_raw)} missing; sections with >=3 numbers and no path, hash or issue: {len(out)}")
    for b in sorted(bad_repo): print("   repo missing:",b)
    for b in sorted(bad_raw): print("   raw missing:",b)
    for h,k in out: print("   no citation:",h,k)
