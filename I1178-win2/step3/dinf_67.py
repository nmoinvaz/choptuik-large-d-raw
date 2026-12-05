# dinf_67.py: dinf_budget's grid with the data snapshot extended from D 61.03 to 67.7671 (the dd rows of delta_dd.csv), nothing else changed
import sys, time
sys.path.insert(0, 'D:/choptuik-i1178g/hp')
import mpmath as mp
import dinf_budget as B
B.DSNAP = 67.7671
T0 = time.time()
pts, allD = B.load_snapshot()
print(len(allD), 'points, D', allD[0], '..', allD[-1], flush=True)
rows = B.grid(pts, allD, T0, dmaxes=(45, 60.1, 61.03, 67.7671))
for label, sel in (("D <= 60.1", lambda r: r[0] == 60.1), ("D <= 61.03", lambda r: r[0] == 61.03), ("D <= 67.7671", lambda r: r[0] == 67.7671),
                   ("D <= 67.7671, cleaned", lambda r: r[0] == 67.7671 and r[2]), ("D <= 67.7671, model 1/D", lambda r: r[0] == 67.7671 and r[3] == '1/D'),
                   ("D <= 67.7671, model 1/n", lambda r: r[0] == 67.7671 and r[3] == '1/n')):
    L = [r[5] for r in rows if r[7] and sel(r)]
    if L:
        print(f"{label:28s} {len(L):3d} fits: {mp.nstr(min(L), 10)} .. {mp.nstr(max(L), 10)} spread {mp.nstr(max(L) - min(L), 2)} centre {mp.nstr((max(L) + min(L)) / 2, 10)}", flush=True)
