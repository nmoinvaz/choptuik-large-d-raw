# chk_rp.py JSON D0 NPZ : yes when the run converged (reason floor or tol), or ended at it_max with |F| below 1e-26 (t5's tol for the seeds),
# and |Delta - Delta0| <= 1e-6, and the state file exists.
import json, os, sys
from decimal import Decimal
j = json.load(open(sys.argv[1]))
d = abs(Decimal(j["Delta_str"]) - Decimal(sys.argv[2]))
conv = j["converged"] is True or (j["reason"] == "it_max" and j["F"] < 1e-26)
print("yes" if conv and d <= Decimal("1e-6") and os.path.exists(sys.argv[3]) else "no", j["converged"], j["reason"], "F", j["F"], "d", d)
