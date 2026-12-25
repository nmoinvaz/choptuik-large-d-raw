"""the rows of rt_low_end.csv: M 128 from sprite2's walks (constraint there in W's units, divided by eps here) and the scout's walk.csv, M 192 from the states and logs"""
import csv,re,subprocess,sys
from mpmath import mp,mpf
mp.dps=40
SP="/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/"
T={}
def put(M,D,Delta,mu,c,top,s,F,run,secs=''):
    e=mp.sqrt(mpf(D)-3); T[(M,mp.nstr(e,15))]=[M,mp.nstr(e,17),D,Delta,mu,c,top,s,F,run,secs]
for f in ("eps2/walk_eps2/walk.csv","eps2/walk_eps3/walk.csv"):
    for r in csv.DictReader(open(SP+f)):
        if r["M"]=="128": put(128,r["D"],r["Delta"],r["mu"],f"{float(r['constraint'])/float(r['eps']):.2e}",r["top"],"","","sprite2 "+f.split("/")[1])
for l in open(SP+"helperB/scoutrows.txt"):
    r=l.strip().split(",")
    if len(r)<16 or r[0]=="D": continue
    s=""
    if len(r)>18 and r[18]!="NaN":
        v=mpf(r[18]); s=r[18] if abs(v)<1 else mp.nstr(1/v,13) if -2100<v<-500 and not r[18].startswith("-1.79016") else ""
    put(128,r[0],r[4],r[5],r[11],r[12],s,"","scout")
for m,d in (("dh610-fedora","out-rtwalk192"),("dh370-fedora","out-rtwalk370")):
    o=subprocess.run(["hc","exec","--on",m,"--","/bin/bash","-c",f"cd ~/Source/{d}; python3 dump.py solved/*.rts $(ls m256/*_M256mu.rts 2>/dev/null); echo ====; cat s_*.log *192*.log m_*.log c*_D*.log m256_*.log setup370.log 2>/dev/null | grep 'SOLVED D\\|Newton |F|\\|deps/dDelta'"],capture_output=True,text=True).stdout
    a,b=o.split("====\n"); info={}; F=s=t=""
    for l in b.split("\n"):
        if "Newton |F|" in l: F=l.split(";")[0].split()[-1]; t=l.split("unknowns, ")[1].split()[0]
        elif "deps/dDelta" in l: s=l.split()[1].rstrip(",")
        elif "SOLVED D" in l:
            w=l.split(); info[w[w.index("Delta")+1]]=(l.split("constraint ")[1].split(",")[0],l.split("harmonics ")[1].split(",")[0],s,F,t); s=""
    for l in a.strip().split("\n"):
        M,D,Delta,mu,name=l.split(",")
        c=info.get(Delta)
        if c is None: continue
        put(int(M),D.rstrip("0"),Delta,mu,c[0],c[1],c[2],c[3],m.split("-")[0],c[4])
w=csv.writer(open(sys.argv[1],"w"),lineterminator="\n"); w.writerow("M,eps,D,Delta,mu,constraint,top,deps_dDelta,F,run,seconds".split(","))
R=sorted(T.values(),key=lambda r:(r[0],-mpf(r[1]))); w.writerows(R); print(len(R),"rows")
if len(sys.argv)>2:
    # M 192 against M 128 at the same mu: eps and Delta of M 128's curve there, by the polynomial in mu through 9 points
    P=[(mpf(r[4]),mpf(r[1]) if 0 else mp.sqrt(mpf(r[2])-3),mpf(r[3]),r[5]) for r in R if r[0]==128]
    lag=lambda x,X,Y: sum(y*mp.fprod((x-b)/(a-b) for b in X if b!=a) for a,y in zip(X,Y))
    for r in R:
        if r[0]!=192: continue
        z=[u for u in R if u[0]==256 and u[4]==r[4]]
        if z: z=z[0]; print('  M192-M256 at mu',r[4][:12],': eps',mp.nstr(mp.sqrt(mpf(r[2])-3)-mp.sqrt(mpf(z[2])-3),3),'Delta',mp.nstr(mpf(r[3])-mpf(z[3]),3),'g',mp.nstr(mpf(z[7])-mpf(r[7]),3),'constraint',r[5],'->',z[5],'top',r[6],'->',z[6])
        mu=mpf(r[4]); q=sorted(P,key=lambda p:abs(p[0]-mu))[:9]; X=[p[0] for p in q]
        e=mp.sqrt(mpf(r[2])-3)
        print(mp.nstr(e,9),"Delta",r[3][:14],"M128-M192 at one mu: eps",mp.nstr(lag(mu,X,[p[1] for p in q])-e,3),"Delta",mp.nstr(lag(mu,X,[p[2] for p in q])-mpf(r[3]),3),"constraint",q[0][3],"->",r[5],"top",r[6],"slope",r[7])
