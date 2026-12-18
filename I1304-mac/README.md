# I1304-mac: review_M2_d2mid.py's midpoint ratio at M = 5, BLAS product against the exact product

Machine: the coordinator's Mac (Apple M5, macOS 27.0.1, arm64; `versions.txt`). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1304. Branch `wip/i1304-d2mid` of choptuik-large-d.

The script formed Y FD = Yn D2c and |Yn| err as float64 products through the BLAS. At M = 5 h = 1e-10 the worst entry,
(i, j, k) = (1, 1, 5), sums six terms up to 1.68e15 (ulp 0.25) to -5.45e11, so the BLAS's rounding order sets the
third digit of the ratio. The branch forms both products in arb at 768 bits, exact (radius 0 asserted), rounded once.

All runs from `solver/proof`, inputs `data/A_M2_box_M5_1e-10.json` and `data/A_M2_fd_M5.json` of the branch, under
`nice -n 10`.

- `blas/`: the old script (6972ba2f) and the new one, with numpy 2.5.4 on Accelerate (venv-314, `acc`) and on
  scipy-openblas 0.3.34 (a scratch venv of the same numpy and python-flint 0.9.0 wheels, `ob`), each with
  `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1` (`th1`) and without (`thdef`). `SHA256SUMS`: the four new logs are
  one file, equal to the branch's `logs/A_M2_d2mid_M5_1e-10.log`; the old logs differ between the two BLAS.

  | script | Accelerate | OpenBLAS |
  |---|---|---|
  | old (float64 `@`) | 0.013397741544971562 | 0.01654698916049629 |
  | new (exact, rounded once) | 0.0161796516007906 | 0.0161796516007906 |

- `variants.txt` (`tools/variants.py`): the worst ratio under 15 ways of forming the product (BLAS, einsum,
  sequential with and without fma, pairwise, 2 and 4 accumulators, Fraction, arb, la.matmul, Y unrounded). The three
  once-rounded forms agree in all 126 entries. `certify_M2.d2check` on the same box gives worst midpoint ratio
  0.0161796516007906, equal to the new script's, and its Yn equals the review's. The stored log's 0.01569136142996235
  is the ratio for Y FD = -544989133854.125 at the worst entry: the same inputs with another rounding order.
- `exact_check.txt` (`tools/exact_check.py`): the new script's `exact_matvec` against the exact rational product rounded
  once (Fraction, no FLINT and no BLAS): 0 of 126 entries differ for Y FD and for |Y| err; the control moves one ulp of
  one input and 6 entries change.
- `controls/`: the new script on the M = 5 controls, each exit 1: lin2 (h = 1e-11, `data/A_M2_box_M5_1e-11_mut_lin2.json`)
  222351054065.79645; w0 23804.401904935214 and chart 24864.48130895776 (boxes `I1158-win2/long-regen/new/*/keep__S__*.json`).
  The w0 and chart logs are the branch's `logs/A_M2_d2mid_M5_1e-10_mut_{w0,chart}.log`.
- `other_boxes/`: the old script (Accelerate) and the new one on M = 3's h = 1e-8 box (`data/A_M2_box_M3_1e-8.json`,
  `A_M2_fd_M3.json`) and M = 5's h = 1e-11 box, exit 0 each. M = 3: 0.052924568551521924 both. M = 5 h = 1e-11:
  0.01180971847400895 new (d2check's 1.18e-2 in proof/A_M2.md), 0.008382721201695878 old (the 0.0084 that
  proof/A_M2_review.md quotes). The new script's logs of both boxes are byte for byte the same with OpenBLAS.
