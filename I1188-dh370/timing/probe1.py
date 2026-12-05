"""time one residual call of the mp inner solve at a float64 record's point, for the run-time prediction of value_mp check1"""
import json, sys, time
sys.path.insert(0, "/home/nathan/Source/choptuik-1188/solver/inner_stokes")
import mpmath as mp
import inner_mp as IM

line, dps, order, margin = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
r = [json.loads(l) for l in open("/home/nathan/Source/i1188-dh370-work/points_M3_r0.17.jsonl") if l.strip()][line - 1]
mp.mp.dps = dps
v = [-2 * mp.mpf(str(r["F3im"])), 2 * mp.mpf(str(r["F3re"]))]
t0 = time.time()
out = IM.residual_demixed([str(r["A"]), str(r["wf"])] + v, 3, "0.17", p=order, margin=margin)
info = out[1]
print(json.dumps(dict(line=line, A=r["A"], wf=r["wf"], dps=dps, order=order, margin=margin, seconds=round(time.time() - t0, 1),
                      steps=int(info["steps"]), maxr=mp.nstr(max(abs(x) for x in out[0][2:]), 3), ymax=float(info["ymax"]))), flush=True)
