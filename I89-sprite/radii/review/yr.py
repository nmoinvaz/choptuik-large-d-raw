"""yr.py: |Y R| and the coupling's exact weights: rows p, m of the join carry sqrt(n), c carries n; a tail of size tau in every horizon field moves them by (1 + x_l)/2, (1 + x_l)/2 and 1, a
centre tail by 1, 1, 1. Prints the largest row sum with and without the scales, and for the rows S Y through the tangent series at rho."""
import sys, numpy as np
from flint import arb
import join2_krawczyk as K, join2_radii as Rr
K.setprec(1700); z0, _ = K.load_z(sys.argv[1]); Jn = K.make_join(dict(ks="320", K="520"), "", tail=False); M = 3; L = 10
F, J, R, C = K.scaled_FJ(Jn, z0); Y = Rr.mid_mat(J).inv(); x = float(Jn.xl)
R = [float(r) for r in R]; Y = np.array([[float(Y[i, j]) for j in range(L)] for i in range(L)])
wh = np.array([(1 + x) / 2] * 6 + [1] * 3 + [0]); wc = np.array([1.0] * 9 + [0])
print("R", [round(r, 3) for r in R]); print("|Y| %.4e  |Y R| %.4e  h %.4e  c %.4e" % (abs(Y).sum(1).max(), (abs(Y) * R).sum(1).max(), (abs(Y) * R * wh).sum(1).max(), (abs(Y) * R * wc).sum(1).max()))
