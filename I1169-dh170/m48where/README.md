# I1169-dh170/m48where: where the M 48 jet entries 1792-2463 sit, and whether their qd error is conditioning or arithmetic

Machine: dh170 (Linux x86-64, AVX2 i7-7700, glibc 2.44). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1169 (t5's order (d), 4 Dec 2026, stop rule 45 min from 17:41 UTC).

Question: M 48's qd jets miss the bar 2^-200 s_k in entries 1792-2463 of 2689 (`../bump/jetsize/m48_where.txt`). Which quantity are they (field, node, harmonic), and is the loss cancellation in the equations, which the octo-double jet feels too, or arithmetic in qd? One table, no fix.

Same build, same inputs, same octo-double truth as `../m48o/` (hp c93191b2 with `../m48o/m48o.patch`, multidouble 6.8.0). Orders 1 to 7 of the nout 8 jets; the nout 20 jets were not perturbed.

## What the entries are

Residual row i: block b = i // 192 (4M rows, M = 48), field (i % 192) // 48 in the order p, m, a, c, grid point j = i % 48 on the half grid theta_j = pi j / 48. Block b = 1..12 is the Taylor step from node b-1 to node b minus node b, nodes x = 0.005, 0.01, 0.02, 0.05, 0.1, 0.16, 0.23, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8 (the stored plan, 13 nodes; Delta = 3.4652). Entries 1792-2463 are block 9 from row 64 (field m, grid 16) to block 12 row 159 (field c, grid 15): the steps 0.4 to 0.5, 0.5 to 0.6, 0.6 to 0.7, 0.7 to 0.8.

- `where_scale.txt`: the largest entry of each order sits in block 10 (x 0.5 to 0.6), field a or p, grid 4 to 6 (47 at k 3), for k = 2 to 7. The errors and the jets' own scale are at the same place.
- `where_probe.txt`: x - c is negative at all 48 grid points of every node. At the nodes 8 to 12 (x 0.4 to 0.8) it is never closer to 0 than 0.095 (node 12); the smallest over all nodes is 0.029 (node 4, x 0.1). So the 1/(x - c) of the p equation is not near a singularity in these blocks. The error of field a (x 0.5 to 0.6, k 5) has 72% of its energy in harmonics 8-15 and none in 24-32 (top 6, 8, 10, 12 of the 96-point full grid; even harmonics, a is even); the response has the same band energies, and the two correlate at -1.000 over the 48 grid points. In the a rows of blocks 11 and 12 the correlation with draw 0 is +0.61 and -0.59, so the match is exact in one cell only. Field p of the step 0.5 to 0.6 is the exception: 18% of its error energy is in harmonics 24-32 (top 31-37), where its response has none.

## The conditioning measure

`jet_perturb_o48.py` forms the octo-double jet of z0 + d, d_i = r_i 2^(floor(log2 |z0_i|) - 212), r_i uniform(-1, 1): half a qd ulp per entry, the size of rounding the exact input to quad-double. The change of the octo jet is the sensitivity of each entry to the input at qd resolution, "the response", in the same units as the error (u s_k = 2^-212 s_k). An octo-double computation feels the same gain; its own rounding (2^-424) moves the entries 2^-212 times as much.

- `jets_o48_pert.npz`: draws 0 and 1 (seeds 1000, 1001), all entries of z0. `jets_o48_pert_s2.npz`, `_s4.npz`: draws seeds 1002-1005. `jets_o48_pert_delta.npz`: draw 0's d on Delta alone. `jets_o48_pert_nodes.npz`: draw 0's d on every entry but Delta.
- `where_table.txt`: the table (`where_table.py`), `where_ratios.txt`: error over response per cell.

Result: in all 15 cells (block, field) the qd error is below the response. 6.8.0: 0.026 to 0.079 of it (the smaller of the two draws); 6.4.0: 0.43 to 1.39. Delta alone moves entries by at most 36 u s_k, so the gain is through the node values. The ratio is nearly the same for m, a and c within a block (block 11: 0.027 to 0.030).

Controls: the dd jet (the same build, error about 2^-104) reads 1e35 to 1e40 u s_k in the same cells, far above every response, so the comparison can read "arithmetic". The direction test (R2 of the error on the responses) does not discriminate: the error of a row fits another row's responses with median R2 0.95 (`where_table.txt`, last lines), because every row has the same hot spot at grid 3 to 8. It is printed but not evidence.

## What it does not show

- The response is a scale, not a proof that no arithmetic fault exists: a fault 0.03 times the scale in 6.8.0 would not show. It does say the 6.4.0 error is what an input rounded to qd gives, and the 6.8.0 error is 30 times (median) below that.
- The mechanism of the gain is not located: not the sonic denominator (above), and the jets' own growth (s_k+1 / s_k between 1e3 and 2e5) is consistent with a large gain but does not locate it.
- The one truth is one build's (M 48), as in `../m48o/`.
- nout 20 (orders to 19, the 3.9e7 u s_k) was not perturbed.

## Reproduce

From a checkout of hp at c93191b2 (the bump) with the M 48 octo wheel of `../m48o/` unpacked at PYTHONPATH (`run_perturb*.sh`, units `i1169pert*`; each octo jet 68 to 78 s, `perturb*.log`, `exit_codes.txt`: all 0). The tables need numpy: from this folder, with the bump venv's python,
`python -I where_table.py ../m48o/jets_o48.npz ../bump/jetsize/jets_new.npz ../bump/jetsize/jets_old.npz jets_o48_pert.npz jets_o48_pert_delta.npz jets_o48_pert_nodes.npz jets_o48_pert_s2.npz jets_o48_pert_s4.npz > where_table.txt`
and `python -I where_probe.py ../bump/refs/anm-mac/jets_inputs/jets_inputs_inputs.npz ../m48o/jets_o48.npz ../bump/jetsize/jets_new.npz jets_o48_pert.npz > where_probe.txt`. `../bump/refs/` is the stored reference tree (the old jets_inputs files).
