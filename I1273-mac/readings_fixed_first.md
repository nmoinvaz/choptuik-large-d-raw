# D -> 3 endgame of |F1| and beta: readings fixed before the fits (2026-12-12)
Data: lowD_spectrum.py --fit=21:63 on the highest-M stored state per D, D 3.01075-4.0 (65 states).
Forms, each fitted by la.lstsq on D <= 3.1 (about 45 points), residuals on the rest reported, not fitted:
  P  power law      ln|F1| = a - q ln e                       (e = D - 3)
  F  finite limit   |F1| = F0 - c e^p                         (p scanned 0.2-1.5, F0, c linear)
  L  logarithm      |F1| = a - b ln e
  K  Keller-Segel   ln|F1| = a + s / sqrt(e)
Local exponents first (finite differences): q(e) = -dln|F1|/dln e and s(e) = dln|F1|/d(e^-1/2).
Readings:
  - q(e) or s(e) falling toward 0 as e -> 0: P and K are excluded as the limiting law.
  - F chosen when its rms residual is >= 5x below P, L and K, and F0 stable to 1% over the windows D <= 3.05, 3.1, 3.2.
  - L chosen when b is stable to 2% over the same windows and F's p runs to its scan edge.
  - Otherwise: undecided, say so.
Controls (same code path, planted data at the real e points, noise 1e-6 relative):
  C1 planted F (F0 300, c 600, p 0.5) must choose F with F0 within 1%.
  C2 planted L must choose L, C3 planted P (q 0.9) must choose P.
  C4 mutation: drop the four lowest e from C1; must still choose F (window stability).
beta: beta/sqrt(e) on the same states; reading is its limit at e -> 0 by a linear fit in sqrt(e) (sqrt law confirmed if
the limit is 0.15-0.17 and the linear coefficient is small next to it).
