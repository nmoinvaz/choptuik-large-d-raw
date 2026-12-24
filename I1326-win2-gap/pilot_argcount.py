# the pilot's argcount points: M = 3 at xi1 = argv[1], batches of 6 in order of distance from the known zero,
# each batch seeded by the ones before (as argcount's count does), no --m3fix, wall bound 600 s a point
import json, sys, time
sys.path.insert(0, "D:/choptuik-gapcount/solver/inner_stokes")
import argcount as G

if __name__ == "__main__":
    r1, cache = float(sys.argv[1]), sys.argv[2]
    pts = [tuple(float(x) for x in l.split(",")) for l in open("D:/choptuik-gapcount-out/pilot/list.txt") if l.strip()]
    PROCS = int(open("D:/choptuik-gapcount-out/ac_procs").read())
    F = G.Multiplier(3, cache, PROCS, r1=r1, bounds=dict(rhs=2.4e6, wall=600.0, noise3=G.NOISE3_CAP))
    z = (2.7264758856 / 2j) * (0.0532 + 0.0041j)
    F.extra[(-1.0, -1.0)] = dict(F3re=float(z.real), F3im=float(z.imag), info=0.0)
    pts.sort(key=lambda p: (p[0] - 2.7265) ** 2 + 4 * (p[1] - 1.0156) ** 2)
    t0 = time.time()
    for i in range(0, len(pts), PROCS):
        F.raw(pts[i:i + PROCS])
        print(f"batch {i // PROCS}: {time.time() - t0:.0f} s", flush=True)
    F.close()
    n = sum(1 for p in pts if F.vals[F.key(p)] == F.vals[F.key(p)])
    print(f"ARGCOUNT r1 {r1}: {n} of {len(pts)} points valued, {time.time() - t0:.0f} s wall with {PROCS} processes")
