import sys, time, os
sys.argv=['x','--raw',os.path.expanduser('~/raw1206b')]
sys.path.insert(0,os.path.expanduser('~/w1206b/hp'))
import formula_cut_lowD as L
t=time.time(); rows,_=L.build_rows(L.raw_dir()); print('rows',time.time()-t, flush=True)
import pickle
dref,E=L.ladder()
for ns,K,bits in ((-18.2,56,384),(-18.2,56,1024),(-18.2,72,1024)):
    t=time.time(); c=L.Cell(rows,ns,K,bits); t1=time.time()-t
    st=c.stats(dref,E); print(ns,K,bits,'cell',t1,'stats',time.time()-t-t1,c.ok, {k:(v if not hasattr(v,'mid') else float(v)) for k,v in st.items() if k in('z_ho10','z_ho4','z_hod','max_r','ddinf','D_max_r')}, flush=True)
