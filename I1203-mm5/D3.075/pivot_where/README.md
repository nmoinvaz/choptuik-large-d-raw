# I1203-mm5/D3.075/pivot_where: where the extreme pivots of D_out's and D_m's mode matrices sit at D 3.075, M′ 96, λ 5.4206 (running)

Machine: mm5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1203. Requested by t5 as the next gate case: D_out's gate ratio is 1.35e-11 to 2.3e-11 in scan A (D_m 5.5e-06), the smallest of the grid above D 3.05.
Script `../../followon/pivot_where.py`, predictions scored with `../../followon/pivot_predict.py`.

## Predictions, written 2026-12-05 21:00 UTC before the run

Basis: D 3.1 and D 3.2 (`../../D3.1/pivot_where/`, `../../D3.2/pivot_where/`) and the scan A rows at D 3.075 (D_out and D_m have the same pmin 2.0953e-04 at λ 5.4206; D_out pmax 1.55e7, D_m pmax 38.1).
1. P = 2112 (match node 5, P = (m + 0.5) · 4M with M 96).
2. The smallest pivot of both matrices lies in the shared columns (k < P).
3. D_out's largest pivot lies in its own columns (k ≥ P).
4. D_out's smallest pivot over its own columns is in [0.3, 1.0] (D 3.1 0.455, D 3.2 0.540).
5. D_out's own-column ratio (item 4's pivot over its largest) is in [1e-8, 1e-7].
Command: `python3 -I ../../followon/pivot_predict.py pivot_where.json --P=2112 --pmin=shared --pmax_out=own --own_min_out=0.3:1.0 --own_ratio_out=1e-8:1e-7`.
