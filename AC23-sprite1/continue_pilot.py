"""Pilot continuation in D of the two non-explicit alpha = 2 profiles, D = 3 -> DMAX by steps H, each step at
110 bits (X 13) and 150 bits (X 14), as ks_profile2.py. Predictor: zeroth order at the first step, then linear
extrapolation of (ln z, A) in D. Output: one json line per step with both precisions' z and their relative difference
(that difference is the agreement of two precisions, not an enclosure).
   python3 continue_pilot.py PROFILE(2|3) DMAX H OUT.jsonl"""
import sys, json, time
sys.path.insert(0, '/home/sprite/wac23/solver/harmony/brownian')
import flint
from flint import arb
import sp_bvp2 as B
prof, DMAX, H, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
z0, A0 = {'2': ('2300', '1.6'), '3': ('150000', '1.3')}[prof]
cfg = ((110, '13'), (150, '14'))
hist = []   # (D, ln z, A) from the 150-bit solves
D = 3.0
state = {}
for prec, X in cfg:
    flint.ctx.prec = prec
    tol = arb(2)**(-prec + 20)
    P = B.Prob('3', X, '2', 26)
    z, A = B.z_of_alpha(P, arb(2), arb(A0), arb(z0), tol)
    state[prec] = (z, A)
hist.append((3.0, state[150][0].log(), state[150][1]))
n = 0
while D < DMAX - 1e-9:
    D = round(D + H, 6)
    Ds = repr(D)
    t = time.time()
    if len(hist) >= 2:
        (Da, la, Aa), (Db, lb, Ab) = hist[-2], hist[-1]
        w = arb(D - Db)/arb(Db - Da)
        lz, Ag = lb + (lb - la)*w, Ab + (Ab - Aa)*w
    else:
        lz, Ag = hist[-1][1], hist[-1][2]
    zg = lz.exp()
    res = {}
    for prec, X in cfg:
        flint.ctx.prec = prec
        tol = arb(2)**(-prec + 20)
        P = B.Prob(Ds, X, '2', 26)
        z, A = B.z_of_alpha(P, arb(2), arb(str(Ag.mid().str(30, radius=False))), arb(str(zg.mid().str(30, radius=False))), tol)
        res[prec] = (z, A)
    flint.ctx.prec = 150
    rel = abs(res[110][0] - res[150][0])/res[150][0]
    hist.append((D, res[150][0].log(), res[150][1]))
    rec = dict(profile=prof, D=Ds, z110=res[110][0].str(25, radius=False), z150=res[150][0].str(25, radius=False),
               A150=res[150][1].str(15, radius=False), rel_diff_110_150=rel.str(3, radius=False),
               z_pred=zg.str(8, radius=False), secs=round(time.time() - t, 1))
    print(json.dumps(rec), flush=True)
    with open(out, 'a') as fh:
        fh.write(json.dumps(rec) + '\n')
