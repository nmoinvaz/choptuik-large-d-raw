"""#1230 step 1: where each frozen coordinate can be formed from a stored state.
Only p1's odd harmonics above a state's kfreeze are held values (ALGORITHM.md section 3), so the held part of coordinate i
is bounded by Cauchy-Schwarz: B_i(D) = |V_i^{p1, k > kf}| * |z^{p1, k > kf}| (harmonic coefficients in null_harm's basis at
M 48). A coordinate is used at D if B_i(D) <= THRESH (default 1e-21: a tenth of the 1e-20 coordinate target of #1230).
M 32 states have no harmonics above 31, so for them the z factor above 31 is D 1000's (an assumption, stated in the report).
  ~/venv-i1157/bin/python -I avail.py --planted=DIR --states=DIR --V=V_D1000.json [--thresh=1e-21] [--out=avail.json]
"""
import sys, json, glob, os
import numpy as np


def arg(n, d):
    return next((x.split("=", 1)[1] for x in sys.argv if x.startswith(f"--{n}=")), d)


sys.path.insert(0, os.path.abspath(arg("planted", "")))
import null_harm as nh  # noqa: E402

THRESH = float(arg("thresh", "1e-21"))
V = json.load(open(arg("V", "V_D1000.json")))
Vm = np.array([[float(x) for x in row] for row in V["V"]])
M = 48
Q, ks = nh.basis(M, nh.ODD)
files = sorted(glob.glob(os.path.join(arg("states", ""), "D*.npz")), key=lambda s: float(os.path.basename(s)[1:-4]))
Vh = np.array([Q.T @ Vm[i][0:M] for i in range(24)])
zh_all, kf_all, M_all = {}, {}, {}
for f in files:
    d = np.load(f)
    m = json.loads(str(d["meta"]))
    Mo, D = int(m["M"]), float(m["D_str"])
    parts = [np.asarray(d[k], float) for k in ("zh", "zl", "z2", "z3", "z4", "z5", "z6", "z7") if k in d]
    p1 = sum(p[:Mo] for p in parts)  # double: only the held parts' size matters here
    if Mo == M:
        zh = Q.T @ p1
    else:
        Qo, ko = nh.basis(Mo, nh.ODD)
        ho = Qo.T @ p1
        zh = np.zeros(len(ks))
        cnt = {}
        for a, k in enumerate(ko):
            j = cnt.get(k, 0); cnt[k] = j + 1
            zh[[b for b, kk in enumerate(ks) if kk == k][j]] = ho[a]
    zh_all[D], kf_all[D], M_all[D] = zh, int(m["kfreeze"]), Mo
Ds = sorted(zh_all)
ref = zh_all[1000.0]
amp31 = float(np.sqrt((ref[ks > 31] ** 2).sum()))  # D 1000's p1 amplitude above 31, the proxy for M 32 states
B = {}
for D in Ds:
    kf = kf_all[D]
    zt = zh_all[D][ks > kf]
    zn = float(np.sqrt((zt ** 2).sum()))
    if M_all[D] == 32:
        zn = max(zn, amp31)
    B[D] = [float(np.sqrt((Vh[i][ks > kf] ** 2).sum())) * zn for i in range(24)]
avail = [{str(int(D)): bool(B[D][i] <= THRESH) for D in Ds} for i in range(24)]
print(f"threshold {THRESH:g}; D 1000's p1 amplitude above 31: {amp31:.2e}")
print("B_i(D) bound for the held part of coordinate i (columns v00 v05 v10 v15 v18 v19 v20 v21 v22 v23), * = used")
for D in Ds:
    print(f"D {D:7.0f} kf {kf_all[D]} M {M_all[D]}: " + " ".join(f"{B[D][i]:.0e}{'*' if B[D][i] <= THRESH else ' '}" for i in (0, 5, 10, 15, 18, 19, 20, 21, 22, 23)))
cnt = [sum(avail[i].values()) for i in range(24)]
print("number of D used per coordinate:", cnt)
for t in (1e-19, 1e-20, 1e-21, 1e-22, 1e-23):
    print(f"  threshold {t:g}: D used per coordinate " + " ".join(str(sum(B[D][i] <= t for D in Ds)) for i in range(24)))
json.dump(dict(thresh=THRESH, Ds=[int(D) for D in Ds], kfreeze={str(int(D)): kf_all[D] for D in Ds}, M={str(int(D)): M_all[D] for D in Ds},
               B={str(int(D)): B[D] for D in Ds}, avail=avail, count=cnt, amp31=amp31), open(arg("out", "avail.json"), "w"), indent=0)
