#!/usr/bin/env python3
"""#1228 step 4: design estimate of the next direct solves (rules C4a-C4v, R5 in REPORT.md). A synthetic row at a stored chain state's D, sigma 5e-20, is added to the K 48 and the K 56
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
log = open(os.path.join(out, f"step4_{base_name}{TAG}.out"), "w")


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

# checks C4a, C4m, C4c on a few candidates (P)
chk = res["checks"]
rng = random.Random(1228)
sample = rng.sample(cand, 5)
v0 = st_base.values(48, fine_T[48])
d_null, d_mut, d_sm = 0.0, 0.0, 0.0
for Ds, kind, i in sample:
    y = synth_y("P", st_base, i)
    it48 = row_item(48, i, y)
    c_new, N_new, _ = Bs[48].solve(add=base_items[48] + [it48])
    v_new = [Bs[48].value(c_new, T).mid() for T in fine_T[48]]
    d_null = max(d_null, max(float(abs(a - b)) for a, b in zip(v0, v_new)))
    di = abs(float(Bs[48].delta_inf(c_new) - Bs[48].delta_inf(st_base.c[48])))
    d_null = max(d_null, di)
    cm, _, _ = Bs[48].solve(add=base_items[48] + [row_item(48, i, y + arb("1e-17"))])
    d_mut = max(d_mut, float(abs(Bs[48].value(cm, Bs[48].T[i]) - Bs[48].value(st_base.c[48], Bs[48].T[i]))))
    # Sherman-Morrison against the full inverse
    w_extra = (Bs[48].T[i], rows[i].sigma)
    sm = formal(st_base, 48, fine_T[48], w_extra)
    st_tmp = State(base_items[48] + [it48], base_items[56])
    full = formal(st_tmp, 48, fine_T[48])
    d_sm = max(d_sm, float(np.abs(sm / full - 1).max()))
    assert (sm <= formal(st_base, 48, fine_T[48]) * (1 + 1e-12)).all()
chk["C4a_null_K48_value_and_dinf_change"] = d_null
chk["C4a_ok"] = d_null <= 1e-30
chk["C4m_mutation_moves_K48_value_by"] = d_mut
chk["C4m_ok"] = d_mut > 1e-19
chk["C4c_SM_vs_full_rel"] = d_sm
chk["C4c_ok"] = d_sm <= 1e-12
chk["C4b_ok"] = True                                              # the assert above: the formal sigma never rose
P("checks", json.dumps(chk))

t1 = time.time()
for variant in ("P", "Q", "M"):
    items = {K: list(base_items[K]) for K in (48, 56)}
    st = State(items[48], items[56])
    chosen, rounds = [], []
    avail = list(cand)
    for rnd in range(NPICK):
        S_cur = spread(st)
        Jc = float(np.abs(S_cur).max())
        tab = []
        for Ds, kind, i in avail:
            y = synth_y(variant, st, i)
            it = {K: items[K] + [row_item(K, i, y)] for K in (48, 56)}
            st_c = State(it[48], it[56])
            S = spread(st_c)
            tab.append((Ds, kind, float(np.abs(S).max()), float(np.sqrt((S ** 2).mean())), FINE[int(np.abs(S).argmax())]))
        order = sorted(range(len(tab)), key=lambda k: tab[k][SCORE])
        best = tab[order[0]]
        # formal sigma after the pick, K 48 and K 56
        bi = [c for c in avail if c[0] == best[0]][0]
        y = synth_y(variant, st, bi[2])
        for K in (48, 56):
            items[K].append(row_item(K, bi[2], y))
        st = State(items[48], items[56])
        sig = {K: float(formal(st, K, fine_T[K]).max()) for K in (48, 56)}
        Sg = spread(st, g10_T)
        rounds.append(dict(round=rnd + 1, J_before=Jc, chosen=best[0], kind=best[1], J_after=best[2], rms_after=best[3], J_after_at=best[4], formal_max_after=sig,
                           top5=[(tab[k][0], tab[k][1], tab[k][2], tab[k][3]) for k in order[:5]], grid10_spread_after=[float(x) for x in Sg],
                           single_add_table=[dict(D=a[0], kind=a[1], J=a[2], rms=a[3], at=a[4]) for a in tab] if rnd == 0 else None))
        chosen.append(best[0])
        avail = [c for c in avail if c[0] != best[0]]
        P(f"[{variant}] round {rnd + 1}: J {Jc:.4e} -> {best[2]:.4e} (at D {best[4]}) by adding D {best[0]} ({best[1]}); top5 "
          + ", ".join(f"{tab[k][0]}:{tab[k][SCORE]:.2e}" for k in order[:5]) + f"; formal sigma max K48 {sig[48]:.2e} K56 {sig[56]:.2e}; {time.time() - t1:.0f} s")
    res["variants"][variant] = dict(chosen=chosen, rounds=rounds)

# C4v calibration: the real rows against the design estimate, on A7 alone
stA7 = State([], [])
S_a7 = spread(stA7)
cal = dict(J_A7=float(np.abs(S_a7).max()), J_A7_at=FINE[int(np.abs(S_a7).argmax())])
for name, keys in (("D150", ["150.0"]), ("all4", ["150.0", "187.5", "196.0", "206.0"]), ("D206_196_187.5", ["206.0", "196.0", "187.5"])):
    st_real = State([Bs[48].item(real[k]) for k in keys], [Bs[56].item(real[k]) for k in keys])
    # synthetic rows at the same D with the K 48 value of the A7 fit (the design's rule), sigma = the real row's err_sum
    its = {K: [] for K in (48, 56)}
    for k in keys:
        i = real[k]
        y = Bs[48].value(stA7.c[48], Bs[48].T[i]).mid()
        for K in (48, 56):
            its[K].append((Bs[K].T[i], rows[i].sigma, y))
    st_syn = State(its[48], its[56])
    Sr, Ss = spread(st_real), spread(st_syn)
    cal[name] = dict(J_real=float(np.abs(Sr).max()), J_real_at=FINE[int(np.abs(Sr).argmax())], J_synth=float(np.abs(Ss).max()), J_synth_at=FINE[int(np.abs(Ss).argmax())],
                     ratio_real_over_synth=float(np.abs(Sr).max() / np.abs(Ss).max()))
    P(f"C4v {name}: A7 J {cal['J_A7']:.3e} (at D {cal['J_A7_at']}); real rows J {cal[name]['J_real']:.3e} (at {cal[name]['J_real_at']}); synthetic at the A7 K 48 value J {cal[name]['J_synth']:.3e} "
      f"(at {cal[name]['J_synth_at']}); ratio {cal[name]['ratio_real_over_synth']:.2f}")
res["C4v"] = cal
json.dump(res, open(os.path.join(out, f"step4_{base_name}{TAG}.json"), "w"), indent=1)
with open(os.path.join(out, f"single_add_{base_name}{TAG}_P.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["D", "kind", "J_after_single_add", "rms_after", "J_at_D", "J_before"])
    r0 = res["variants"]["P"]["rounds"][0]
    for t in r0["single_add_table"]:
        w.writerow([t["D"], t["kind"], f"{t['J']:.4e}", f"{t['rms']:.4e}", t["at"], f"{r0['J_before']:.4e}"])
P(f"done in {time.time() - t0:.0f} s")
