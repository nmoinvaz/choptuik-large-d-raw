import sys, json, time
ARGS = list(sys.argv)
sys.path.insert(0,'REVIEW_OUT/scratch')
import mpmath as mp
import track
sh = track.sh
dps = int(ARGS[1]); p = int(ARGS[2]); NT = int(ARGS[3]); ks = [int(x) for x in ARGS[4].split(',')]
sh.configure("7/5", dps, p, NT)
mp.mp.dps = dps
rs = mp.mpf(json.load(open('REVIEW_OUT/runs/my_rstar.json'))['rstar'])
out = []
for k in ks:
    for sgn in (-1, +1):
        t = time.time()
        d = sgn*mp.mpf(10)**(-k)
        cls, steps, Smax, Tat, end = track.run_track(rs + d)
        print(f"k={k:2d} sign {sgn:+d}: class {cls:4s} steps {steps:6d} S_max {mp.nstr(Smax,6):>12s} at T {mp.nstr(Tat,6):>10s}  S_max*|d|^(1/3) = {mp.nstr(Smax*abs(d)**(mp.mpf(1)/3),6)}  end (W,Z) {mp.nstr(end[0],5)}, {mp.nstr(end[1],5)} [{time.time()-t:.0f}s]", flush=True)
