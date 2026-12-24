import sys, time
sys.path.insert(0, "/home/nathan/Source/choptuik-361nk/solver/inner_conv")
CENTRE, dN, dL = sys.argv[1], sys.argv[2], sys.argv[3]
sys.argv = ["nk_point.py", CENTRE, "inf", "10", "5", "--rho=1/36", "--Jc=130", "--Mc=121", f"--dN={dN}", f"--dL={dL}"]
import nk_point as P
t0 = time.time(); s = P.Point(P.arb(0), P.Fraction("1/36"), 10, 5, lambda *a: None); full, w, Eh = s.load(CENTRE)
s.defect(s.real(full), w, Eh, True)
print(f"dN {dN} dL {dL}: N {s.N} L {s.L} AG.e {s.st.AG.e} out {s.st.out} eps {s.st.eps} time {time.time() - t0:.0f} s")
