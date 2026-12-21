"""The forecast of Z_max(3) for #364, written before the M = 3 run: proof/B3_scope.md 4's factors applied to the
double-precision Z_max(1) of zmax_M1.json (b5_numeric.py zmax --M=1 --planted). A conjecture, not a measurement.

    python3 forecast_zmax3.py zmax_M1.json
"""
import json
import math
import sys

Q = {"max |3 + 2 s_mu|": 3.529, "Perron root of |d(tG0)/dP|": 4.306, "largest entry of |d(tG0)/dP|": 5.774}
KAPPA, Z_WORK1 = 0.3, 0.0085
MU3 = 2.23701                                       # coeffs_t0.log, A(3)'s centre
REST1, MARGIN1 = math.log(1.481 * (39861 + 38849)), 89.75 - 76.942
r1 = json.load(open(sys.argv[1]))
z1 = r1["kappa"][str(KAPPA)]["zlo"]
print(f"Z_max(1, kappa = {KAPPA}) = {z1:.6g} (double precision, grid {r1['nr']} x {r1['na']}; certified scan: closes at "
      f"0.009, fails at 0.0091)")
for tag, q in Q.items():
    z3 = z1 / q
    zw = z3 * Z_WORK1 / z1
    u = zw * math.cos(KAPPA)
    ln_n0 = 1 / (2 * u) + (1 - MU3) * math.log(u) + REST1 + MARGIN1
    print(f"factor {q} ({tag}): Z_max(3) ~ {z3:.6f}, ratio Z_max(3)/Z_max(1) = {1 / q:.4f}, working Z ~ {zw:.6f}, "
          f"u* ~ {u:.6f}, ln n0(3) ~ {ln_n0:.0f}")
