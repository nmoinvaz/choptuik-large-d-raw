from cutlib import *
ms=load_ms(); F=ms.fld(os.path.expanduser("~/in361b/centre_36_m131.json"))
J,N=80,121
t=time.time(); C,D,s=matrices(ms,F,J,N); print("matrices",time.time()-t, C.shape,flush=True)
A=Afun(C,D,F["om"]); Ms={}
for K in (100,200,400):
    t=time.time(); Ms[K]=monodromy(A,K); print(K,time.time()-t,flush=True)
nr=lambda X:np.linalg.norm(X,2)
print("|M|",nr(Ms[400]),"d(100,200)",nr(Ms[100]-Ms[200]),"d(200,400)",nr(Ms[200]-Ms[400]))
R=Ms[400]+(Ms[400]-Ms[200])/15; R2=Ms[200]+(Ms[200]-Ms[100])/15; print("rich d",nr(R-R2))
