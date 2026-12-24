"""max |F| at one state and one set of tail ratios over M, hmob and ks: STATE RATIOS.json D KF M:HMOB:KS ..."""
import json, sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp, numpy as np
from form_s import resample_s
from ladder_reduce import C
from ladder_solve import setup
from octo_corrector import load_o
mp.mp.dps = 60
z8, meta = load_o(sys.argv[1])
D, kf = sys.argv[3], int(sys.argv[4])
ratios = json.load(open(sys.argv[2]))[D]
K, M0 = len(meta["nodes"]), int(meta["M"])
for spec in sys.argv[5:]:
    M, mob, ks = (float(v) for v in spec.split(":"))
    M, ks = int(M), int(ks)
    y = resample_s(z8, M0, M, K) if M != M0 else z8
    z = [C(np.array(v)) for v in y[:4]]
    c = setup(dict(meta, M=M, hmob=mob), D, kf, ks, 1, z[0])
    c.tie_tail({int(n): complex(*v) for n, v in ratios.items() if int(n) > kf})
    f = np.abs(np.asarray(c.F(z)[0]))
    head = f[:2 * M].max()
    node = [f[2 * M + 3 * M * i:2 * M + 3 * M * (i + 1)].max() for i in range(K)]
    mh = f[2 * M + 3 * M * K:3 * M * (K + 1)].max()
    print(f"M {M} hmob {mob:g} ks {ks}: max |F| {f.max():.1e}; p1 c0 rows {head:.1e}; nodes " + " ".join(f"{v:.0e}" for v in node) + f"; horizon {mh:.1e}", flush=True)
