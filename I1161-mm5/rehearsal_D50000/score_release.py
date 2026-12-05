#!/usr/bin/env python3
"""Bar 5d of the D 50000 rehearsal (README.md): the released h15 against the k* h15, relative, in the refit's measure
(moved_flags.rel: the 2-vector (a, b) distance over the truth's norm, both times sqrt(n)).

    python3 score_release.py HP RELEASED KSTAR_STATE START_STATE HATS.csv [--mutate=released]

HP is the code checkout's hp/ (moved_flags.py, patch_hats_check.py). States are read by patch_hats_check.harmonics (a linear
solve at 160 digits, sharing nothing with release_ls). The CSV row is kind heldout, k 15, target_D 50000; its truth_err
(1.98563e-9) is the hat's error and the prediction of 5d, because a release at outer 0 takes no step.
Prints the hat-to-k*, start-to-hat, released-to-hat and released-to-k* distances and the verdict against eps. Exit 0 on HIT.
--mutate=released moves the released a by 5 eps x |c| before the comparison; the verdict must then read MISS (exit 1)."""
import csv
import json
import sys

import mpmath as mp
import numpy as np

hp = sys.argv[1]
sys.path.insert(0, hp)
from moved_flags import rel  # noqa: E402
from patch_hats_check import basis, harmonics  # noqa: E402

mp.mp.dps = 160
mutate = any(a == "--mutate=released" for a in sys.argv[1:])
rel_path, ks_path, st_path, csv_path = sys.argv[2:6]


def state_ab(path, k=15):
    z = np.load(path)
    meta = json.loads(str(z["meta"]))
    M = int(meta["M"])
    th, A = basis(M)
    n = mp.mpf(meta["D_str"]) - 2
    a, b = harmonics(z, M, A)[k]
    s = mp.sqrt(n)
    return (a * s, b * s), n


rows = [r for r in csv.DictReader(open(csv_path)) if r["kind"] == "heldout" and r["k"] == "15" and r["target_D"] == "50000"]
assert len(rows) == 1, len(rows)
r = rows[0]
hat = (mp.mpf(r["a_hat_sqrt_n"]), mp.mpf(r["b_hat_sqrt_n"]))
eps = mp.mpf(r["eps"])
rel_ab, n = state_ab(rel_path)
ks_ab, _ = state_ab(ks_path)
st_ab, _ = state_ab(st_path)
c = mp.sqrt(ks_ab[0] ** 2 + ks_ab[1] ** 2)
if mutate:
    rel_ab = (rel_ab[0] + 5 * eps * c, rel_ab[1])
d = {"hat vs k*": rel(hat, ks_ab), "start (re-converged) vs hat": rel(st_ab, hat), "released vs hat": rel(rel_ab, hat),
     "released vs k*": rel(rel_ab, ks_ab)}
print(f"D 50000 h15, n {mp.nstr(n, 8)}, |c| sqrt(n) {mp.nstr(c, 7)}, eps (stated) {mp.nstr(eps, 6)}" + ("   [MUTATED: released a + 5 eps |c|]" if mutate else ""))
print(f"CSV truth_err (the prediction) {r['truth_err']}")
for k, v in d.items():
    print(f"  {k:<30} {mp.nstr(v, 6):>12}  = {mp.nstr(v / eps, 4):>8} eps")
e = d["released vs k*"]
verdict = "HIT" if e <= eps else "WATCH" if e <= 3 * eps else "MISS"
print(f"5d: released h15 vs k* h15 {mp.nstr(e, 6)} against eps {mp.nstr(eps, 6)}: {verdict}")
chk = abs(d["hat vs k*"] - mp.mpf(r["truth_err"])) / mp.mpf(r["truth_err"])
print(f"check: hat vs k* here against the CSV's truth_err: {mp.nstr(chk, 3)} relative " + ("ok" if chk < 1e-4 else "FAIL"))
sys.exit(0 if verdict == "HIT" and chk < 1e-4 else 1)
