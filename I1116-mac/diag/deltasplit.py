# split the first Newton step's Delta change into row families: dDelta = -(J^-T e_Delta) . R
import sys, numpy as np
sys.path.insert(0, "/Users/nathan/Source/choptuik-i1116/solver/matter"); sys.argv = ["x"]
import ell_coll as ec, scipy.sparse as sps, scipy.sparse.linalg as spl
I = "/Users/nathan/Source/i1116-work/in/"
E = sys.argv[1] if len(sys.argv) > 1 else "12"
C, S, z, info, binfo = ec.build_from_state(I + "l1kc31r1025.jsonl", I + "sol_l1kc31r1025_D10.5000.npy", 10.5,
                                           dict(E=E, P="12", uL="0.12", K="50"), log=lambda s: None)
Y = C.bg_vector(); ph = C.phase_row()
R = C.residual(Y); rp = float(ph @ Y)
A, _ = C.assemble(log=lambda s: None); A0 = (sps.diags(C.rowscale) @ A).tocsr()
om, h = C.tau.om, 1e-20
C.tau.set_omega(om * (1 + 1j * h)); dRdom = C.residual(Y.astype(complex)).imag / (h * om); C.tau.set_omega(float(om))
dRdD = dRdom * (-om / C.tau.Delta)
J = sps.bmat([[A0, sps.csr_matrix(dRdD[:, None])], [sps.csr_matrix(ph[None, :]), None]]).tocsc()
s_ = np.asarray(abs(J).max(axis=1).todense()).ravel(); s_[s_ == 0] = 1
lu = spl.splu((sps.diags(1 / s_) @ J).tocsc())
e = np.zeros(J.shape[0]); e[-1] = 1.0
w = lu.solve(e, trans="T") / s_                                          # row weights on the unscaled residual
contrib = -w * np.concatenate([R, [rp]])
lab = list(ec.row_labels(C)) + ["phase"]
lab = np.array(lab)
print(f"E {E}: points {C.mesh.nc}; predicted dDelta {contrib.sum():+.3e}; |dDelta/dR| = |w|_1 {np.abs(w).sum():.2e}, max |w| {np.abs(w).max():.2e}")
fam = {}
for L_ in sorted(set(lab)):
    sel = lab == L_
    fam[L_] = (contrib[sel].sum(), np.abs(w[sel]).max(), np.abs(R[sel[:-1]] if L_ != 'phase' else rp).max() if L_ != 'phase' else abs(rp))
for L_, (c_, wm, rm) in sorted(fam.items(), key=lambda t: -abs(t[1][0])):
    print(f"  {L_:10s} contribution {c_:+.3e}   max|w| {wm:.2e}   max|R| {rm:.2e}")
