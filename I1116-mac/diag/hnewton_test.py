import sys, numpy as np
ARGS = sys.argv[1:]; sys.path.insert(0, "/Users/nathan/Source/choptuik-i1116/solver/matter"); sys.argv = ["x"]
import ell_coll as ec
I = "/Users/nathan/Source/i1116-work/in/"
rec, st, D = ARGS[0], ARGS[1], float(ARGS[2])
# u-mode: Newton from order 0 against DSSEll's series
C0, *_ = ec.build_from_state(I + rec, I + st, D, dict(E="4", P="12", uL="0.10", K="60"), log=lambda s: None)
ref = C0.taylor.copy()
C1, S, z, info, binfo = ec.build_from_state(I + rec, I + st, D, dict(E="4", P="12", uL="0.10", K="60", hnewton="1"), log=print)
for j in (0, 1, 5, 10, 20, 40, 60):
    d = np.max(np.abs(C1.taylor[:, j] - ref[:, j])); r = np.max(np.abs(ref[:, j]))
    print(f"u-mode order {j}: |Newton - DSSEll| {d:.2e} (|DSSEll| {r:.2e}, times u_L^j {d * 0.1 ** j:.2e})")
# zeta-mode at several reaches
for (Rm, U, K) in ((0.15, 0.10, 60), (0.15, 0.14, 80), (0.15, 0.18, 110), (0.15, 0.22, 150)):
    C2, S, z, info, binfo = ec.build_from_state(I + rec, I + st, D, dict(E="4", P="12", uL=str(U), K=str(K), zmap=str(Rm)), log=lambda s: None)
    print(f"zeta-mode R_m {Rm} U {U} (zeta_U {C2.uL:.3f}) K {K}: Newton steps {len(binfo['hnewton'])}, last {binfo['hnewton'][-1]:.1e}; "
          f"series at x_T against RK {binfo['hseries_vs_rk']:.2e}; |c_K| zeta_U^K {np.max(np.abs(C2.taylor[:, K])) * C2.uL ** K:.1e}", flush=True)
