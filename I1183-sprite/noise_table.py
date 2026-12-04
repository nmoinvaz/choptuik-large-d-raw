# noise_table.py: project/noise_shift of each source in units of 2^-52 (run from ~/out1183)
import json
u = 2.0 ** -52
srcs = {20: {"committed (Mac, 2026-10-31)": "/home/sprite/w1183/solver/inner_amp/planted_checks_k20.json",
             "Linux default kernel (Haswell)": "treeS/solver/inner_amp/planted_checks_k20.json",
             "Linux OPENBLAS_CORETYPE=Nehalem": "treeN/solver/inner_amp/planted_checks_k20.json",
             "Linux OPENBLAS_CORETYPE=Sandybridge": "treeSB/solver/inner_amp/planted_checks_k20.json",
             "exact 3-node fit and root (mpmath), rounded once": "probe/exactall2_k20_haswell.json"},
        21: {"committed (Mac, 2026-11-02)": "/home/sprite/w1183/solver/inner_amp/planted_checks_k21.json",
             "Linux default kernel (Haswell)": "treeS/solver/inner_amp/planted_checks_k21.json",
             "Linux OPENBLAS_CORETYPE=Nehalem": "treeN/solver/inner_amp/planted_checks_k21.json",
             "Linux OPENBLAS_CORETYPE=Sandybridge": "treeSB/solver/inner_amp/planted_checks_k21.json",
             "exact 3-node fit and root (mpmath), rounded once": "probe/exactall2_k21_haswell.json"}}
for K, d in srcs.items():
    print(f"\nK{K} project/noise_shift = [min, max] over 20 seeds; also in units of 2^-52 = {u:.3e}")
    print("| source | min | max | min / 2^-52 | max / 2^-52 |\n|---|---|---|---|---|")
    for name, fn in d.items():
        v = json.load(open(fn))[f"K{K} project"]["noise_shift"]
        print(f"| {name} | {v[0]!r} | {v[1]!r} | {v[0]/u:.0f} | {v[1]/u:.0f} |")
