#!/usr/bin/env python3
"""#1228 step 4b (added after the greedy on J stalled on a plateau; see REPORT.md): joint search with the L6 score. Was: step 4: design estimate of the next direct solves (rules C4a-C4v, R5 in REPORT.md). A synthetic row at a stored chain state's D, sigma 5e-20, is added to the K 48 and the K 56
fit; J = max over the fine gap grid of |K 56 - K 48|. Greedy picks, three kinds of synthetic value (P: K 48's, Q: K 56's, M: the mean).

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
assert CANDS in ("all", "stored", "chain") and OBJ in ("J", "rms")
TAG = ("" if CANDS == "all" else "_" + CANDS) + ("" if OBJ == "J" else "_" + OBJ)
SCORE = 2 if OBJ == "J" else 3
os.makedirs(out, exist_ok=True)
t0 = time.time()
log = open(os.path.join(out, f"step4b_{base_name}{TAG}_{os.environ.get('VARIANTS', 'PQM')}.out"), "w")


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
    if (CANDS == "stored" and kind == "unstored") or (CANDS == "chain" and kind != "chain"):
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

BITS = 256
Bs = {K: L.Base(rows, K, BITS) for K in (48, 56)}
ctx.prec = BITS
fine_T = {K: [Bs[K].T[i] for i in fine_idx] for K in Bs}
g10_T = {K: [Bs[K].T[i] for i in g10_idx] for K in Bs}


class State:
    """the fit pair (K 48, K 56) for a list of rows added to the A7 rows; `items[K]` are the (T, sigma, y) added at order K"""

    def __init__(self, items48, items56):
        self.items = {48: list(items48), 56: list(items56)}
        self.c, self.N, self.cert = {}, {}, {}
        for K in (48, 56):
            self.c[K], self.N[K], self.cert[K] = Bs[K].solve(add=self.items[K])

    def values(self, K, Ts):
        return [Bs[K].value(self.c[K], T).mid() for T in Ts]


def row_item(K, i, y):
    return (Bs[K].T[i], rows[i].sigma, y)


def spread(st, Ts=None):
    Ts = Ts or fine_T
    v48, v56 = st.values(48, Ts[48]), st.values(56, Ts[56])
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
    """the synthetic row's value at row i's D: K 48's (P), K 56's (Q) or their mean (M), from the current fits"""
    v48 = Bs[48].value(st.c[48], Bs[48].T[i]).mid()
    v56 = Bs[56].value(st.c[56], Bs[56].T[i]).mid()
    return {"P": v48, "Q": v56, "M": (v48 + v56) / 2}[variant]


def pending_items(st0):
    its = {48: [], 56: []}
    for i in pend_idx:
        y = synth_y("P", st0, i)
        for K in (48, 56):
            its[K].append(row_item(K, i, y))
    return its


real_items = {K: [Bs[K].item(i) for i in new_idx] for K in (48, 56)}
stA = State(real_items[48], real_items[56])
base_items = {K: list(real_items[K]) for K in (48, 56)}
if base_name == "B":
    pi = pending_items(stA)
    for K in (48, 56):
        base_items[K] += pi[K]
st_base = State(base_items[48], base_items[56])
S0 = spread(st_base)
res = dict(baseline=base_name, sigma_synthetic=SIG, fine_grid=FINE, candidates=[(c[0], c[1]) for c in cand], J0=float(np.abs(S0).max()), J0_at=FINE[int(np.abs(S0).argmax())],
           rms0=float(np.sqrt((S0 ** 2).mean())), formal0={K: float(formal(st_base, K, fine_T[K]).max()) for K in (48, 56)}, variants={}, checks={})
P(f"baseline {base_name}: J0 = max|K56-K48| on the fine grid {res['J0']:.4e} at D {res['J0_at']}; RMS {res['rms0']:.3e}; max formal sigma K48 {res['formal0'][48]:.3e}, K56 {res['formal0'][56]:.3e}")
for D10, s in zip(G10, spread(st_base, g10_T)):
    pass


S0 = spread(st_base)

VARIANTS = os.environ.get("VARIANTS", "PQM")
NS_SWEEP = int(os.environ.get("SWEEPS", "2"))
SIZES = [int(x) for x in os.environ.get("SIZES", "3,4,5").split(",")]
cand_by = {c[0]: c for c in cand}


def metrics(S):
    a = np.abs(S) / 1e-18
    return dict(J=float(np.abs(S).max()), rms=float(np.sqrt((S ** 2).mean())), l6=float(((a ** 6).mean()) ** (1 / 6) * 1e-18), at=FINE[int(np.abs(S).argmax())])


def yvals(variant):
    """the synthetic value at each candidate, fixed from the baseline fits (order independent)"""
    return {c[0]: synth_y(variant, st_base, c[2]) for c in cand}


def state_for(picks, yv):
    it = {K: list(base_items[K]) + [row_item(K, cand_by[d][2], yv[d]) for d in picks] for K in (48, 56)}
    return State(it[48], it[56])


def score_of(picks, yv, key="l6"):
    m = metrics(spread(state_for(picks, yv)))
    return m[key], m


def greedy(n, yv, key="l6", start=()):
    picks = list(start)
    for _ in range(n - len(picks)):
        best = min(((score_of(picks + [c[0]], yv, key)[0], c[0]) for c in cand if c[0] not in picks))
        picks.append(best[1])
    return picks


def exchange(picks, yv, key="l6"):
    picks = list(picks)
    cur = score_of(picks, yv, key)[0]
    for sweep in range(NS_SWEEP):
        changed = False
        for p in range(len(picks)):
            rest = picks[:p] + picks[p + 1:]
            best = min(((score_of(rest + [c[0]], yv, key)[0], c[0]) for c in cand if c[0] not in rest))
            if best[0] < cur * (1 - 1e-9) and best[1] != picks[p]:
                picks[p], cur, changed = best[1], best[0], True
        if not changed:
            break
    return picks, cur


def order_within(picks, yv, key="l6"):
    left, out_, cur = list(picks), [], []
    while left:
        best = min((score_of(cur + [d], yv, key)[0], d) for d in left)
        out_.append(best[1])
        cur.append(best[1])
        left.remove(best[1])
    return out_


t1 = time.time()
m0 = metrics(S0)
P(f"baseline {base_name}: J {m0['J']:.3e} (at {m0['at']}), RMS {m0['rms']:.3e}, L6 {m0['l6']:.3e}")
res["joint"] = {}
for variant in VARIANTS:
    yv = yvals(variant)
    res["joint"][variant] = {}
    for n in SIZES:
        g = greedy(n, yv)
        x, sx = exchange(g, yv)
        xo = order_within(x, yv)
        row = {}
        for name, picks in (("greedy", g), ("exchange", xo)):
            sc, m = score_of(picks, yv)
            S = spread(state_for(picks, yv))
            row[name] = dict(picks=picks, kinds=[cand_by[d][1] for d in picks], metrics=m, grid10_spread=[float(v) for v in spread(state_for(picks, yv), g10_T)],
                             after_each=[score_of(picks[:k + 1], yv)[1] for k in range(len(picks))])
        res["joint"][variant][str(n)] = row
        P(f"[{variant}] n={n}: greedy {g} L6 {row['greedy']['metrics']['l6']:.3e} J {row['greedy']['metrics']['J']:.3e} (at {row['greedy']['metrics']['at']}); "
          f"exchange {xo} L6 {row['exchange']['metrics']['l6']:.3e} J {row['exchange']['metrics']['J']:.3e} RMS {row['exchange']['metrics']['rms']:.3e} (at {row['exchange']['metrics']['at']}); {time.time() - t1:.0f} s")
        json.dump(res, open(os.path.join(out, f"step4b_{base_name}{TAG}_{VARIANTS}.json"), "w"), indent=1)
P(f"done in {time.time() - t0:.0f} s")
