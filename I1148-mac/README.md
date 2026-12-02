# I1148-mac: Track B2 (large-D formulation with D-independent conditioning), planted-truth tests and real-data runs

Machine: Nathan's Mac (Apple silicon), python-flint (arb/acb). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1148

- `g0/`: G0 of hp/trackb2/PLAN.md, the nearest complex singularities of form S's centre series (hp/trackb2/g0_sing.py).
- `trackb2.csv`: every number of the track (D, M, P, kappa, kappa_raw, cost_s, Delta_M, Delta_record, diff, test).

Inputs of `g0/`: the #1098 ladder records `I1098-mac-a/ladder_records/D{250,1000,4000}/release_ls_h{31,31,23}_D*.0000.npz`
of this repository (blobs 32b25094, 03758472, e5fddc61), not copied here.
