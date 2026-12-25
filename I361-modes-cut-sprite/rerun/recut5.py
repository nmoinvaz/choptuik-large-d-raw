import csv,glob,os,subprocess,sys,time
import numpy as np
H=os.path.expanduser("~"); PY=H+"/Source/venv-1326t/bin/python"; MC=H+"/Source/out-cutrv/solver/inner_conv/mode_cut.py"; O=H+"/Source/out-cutrv/out"; os.makedirs(O,exist_ok=True)
old=list(csv.DictReader(open(H+"/Source/out-cutrv/solver/inner_conv/data/mode_cut.csv")))
have={}
for f in sorted(glob.glob(H+"/Source/out-cutrv/cutcache/*.npz")):
    z=np.load(f); have[f]={(k.split("_")[1],k.split("_")[2]) for k in z.files if k.startswith("bd_")}
for f in have: print(os.path.basename(f),sorted({a for a,b in have[f]},key=int),sorted({b for a,b in have[f]},key=int))
C2=H+"/Source/out-cutrv/centre_36_m131.json"; C1=H+"/Source/out-cutrv/centre_sol1_inf130.json"; jobs=[]
need={}
for r in old: need.setdefault((r["label"],r["J"]),[]).append(r["N"])
def pick(lab,J,N):
    pre="new_" if lab.startswith("sol2") else None
    for f in have:
        b=os.path.basename(f)
        if pre and not b.startswith(pre): continue
        if not pre and b!=("sol1d.npz" if "e-14" in lab else "sol1c.npz"): continue
        if (J,N) in have[f]: return f
    return None
for (lab,J),Ns in need.items():
    by={}
    for N in Ns: by.setdefault(pick(lab,J,N),[]).append(N)
    for f,n in by.items():
        if f is None: print("NO CACHE",lab,J,n); continue
        out=f"{O}/{lab}_{J}_{os.path.basename(f)[:-4]}.csv"
        cmd=["nice","-n","10",PY,MC,"run",C2 if lab.startswith("sol2") else C1,f,"--Js="+J,"--Ns="+",".join(n),"--label="+lab,"--out="+out]
        if "K200" in lab: cmd.append("--K=200")
        if "K600" in lab: cmd.append("--K=600")
        jobs.append((int(J)*len(n),cmd,out))
for j in jobs: print(j[0]," ".join(j[1][5:]).replace(H,"~")[:150])
print(len(jobs),"jobs")
if "go" in sys.argv:
    jobs.sort(key=lambda j:-j[0]); run=[]; env=dict(os.environ,OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1")
    while jobs or run:
        while jobs and len(run)<5: _,c,o=jobs.pop(0); run.append((subprocess.Popen(c,stdout=open(o[:-4]+".log","w"),stderr=subprocess.STDOUT,env=env),o))
        for p,o in run[:]:
            if p.poll() is not None: run.remove((p,o)); print(os.path.basename(o),"rc",p.returncode,flush=True)
        time.sleep(1)
    print("ALL END",flush=True)
