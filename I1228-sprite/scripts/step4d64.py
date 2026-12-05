#!/usr/bin/env python3
"""#1228 step 4d64 (the pair K 56 / K 64 in place of K 48 / K 56: every 48 -> 56 and 56 -> 64, BITS 512; printed labels K48/K56 read K 56/K 64; robust sets over the variants; frequencies; added after the greedy and exchange searches of 4/4b stalled in local optima; see REPORT.md): exhaustive search over sets by Woodbury updates. Was: step 4: design estimate of the next direct solves (rules C4a-C4v, R5 in REPORT.md). A synthetic row at a stored chain state's D, sigma 5e-20, is added to the K 56 and the K 64
fit; J = max over the fine gap grid of |K 64 - K 56|. Greedy picks, three kinds of synthetic value (P: K 56's, Q: K 64's, M: the mean).

    HP_DIR=$HOME/w1228/hp nice -n 10 ~/venv/bin/python -I step4.py OUTDIR A|B
A: the A7 rows plus the four new direct rows.  B: A plus synthetic rows at D 179.5 and D 180.0 (the two solves under way).
"""
import csv
import json
import os
import random
import subprocess
import sys
import time
from decimal import Decimal

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from flint import arb, arb_mat, ctx  # noqa: E402

import fitlib as L  # noqa: E402

out, base_name = sys.argv[1], sys.argv[2]
assert base_name in ("A", "B")
CANDS = os.environ.get("CANDS", "all")          # all: chain + T81 + unstored; stored: chain + T81 (the registered set); chain: chain only
OBJ = os.environ.get("OBJ", "J")                # J: max |K56-K48| on the fine grid; rms: its RMS
assert CANDS in ("all", "stored", "chain", "chain100") and OBJ in ("J", "rms")
TAG = ("" if CANDS == "all" else "_" + CANDS) + ("" if OBJ == "J" else "_" + OBJ)
SCORE = 2 if OBJ == "J" else 3
os.makedirs(out, exist_ok=True)
t0 = time.time()
log = open(os.path.join(out, f"step4d64_{base_name}{TAG}.out"), "w")


