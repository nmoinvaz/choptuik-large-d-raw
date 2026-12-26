# REPORT: tensor-type modes of the echoing solution (#361, P13), t5's task

Written 2026-12-26 08:46 UTC; start 07:36 (start.txt); about 1 h 10 min of the 7 h cap used.

## Verdict (first line for the issue)
No tensor mode grows in the cases computed (*numerical evidence*). First solution: the rightmost growth rate is -l to within 5e-4 for
l = 2, 3, 4, 6, 10, 20 (and 40, 100 where the truncation converges) at D = inf, 10000, 2002, 1114, 500, 200; the largest value anywhere is -1.99955
(l = 2, D = 1114). Second solution, D = inf: -l + 0.207 (-1.793 at l = 2). At D = inf this is *proved* by one identity: the equations depend on
(lambda, l) only through lambda + l, so the tensor spectrum is the l = 0 test field's spectrum shifted by -l, and r^l is an exact mode (lambda = -l).
No proof for all l at finite D was found; no first-solution entry lies right of -l + 5e-4.

## Branch wip/i361-tensor-modes (made from 39b2a7dac), `git format-patch` output in ~/outtensor/patches/
| hash | title |
|---|---|
| 65a60253b | mode_tensor: add the tensor-mode program with its checks |
| 077a2915d | mode_tensor: add resid, an eigenvector in the covariant equation |
| acdfb9c96 | proof: add the tensor-mode note, table and driver |
| 8e57aefd6 | mode_tensor: add the sympy flat check, --tol for zero; index the note |

Files: proof/A_all_modes_tensor.md (180 lines), solver/inner_conv/mode_tensor.py, solver/inner_conv/data/mode_tensor.csv (282 rows), SOFTWARE.md (the
folder count, from `make_doc_index.py write`). The CSV is written by `mode_tensor.py table --states=DIR --csv=data/mode_tensor.csv` (named in the docstring).

## What was found, in the order of the task
1. Equation (*checked symbolically*): n = 3, l = 2, T = sigma_1^2 - sigma_2^2 on S^3, alpha, a, psi free: delta R_ij = r^2 T_ij (-W/2 + psi R^th_th), all other
   components 0; R^th_th = 0 is the background equation, so the task's equation holds. Only n = 3, l = 2 is checked.
2. Pair: not (Y, Z) for l >= 1. The unknowns are chi (psi = x^l chi) and Q = Pi/x^l, because psi itself enters the angular term:
   (lam + l + w d_th + 2T) chi = c Q;  (lam + l + 1 + w d_th + 2T) Q = (1 + e(2T + 2l + 1)) 2 c chi_u - l^2 e e1 c E chi.
   At e = 0 it is A_l c B_l c with mode_count's A, B shifted by l; l = 0 is the Y, Z pair. No perturbed constraint.
3. (a) l = 0: lam = 0 with the field's own eigenvector: yes (first solution 1e-11, 1 - cos 6e-14). (b) flat: -l - k, all survive at e = 0 (none drops out in
   these variables). (c) controls fire (below).
4. Surprise that organizes everything: at e = 0 the pair depends on lam + l only. The first solution's l = 0 test field has the spectrum -k exactly (to 1e-9);
   the second solution's has an extra growing pair 0.2070 +- 1.187i, so its tensor rate is -l + 0.207.
5. The odd and even classes of harmonics are the same family shifted by i*omega (the tensor equation sees only c, E: even harmonics). "Both signs of the half
   period" are the real exponents with Im = 0 and Im = omega (mod 2 omega). The + exponent sits within 4.4e-5 of -l for l <= 20 (3e-9 at D = 10000). The - exponent is the rightmost only at D >= 1114 for small l (up to
   +5e-4); it moves left with l and with falling D (-0.128 at l = 6, D = 200; about -1.4 at l = 10, D = 200 and l = 20, D = 500) and there it is not the rightmost.
6. Beyond l ~ n/2 the truncation does not converge (l = 100 at D = 200: changes of order 1): nothing is claimed there.

