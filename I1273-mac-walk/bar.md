# The consistency bar, written before any 22-node state was read (2026-12-17 00:14 UTC)

The stored 59-row table (main b9e24d62, hp/data/f1_beta_lowD.csv) is first rebuilt from the states it cites with the
current code (`lowD_spectrum.py --fit=21:63`, `lowD_endgame.py table`, venv-314): the rebuilt CSV is bit-identical
(`cmp`), and `lowD_endgame.py fit` prints the stored readings.

Smoothness of the stored rows (the 15 rows on D <= 3.02, D 3.011-3.02; least squares by la.lstsq on 1, ln e, ..., ln⁴ e,
e = D - 3):

| quantity | rms about a quartic in ln e | note |
|---|---|---|
| \|F₁\| | 1.25e-5 (5e-8 relative) | residuals still smooth in D: the smoother, not the rows, sets it |
| β/√e | 4.42e-5 (3e-4 relative) | the same with a cubic (5.2e-5): the β reading's own scatter |

Bar, for each quantity, 3 x that rms:

- |Δ|F₁|| <= 3.75e-5 and |Δ(β/√e)| <= 1.33e-4 (|Δβ| <= 1.4e-5 at D 3.011).
- (a) Same D: the 22-node (horizon-node) solves at D 3.011, 3.01125, 3.0115 and 3.012, which
  hp/data/delta_tilted_lowD.csv cites, against the table's rows at those D.
- (b) Nearly the same D: the walk's first state, D 3.0109375 (I1153-mm5/frontier/h22/R1fin), against the quartic
  through the 15 rows evaluated there (a quarter of a row spacing below D 3.011), with the gap between the quartic's and
  the cubic's values there added to the bar.

A failure stops the work until its cause is known; the bar is not loosened.
