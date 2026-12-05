#!/usr/bin/env python3
"""Bar 6a (and 15's hat) of the D 50000 h17 rehearsal (README.md): a state's harmonic K against the k* harmonic K and the hat,
relative, in the refit's measure (moved_flags.rel: the 2-vector (a, b) distance over the truth's norm, both times sqrt(n)).

    python3 -I score_hats.py HP K STATE KSTAR_STATE HATS.csv [--mutate=state]

STATE is the re-converged state (the start of release_ls) or a released one. The CSV row is kind heldout, target_D 50000, k K.
A state that holds the hat exactly reads its distance to the hat as ~1e-60 and to k* as the CSV's truth_err (checked to 1e-4).
--mutate=state moves the state's a by 5 eps |c| before the comparison; the verdict must then read MISS (exit 1)."""
import csv
import json
import sys

import mpmath as mp
import numpy as np

args = [a for a in sys.argv[1:] if not a.startswith("--")]
hp, K, st_path, ks_path, csv_path = args[0], int(args[1]), args[2], args[3], args[4]
sys.path.insert(0, hp)
from moved_flags import rel  # noqa: E402
from patch_hats_check import basis, harmonics  # noqa: E402

mp.mp.dps = 160
mutate = "--mutate=state" in sys.argv[1:]


def ab(path):
    z = np.load(path)
    meta = json.loads(str(z["meta"]))
    M = int(meta["M"])
    th, A = basis(M)
    n = mp.mpf(meta["D_str"]) - 2
    a, b = harmonics(z, M, A)[K]
    s = mp.sqrt(n)
    return (a * s, b * s)


rows = [r for r in csv.DictReader(open(csv_path)) if r["kind"] == "heldout" and r["k"] == str(K) and r["target_D"] == "50000"]
assert len(rows) == 1, len(rows)
r = rows[0]
hat = (mp.mpf(r["a_hat_sqrt_n"]), mp.mpf(r["b_hat_sqrt_n"]))
eps = mp.mpf(r["eps"])
st, ks = ab(st_path), ab(ks_path)
c = mp.sqrt(ks[0] ** 2 + ks[1] ** 2)
if mutate:
    st = (st[0] + 5 * eps * c, st[1])
d = {"hat vs k*": rel(hat, ks), "state vs hat": rel(st, hat), "state vs k*": rel(st, ks)}
print(f"D 50000 h{K}, eps (stated) {mp.nstr(eps, 6)}, CSV truth_err {r['truth_err']}" + ("   [MUTATED: state a + 5 eps |c|]" if mutate else ""))
for k, v in d.items():
    print(f"  {k:<14} {mp.nstr(v, 6):>12}  = {mp.nstr(v / eps, 4):>8} eps")
e = d["state vs k*"]
verdict = "HIT" if e <= eps else "WATCH" if e <= 3 * eps else "MISS"
print(f"h{K} state vs k* {mp.nstr(e, 6)} against eps {mp.nstr(eps, 6)}: {verdict}")
chk = abs(d["hat vs k*"] - mp.mpf(r["truth_err"])) / mp.mpf(r["truth_err"])
print(f"check: hat vs k* here against the CSV's truth_err: {mp.nstr(chk, 3)} relative " + ("ok" if chk < 1e-4 else "FAIL"))
sys.exit(0 if verdict == "HIT" and chk < 1e-4 else 1)