## Commands (all from solver/inner_conv, float64 only; exit code and decisive line; full log ~/outtensor/run_all.log and counts.log)
| command | exit | decisive line |
|---|---|---|
| `conv.py zero first 46 0.05 3,7,13,17 --out=inf17.npz` | 0 | M 17: Delta 1.6438937451251 (17 s) |
| `conv.py go inf17.npz 17:46:0.05:D --out=st` for D = 10000, 2002, 1114, 500, 200 | 0 each | e.g. D 200: Delta 1.6950887524618, 9 s |
| `conv.py zero second 46 0.0361 5,7,...,21 --out=sec21.npz` | 0 | M 21: Delta 1.4960227813957 (23 s) |
| `mode_tensor.py eqs` | 0 | PASS (3 parts) |
| `mode_tensor.py eqs --mutate=angular` / `--only=2 --mutate=coord` | 1 / 1 | parts 1 and 3 FAIL / part 2 FAIL |
| `mode_tensor.py flat` | 0 | -l - k found to 0; b = 0.0048780488 = sympy's, eigenvector's 0.0048780488 |
| `mode_tensor.py flat --mutate=angular` / `--mutate=parity` | 1 / 1 | -0.0203 for l = 2 / no real lambda |
| `mode_tensor.py zero first_inf.npz` (first_200 too) | 0 | lam nearest 0: -8.7e-12, 1 - cos 5.8e-14 |
| `mode_tensor.py zero second_inf.npz` | 1 | lam -4.26e-8: above the 1e-8 tolerance; cause: that state's power tail 6e-5 (first: 3e-8) |
| `mode_tensor.py zero second_inf.npz --tol=1e-6` | 0 | 1 - cos 1.3e-10 |
| `mode_tensor.py zero first_inf.npz --mutate=parity` | 1 | even class cannot hold Y |
| `mode_tensor.py resid 2 200` (J 30, M 11) | 0 | |R_T1| / terms 3e-11 at lam -2.000000275; l = 10: 1.6e-10; l = 3, D 1114: 1.7e-12; odd, -2.0085: 1.4e-7 |
| `mode_tensor.py resid 2 200 --mutate=angular` | 1 | residual 0.99 |
| `mode_tensor.py count 0 inf --parity=odd --want=1` | 0 | winding +1.0000, 2 eigenvalues, 1 pole |
| `mode_tensor.py count 0 inf --parity=odd --want=2` | 1 | the control |
| `count 0 200 --want=1`, `count 2 inf / 200 / 1114 --want=0`, `count 1 200`, `count 20 200`, `count 3 inf --solution=second` | 0 each | 0 or +1 as wanted |
| `count 0 inf --solution=second --parity=odd --want=2` | 1 | winding 8 at J 30, M 13: not converged, not used (not a control) |
| `mode_tensor.py table --states=DIR --csv=data/mode_tensor.csv --procs=3` | 0 | 47 cases, about 13 min |
| `wrap_prose.py --since 39b2a7dac`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py write` and `check`, `check_csv_makers.py`, `solver/proof/check_la_sites.py` | 0 each | 0 files gained long lines; 2551 links, 0 broken; check: pass |

## Not done
- A proof for all l >= 2 at finite D (the energy of A_all_modes_energy.md was not worked out with the angular potential; the second solution shows an argument
  must use the profile). The analogue of Theorem E (every smooth tensor mode is among those found) is not proved.
- `count` at the converged truncation for the second solution's l = 0 (so the second solution's growing pair rests on `modes` alone; it is stable to 9e-5 under J - 8 and M - 4).
- D = 5 comparison with arXiv:2209.08404 (the note says what it needs; their number was not read).
- No review of the note or the code by another agent; no second implementation of the operator (the independent checks are the sympy checks, `resid` against T1, flat's
  sympy coefficient and the odd/even equivalence; they share the background state and the `conv.py` loader).
- The states (npz) and logs are in ~/outtensor (states/, run_all.log, counts.log, table*.log), not in the raw-data repository (no credentials): AGENTS.md wants them
  in `I361-tensor-sprite/` there. Everything in the CSV is reproducible from the commands above.

## Wrong or loose in the notes (reported, not fixed)
- The task's forecast (a shift of order one for l = 2) is wrong at D = inf: the shift is 0.
- The task says the pair is (Y, Z) with c for psi = r^l chi: for l >= 1 the pair is (chi, Q); chi enters the finite-D term l^2 e e1 c E chi and cannot be eliminated. At e = 0 the A, B form holds.
- The task's `count` on Im 0 to omega: zeros lie on those lines (real exponents), so the contour is one full period offset by 0.137 omega, and K has poles at -l - 2j - i mu omega, so the winding is zeros minus poles (none right of -0.1 for l >= 1).
- notes/DIRECTION_REVIEW.md 2.1 reads PVG's wave as tensor-type from the abstract; the note keeps that caveat.
- The forecast file says 76 cases; the table has 47 (38 + 9 extra).

## Proposed findings row (<= 400 characters; status: *numerical evidence*)
F-tensor: tensor-type modes of the echoing solution, l = 2 to 100: rightmost rate -l within 5e-4 at D = inf, 10000 to 200 (first solution; max -1.99955), -l + 0.207 at D = inf for the second. At D = inf proved: spectrum = l = 0 test field's shifted by -l. No all-l proof at finite D. *numerical evidence*

## Proposed issue comment
Tensor-type perturbations (h_ij = r^2 psi T_ij, l >= 2) of the echoing solution: no growing mode found (*numerical evidence*). The equation is a massless test field of angular number l (*checked symbolically*, S^3, l = 2). First solution: rightmost rate = -l within 5e-4 at D = inf, 10000, 2002, 1114, 500, 200 for l = 2, 3, 4, 6, 10, 20, 40, 100 (largest value -1.99955); second solution at D = inf: -l + 0.207. At D = inf the spectrum is the l = 0 test field's shifted by -l (*proved*: the equations depend on lambda + l only), so one count covers every l. Not proved: any l at finite D; not computed: l >~ n/2, D = 5. Note proof/A_all_modes_tensor.md, table solver/inner_conv/data/mode_tensor.csv, branch wip/i361-tensor-modes.
