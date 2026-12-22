# throwaway driver: dumps the tuned tables (x, s, g) and the exact increments, for route3_late.py's analysis
import sys, json, time
sys.path.insert(0, "/home/sprite/w361f/solver/proof")
import mpmath as mp
import route3_tuned as RT
K, J, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
t0 = time.time()
mp.mp.dps = 60
A = RT.Seq(1.0, K, J, prec=640, dps=60, fit="phys")
A.run(verbose=False)
print(f"[{time.time()-t0:.0f}s] expansion", flush=True)
H = A.H
cs = lambda z: [mp.nstr(RT.AF.to_mp(z).real, 45), mp.nstr(RT.AF.to_mp(z).imag, 45)]
rec = {"K": K, "J": J, "w": mp.nstr(A.wmp, 50)}
rec["x"] = {m: [cs(row[H + m]) for row in A.d[m]] for m in range(1, K + 1, 2) if m in A.d}
rec["s"] = {m: [cs(row[H + m]) for row in A.s[m]] for m in range(1, K - 1, 2) if m in A.s}
rec["g"] = {k: [cs(row[H + k]) for row in A.g[k]] for k in range(2, K, 2) if k in A.g}
rec["dR"] = {}
for nu in range(3, K + 1, 2):
    ys, invK, errs = A.R_seq(nu, nu)
    inc = [(ys[j - 1] - ys[j - 2]) * invK for j in range(2, len(ys) + 1)]   # index j-2 -> DR_j/K for j = 2..J-1
    rec["dR"][nu] = [[mp.nstr(z.real, 45), mp.nstr(z.imag, 45)] for z in inc]
    print(f"[{time.time()-t0:.0f}s] dR nu={nu}", flush=True)
json.dump(rec, open(out, "w"))
print("done", flush=True)