def P(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    log.write(s + "\n")
    log.flush()


SIG = 5e-20
NPICK = 5
R = L.R
rows = L.load_a7_rows()
recs = L.new_direct_records()
new_idx = []
for Ds, Dl, sig, path in recs:
    new_idx.append(len(rows))
    rows.append(L.make_row(Ds, Dl, sig, "direct", path, "new"))
real = {r[0]: i for r, i in zip(recs, new_idx)}                  # "150.0" -> row index


def add_row(Ds, role):
    rows.append(L.synth_row(Ds, SIG, role))
    return len(rows) - 1


pend_idx = [add_row("179.5", "pend"), add_row("180.0", "pend")]


def fmt(s):
    s = s.rstrip("0")
    return s + "0" if s.endswith(".") else s


# stored continuation states (T138-win2 pilot/chain/chain_o `anm_pin3_D*.npz`) and T81's D 73.0 and 72.8
stored = set()
for sub in ("pilot", "chain", "chain_o"):
    for f in os.listdir(os.path.join(L.RAW, "T138-win2", sub)):
        if f.startswith("anm_pin3_D") and f.endswith(".npz"):
            stored.add(fmt(f[len("anm_pin3_D"):-4]))
t81 = subprocess.run(["git", "-C", L.RAW, "ls-tree", "-r", "--name-only", "HEAD", "T81"], check=True, capture_output=True, text=True).stdout.split()
t81_states = {"73.0": "T81/conv_pin5_D73.0000_D73.000000.npz", "72.8": "T81/conv_pin7_D72.8000_D72.800000.npz"}
for k, v in t81_states.items():
    assert v in t81, v
unstored = ["68.0", "69.0", "70.0", "71.0", "72.0"]               # no stored state: a sensitivity of the optimum below the lowest state
taken = {"150.0", "187.5", "196.0", "206.0", "180.0"}
cand = []
for Ds in sorted(stored | set(t81_states) | set(unstored), key=float):
    if Ds in taken:
        continue
    kind = "chain" if Ds in stored else ("T81" if Ds in t81_states else "unstored")
    if (CANDS == "stored" and kind == "unstored") or (CANDS in ("chain", "chain100") and kind != "chain") or (CANDS == "chain100" and float(Ds) < 100):
        continue
    cand.append((Ds, kind, add_row(Ds, "cand")))
P(f"candidates {len(cand)}: stored chain states {sum(1 for c in cand if c[1] == 'chain')}, T81 {sum(1 for c in cand if c[1] == 'T81')}, unstored {sum(1 for c in cand if c[1] == 'unstored')};"
  f" excluded (direct row or under way) {sorted(taken, key=float)}")
FINE = ["67.8"] + [f"{70 + 2.5 * k:.1f}" for k in range(59)] + ["216.0"]                 # 67.8, 70, 72.5 ... 215, 216
assert FINE[-2] == "215.0", FINE[-2]
fine_idx = [add_row(Ds, "grid") for Ds in FINE]
G10 = [f"{70 + 10 * k:.1f}" for k in range(18)]
g10_idx = [add_row(Ds, "grid") for Ds in G10]
P(f"rows {len(rows)} (A7 1285 + 4 new + 2 pending + candidates + grids); loaded in {time.time() - t0:.0f} s")

BITS = 512
Bs = {K: L.Base(rows, K, BITS) for K in (56, 64)}
ctx.prec = BITS
fine_T = {K: [Bs[K].T[i] for i in fine_idx] for K in Bs}
g10_T = {K: [Bs[K].T[i] for i in g10_idx] for K in Bs}


class State:
    """the fit pair (K 56, K 64) for a list of rows added to the A7 rows; `items[K]` are the (T, sigma, y) added at order K"""

    def __init__(self, items48, items56):
        self.items = {56: list(items48), 64: list(items56)}
        self.c, self.N, self.cert = {}, {}, {}
        for K in (56, 64):
            self.c[K], self.N[K], self.cert[K] = Bs[K].solve(add=self.items[K])

    def values(self, K, Ts):
        return [Bs[K].value(self.c[K], T).mid() for T in Ts]


def row_item(K, i, y):
    return (Bs[K].T[i], rows[i].sigma, y)


def spread(st, Ts=None):
    Ts = Ts or fine_T
    v48, v56 = st.values(56, Ts[56]), st.values(64, Ts[64])
    return np.array([float(b - a) for a, b in zip(v48, v56)])


def formal(st, K, Ts, w_extra=None):
    """formal sigma (sqrt(T^T N^-1 T), under the rows' sigmas) at the grid rows Ts; with w_extra (T/sigma of one more row) by Sherman-Morrison: the sigma after adding it"""
    B = Bs[K]
    ctx.prec = BITS
    Ninv = L.mid_mat(B.inv(st.N[K]), K + 1)
    A = arb_mat([[arb(t) for t in T[:K + 1]] for T in Ts])
    G = A * Ninv
    var0 = [sum((G[j, k] * A[j, k] for k in range(K + 1)), arb(0)) for j in range(len(Ts))]
    if w_extra is None:
        return np.array([float(v.sqrt()) for v in var0])
    w = arb_mat([[arb(t) / arb(w_extra[1])] for t in w_extra[0][:K + 1]])
    u = Ninv * w
    wu = sum((w[k, 0] * u[k, 0] for k in range(K + 1)), arb(0))
    Gw = G * w
    return np.array([float((var0[j] - Gw[j, 0] * Gw[j, 0] / (1 + wu)).sqrt()) for j in range(len(Ts))])


def synth_y(variant, st, i):
    """the synthetic row's value at row i's D: K 56's (P), K 64's (Q) or their mean (M), from the current fits"""
    v48 = Bs[56].value(st.c[56], Bs[56].T[i]).mid()
    v56 = Bs[64].value(st.c[64], Bs[64].T[i]).mid()
    return {"P": v48, "Q": v56, "M": (v48 + v56) / 2}[variant]


def pending_items(st0):
    its = {56: [], 64: []}
    for i in pend_idx:
        y = synth_y("P", st0, i)
        for K in (56, 64):
            its[K].append(row_item(K, i, y))
    return its


real_items = {K: [Bs[K].item(i) for i in new_idx] for K in (56, 64)}
stA = State(real_items[56], real_items[64])
base_items = {K: list(real_items[K]) for K in (56, 64)}
if base_name == "B":
    pi = pending_items(stA)
    for K in (56, 64):
        base_items[K] += pi[K]
st_base = State(base_items[56], base_items[64])
S0 = spread(st_base)
res = dict(baseline=base_name, sigma_synthetic=SIG, fine_grid=FINE, candidates=[(c[0], c[1]) for c in cand], J0=float(np.abs(S0).max()), J0_at=FINE[int(np.abs(S0).argmax())],
           rms0=float(np.sqrt((S0 ** 2).mean())), formal0={K: float(formal(st_base, K, fine_T[K]).max()) for K in (56, 64)}, variants={}, checks={})
P(f"baseline {base_name}: J0 = max|K56-K48| on the fine grid {res['J0']:.4e} at D {res['J0_at']}; RMS {res['rms0']:.3e}; max formal sigma K48 {res['formal0'][56]:.3e}, K56 {res['formal0'][64]:.3e}")
for D10, s in zip(G10, spread(st_base, g10_T)):
    pass


S0 = spread(st_base)


S0 = spread(st_base)
cand_by = {c[0]: c for c in cand}

import itertools


S0 = spread(st_base)
cand_by = {c[0]: c for c in cand}
import itertools

cand_idx = [c[2] for c in cand]
cand_D = [c[0] for c in cand]
nC = len(cand)
sig = np.array([rows[i].sigma for i in cand_idx])


def mats(K):
    B = Bs[K]
    ctx.prec = BITS
    Ninv = L.mid_mat(B.inv(st_base.N[K]), K + 1)
    Wc = arb_mat([[arb(t) / arb(rows[i].sigma) for t in B.T[i][:K + 1]] for i in cand_idx])
    A = arb_mat([[arb(t) for t in T[:K + 1]] for T in fine_T[K]])
    X = Ninv * Wc.transpose()
    H = A * X
    G = Wc * X
    Hf = np.array([[float(H[j, c].mid()) for c in range(nC)] for j in range(len(FINE))])
    Gf = np.array([[float(G[a, b].mid()) for b in range(nC)] for a in range(nC)])
    return Hf, Gf


t1 = time.time()
M = {K: mats(K) for K in (56, 64)}
P(f"matrices built in {time.time() - t1:.0f} s; G diag range {M[64][1].diagonal().min():.2e} .. {M[64][1].diagonal().max():.2e}")
v48f = st_base.values(56, fine_T[56])
v56f = st_base.values(64, fine_T[64])
S0v = np.array([float(b - a) for a, b in zip(v48f, v56f)])
dC = np.array([float(Bs[64].value(st_base.c[64], Bs[64].T[i]) - Bs[56].value(st_base.c[56], Bs[56].T[i])) for i in cand_idx])   # K56 - K48 at each candidate D
# residuals (data - formula) / sigma of the synthetic row, per variant and order
R_ = {"P": {56: np.zeros(nC), 64: -dC / sig}, "Q": {56: dC / sig, 64: np.zeros(nC)}, "M": {56: dC / (2 * sig), 64: -dC / (2 * sig)}}
SIGN = float(os.environ.get("MUT_SIGN", "1"))        # control: -1 flips the residual's sign


def spread_sets(idx, variant):
    """|K56' - K48'| on the fine grid for each set (rows of idx), by Woodbury: dv = H[:, S] (I + G[S,S])^-1 r[S]"""
    n = idx.shape[1]
    out = np.tile(S0v, (idx.shape[0], 1))
    for K, sgn in ((64, 1), (56, -1)):
        r = R_[variant][K] * SIGN
        if not r.any():
            continue
        Hf, Gf = M[K]
        Gs = Gf[idx[:, :, None], idx[:, None, :]] + np.eye(n)
        sol = np.linalg.solve(Gs, r[idx][..., None])[..., 0]
        dv = np.einsum("jsn,sn->sj", Hf[:, idx], sol)
        out += sgn * dv
    return out


def metrics_arr(Sarr):
    a = np.abs(Sarr)
    return a.max(axis=1), np.sqrt((Sarr ** 2).mean(axis=1)), ((a / 1e-18) ** 6).mean(axis=1) ** (1 / 6) * 1e-18


# control: Woodbury against the full State solve for random sets
chk = res["checks"]
rng = random.Random(1228)
worst, worst_mut = 0.0, 1.0
for variant in "PQM":
    yv = {c[0]: synth_y(variant, st_base, c[2]) for c in cand}
    for _ in range(3):
        sel = rng.sample(range(nC), 3)
        picks = [cand_D[k] for k in sel]
        it = {K: list(base_items[K]) + [row_item(K, cand_idx[k], yv[cand_D[k]]) for k in sel] for K in (56, 64)}
        full = np.array(spread(State(it[56], it[64])))
        lin = spread_sets(np.array([sel]), variant)[0]
        worst = max(worst, float(np.abs(full - lin).max() / max(np.abs(full).max(), 1e-30)))
        SIGN_save = SIGN
        globals()["SIGN"] = -1.0
        wrong = spread_sets(np.array([sel]), variant)[0]
        globals()["SIGN"] = SIGN_save
        worst_mut = min(worst_mut, float(np.abs(full - wrong).max() / max(np.abs(full).max(), 1e-30)))
chk["C4w_woodbury_vs_full_max_rel"] = worst
chk["C4w_ok"] = worst <= 1e-6
chk["C4w_mutation_sign_flip_min_rel_change"] = worst_mut
chk["C4w_mutation_ok"] = worst_mut > 1e-3
P("checks", json.dumps(chk))


THR = [5e-20, 1e-19, 2e-19, 5e-19]                    # J thresholds: about 1, 2, 4, 10 err_sum of a direct row
res["robust"] = {}
VAR = "PQM"


def chunk_eval(idx):
    """J, RMS, L6 of every set under each variant: arrays (3, nsets)"""
    Js, Rs, Ls = [], [], []
    for v in VAR:
        J, rms, l6 = metrics_arr(spread_sets(idx, v))
        Js.append(J)
        Rs.append(rms)
        Ls.append(l6)
    return np.array(Js), np.array(Rs), np.array(Ls)


def search(n, pool):
    pool = list(pool)
    t2 = time.time()
    combos = itertools.combinations(pool, n)
    top = []
    cnt = {t: np.zeros(nC) for t in THR}
    nsets = {t: 0 for t in THR}
    tot = 0
    best_var = {v: [] for v in VAR}
    while True:
        chunk = np.array(list(itertools.islice(combos, 20000)), dtype=np.int64)
        if chunk.size == 0:
            break
        Js, Rs, Ls = chunk_eval(chunk)
        rob = Js.max(axis=0)
        tot += len(chunk)
        for t in THR:
            ok = rob <= t
            if ok.any():
                nsets[t] += int(ok.sum())
                cnt[t] += np.bincount(chunk[ok].ravel(), minlength=nC)
        k = np.argsort(rob)[:6]
        top += [(float(rob[q]), [cand_D[x] for x in chunk[q]], [float(Js[a, q]) for a in range(3)], [float(Ls[a, q]) for a in range(3)], FINE[int(np.abs(spread_sets(chunk[q:q + 1], 'P')[0]).argmax())]) for q in k]
        top = sorted(top)[:10]
        for a, v in enumerate(VAR):
            k = np.argsort(Js[a])[:3]
            best_var[v] += [(float(Js[a, q]), [cand_D[x] for x in chunk[q]]) for q in k]
            best_var[v] = sorted(best_var[v])[:5]
    freq = {str(t): dict(n_sets=nsets[t], fraction_of_all=nsets[t] / tot, top_D=[(cand_D[i], float(cnt[t][i] / max(nsets[t], 1))) for i in np.argsort(-cnt[t])[:12]] if nsets[t] else []) for t in THR}
    P(f"n={n} pool {len(pool)} sets {tot}: best robust J {top[0][0]:.3e} {top[0][1]} (J P/Q/M {top[0][2][0]:.2e}/{top[0][2][1]:.2e}/{top[0][2][2]:.2e}, at {top[0][4]}); "
      f"{nsets[THR[0]]} sets with robust J <= {THR[0]:.0e}; {time.time() - t2:.0f} s")
    return dict(top=top, best_by_variant=best_var, freq=freq, total=tot)


for n in (1, 2, 3, 4):
    res["robust"][str(n)] = search(n, range(nC))
    json.dump(res, open(os.path.join(out, f"step4d64_{base_name}{TAG}.json"), "w"), indent=1)
# 5-sets: exhaustive over a thinned pool
thin = [k for k in range(nC) if (float(cand_D[k]) < 100 and (float(cand_D[k]) in (72.8, 73.0, 74.0) or round(float(cand_D[k])) % 3 == 0)) or (100 <= float(cand_D[k]) < 150 and round(float(cand_D[k])) % 4 == 0)
        or float(cand_D[k]) >= 150 and round(float(cand_D[k]) * 2) % 20 == 0]
res["robust"]["5_thin"] = search(5, thin)
res["thin_pool"] = [cand_D[k] for k in thin]
json.dump(res, open(os.path.join(out, f"step4d64_{base_name}{TAG}.json"), "w"), indent=1)
P(f"done in {time.time() - t0:.0f} s")
