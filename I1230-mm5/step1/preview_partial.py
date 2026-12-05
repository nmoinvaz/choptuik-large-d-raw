"""#1230 step 1 preview: the part of each coordinate from the blocks the ladder state carries unchanged (p1, c0, m_h);
the node blocks (p, m, c at x_J) need join_start. M 32 states are resampled to M 48 with coords.py's resample.
  python3 preview_partial.py V_D1000.json STATEDIR [--D=...]"""
import json, sys, glob, os
import mpmath as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv.append("--mutate=")
import coords as cd
mp.mp.dps = 150
V = json.load(open(sys.argv[1]))
Vm = [[mp.mpf(s) for s in row] for row in V["V"]]
M = 48
files = sorted(glob.glob(os.path.join(sys.argv[2], "D*.npz")), key=lambda s: float(os.path.basename(s)[1:-4]))
out = {}
for f in files:
    z, meta = cd.read_state(f)
    Mo = int(meta["M"])
    blocks = {"p1": z[0:Mo], "c0": z[Mo:2 * Mo], "mh": z[17 * Mo:18 * Mo]}
    par = {"p1": "odd", "c0": "even", "mh": "odd"}
    off = {"p1": 0, "c0": 1, "mh": 5}
    rs = {nm: (cd.block_resample(b, Mo, M, par[nm]) if Mo != M else b) for nm, b in blocks.items()}
    c = []
    for i in range(24):
        s = mp.mpf(0)
        for nm, b in rs.items():
            s += mp.fsum(Vm[i][off[nm] * M + j] * b[j] for j in range(M))
        c.append(s)
    out[meta["D_str"]] = dict(M=Mo, kf=meta["kfreeze"], c=[mp.nstr(x, 30) for x in c])
    print(f"D {float(meta['D_str']):7.0f} M {Mo} kf {meta['kfreeze']}: v23 {mp.nstr(c[23], 12)} v22 {mp.nstr(c[22], 12)} v21 {mp.nstr(c[21], 12)} v20 {mp.nstr(c[20], 12)} | v10 {mp.nstr(c[10], 8)} v00 {mp.nstr(c[0], 8)}", flush=True)
json.dump(out, open("preview_partial.json", "w"), indent=1)
