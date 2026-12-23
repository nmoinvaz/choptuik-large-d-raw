# P1 `real` after the port: cause of the remaining 2.7e-21 (2026-12-23 10:16 UTC)

After the three ports: residual jets 0-8 bit-equal real vs complex; the real-direction columns of the dense dd
Jacobian bit-equal (diag_j2.py); pivot range equal (0.003567905554034964, 4.597577639890005).
The series still differs from order 1 (2.9e-28). A random right-hand side already shows it (diag_lu4.py):
solve of the doubled LU vs the real LU, same J entries: hi differ 0, lo differ 1272 of 1281, max rel 1.5555e-27.

Reproduced outside hp (lutest/, multidouble 10.5.1 only): the real J (j_post.npz) embedded in the doubled layout
(real entries at the complex positions, a copy in the imaginary quadrant) gives the same 1272 / 1.5555e-27 with
DDLu::factor, factor_unblocked and factor_blocked alike. The same matrices in a contiguous layout (J then J, shifted
by 0, 1, 3 or 8) give 0 lo differences. Of 1281 pivot rows, 2 differ between the real and the doubled interleaved
factor, the first at step 1153 (the last 128 columns hold duplicate values: ties in |column|). A tie goes to the
first row by position, and the swaps of the doubled layout move rows differently, so the two factors pick different
rows for equal pivots and round differently at the 1e-32 level. Not a defect of the port: any layout that interleaves
the real and imaginary unknowns changes partial pivoting's tie-breaks.
