"""fd_station.py S OUT STOPS...: the FD point p^ + S delta T e_5 (the stored 60-digit p of fd/M5_k5_s{S}.json) integrated as in
certify_M_lohner.numerics_run (N, tol of numerics_point), stopped at each station LEG:T (T a float hex-exact grid value; the
step is clamped to land on it). Writes y and the first variation in the chart (Wm T) at each station."""
import sys, json, time
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
import numpy as np
from flint import acb, arb, acb_mat, ctx
import certify_M as CM, certify_M_sys as CS, certify_M_lohner as CL, certify_M2_fd as FD, la
import validated_int as VI
S, out, cfile = int(sys.argv[1]), sys.argv[2], sys.argv[3]
stops = [(int(a.split(":")[0]), float(a.split(":")[1])) for a in sys.argv[4:]]
M = 5; m = 6
ctx.prec = CM.PREC
s = CS.SysM(M)
st = json.load(open(cfile))["stations"][0]
def pz(x):
    a_, b_ = x.split(","); return acb(arb(a_), arb(b_))
y = [pz(x) for x in st["y"]]
n = len(y)
W = acb_mat([[pz(st["W"][i][j]) for j in range(m)] for i in range(n)])
path = CM.path_for(M)
sys_ = s; N, tol = CM.NUM_N, CM.NUM_TOL
nd = sys_.nd
ps = None
res, t0 = [], time.time()
for kleg, leg in enumerate(CS.legs_for(path)):
    if kleg < st['leg'] + 1:
        continue
    t, ns = 0.0, 0
    ts = sorted(t_ for (k_, t_) in stops if k_ == kleg)
    if not ts and kleg > max([k_ for (k_, _) in stops]):
        break
    while t < 1.0:
        nxt = [x for x in ts if x > t]
        if not nxt and kleg >= max(k_ for (k_, _) in stops):
            break
        Ys, ctxs = CL.taylor_Y(sys_, leg, acb(t), y, N)
        cs = [Y.coeffs() for Y in Ys[:nd]]
        def cmax(k):
            return max(float(abs(c[k]).mid()) if k < len(c) else 0.0 for c in cs) + 1e-300
        ymax = max(1.0, max(float(abs(c[0]).mid()) for c in cs))
        h = min(la.fpow(tol * ymax / cmax(N), 1.0 / N), la.fpow(tol * ymax / cmax(N - 1), 1.0 / (N - 1)), 1.0 - t)
        Vk, A0 = CL.taylor_V_cols(sys_, ctxs, N, W, with_A0=True)
        h = min(h, CL.NUM_RATE / A0)
        for j in range(m):
            wj = max(float(abs(W[i, j]).mid()) for i in range(n)) + 1e-300
            for k in (N - 1, N):
                ck = max(float(abs(Vk[k][i, j]).mid()) for i in range(n)) / wj + 1e-300
                h = min(h, la.fpow(tol / ck, 1.0 / k))
        g40 = 2.0 ** -40
        h = min(max(int(h / g40), 1) * g40, 1.0 - t)
        if nxt:
            h = min(h, nxt[0] - t)
        hh = acb(h)
        y = [acb(VI.evalpoly(Ys[i], hh, N).mid()) for i in range(nd)] + y[nd:]
        Wn = Vk[N]
        for k in range(N - 1, -1, -1):
            Wn = Wn * hh + Vk[k]
        W = acb_mat([[acb(Wn[i, j].mid()) for j in range(m)] for i in range(n)])
        t += h; ns += 1
        if nxt and t == nxt[0]:
            res.append({"leg": kleg, "t": t, "steps_leg": ns, "y": [str(z.real.str(50, radius=False)) + "," + str(z.imag.str(50, radius=False)) for z in y],
                        "W": [[str(W[i, j].real.str(50, radius=False)) + "," + str(W[i, j].imag.str(50, radius=False)) for j in range(m)] for i in range(n)],
                        "sec": time.time() - t0})
            print(f"station leg {kleg} t {t} after {ns} steps in this leg, {time.time()-t0:.0f} s", flush=True)
    if kleg >= max(k_ for (k_, _) in stops):
        break
json.dump({"s": S, "from": cfile, "stations": res}, open(out, "w"))
