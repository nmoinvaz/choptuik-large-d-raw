"""rho.py STATE RHO_DENOM...: largest |u_j| rho^j every 10 powers for a ladder state."""
import sys
from fractions import Fraction
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361s4modes/solver/inner_conv")
import center_ladder as L

M, Jv, a, om, Yv = L.read_state(sys.argv[1])
for den in sys.argv[2:]:
    U, lost = L.to_u(Yv, a, Fraction(1, int(den)), 130)
    print(f"rho 1/{den}: " + " ".join(f"{j}:{max(abs(complex(int(r), int(i))) for r, i in U[j]) * 2.0 ** -L.P:.1e}" for j in range(0, 131, 10)))
