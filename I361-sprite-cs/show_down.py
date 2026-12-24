import csv,collections,sys
st={float(r['D']):float(r['Delta'][:20]) for r in csv.DictReader(open('/home/sprite/out361cs/Dstored.csv'))}
rows=list(csv.reader(open('/home/sprite/out361cs/finite_down.csv')))[1:]
by=collections.defaultdict(dict)
for r in rows:
    try: D=float(r[0])
    except: continue
    by[D][(int(r[1]),int(r[2]))]=(float(r[3]),r[4],float(r[7]))
keys=sorted({k for v in by.values() for k in v})
print("D", keys)
for D in sorted(by,reverse=True):
    s=st.get(D)
    print("%8.3f"%D, " ".join(("%+.1e"%(by[D][k][0]-s) if (k in by[D] and s) else "   -    ") for k in keys), " eps/R2 %.2f"%[v[2] for v in by[D].values()][0])
