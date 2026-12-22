import sys, time
sys.path.insert(0, "/Users/nathan/Source/choptuik-1206r/hp")
import formula_cut_i1206r as X
import formula_cut_lowD as L
t=time.time()
rows = X.build(L.raw_dir())
print("rows", len(rows), {k: sum(1 for r in rows if r.role==k) for k in ("fit","ho3","new12","hod")}, time.time()-t, flush=True)
dref,E = L.ladder()
for ns,K in ((-14.0,64),(-14.0,88)):
    t=time.time(); c = X.Cell2(rows, ns, K); s=c.stats(dref,E)
    print(ns,K,"max_r %.3g z ho3 %.3g new12 %.3g hod %.3g"%(s['max_r'],s['z_ho3'],s['z_new12'],s['z_hod']), "d3", s['d3'].mid().str(8,radius=False), "time %.0f s"%(time.time()-t), flush=True)
