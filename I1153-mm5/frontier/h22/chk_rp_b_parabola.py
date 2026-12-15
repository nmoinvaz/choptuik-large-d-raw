# chk_rp_b.py JSON D0 NPZ N [BAR] : lane B's walk check after t5's 2026-12-14 order. "yes" when the run converged with |F| < 1e-26
# (reason floor or tol), |Delta - Delta0| <= 1e-6, the state file exists, and (Delta - Delta0) of point N is within BAR (default 5e-11)
# of (Delta - Delta0) of point N-2, the trend's previous value of the same lane (the points go -3.551, -3.545, -3.539, -3.535e-9 on W3-W6).
import json, os, sys
from decimal import Decimal, getcontext
getcontext().prec = 60
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lane_tools
j = json.load(open(sys.argv[1]))
n = int(sys.argv[4]); bar = Decimal(sys.argv[5] if len(sys.argv) > 5 else "5e-11")
x = Decimal(j["Delta_str"]) - Decimal(sys.argv[2])
xp = Decimal(json.load(open(lane_tools.jpath(n - 2)))["Delta_str"]) - lane_tools.d0(n - 2)
conv = j["converged"] is True and j["reason"] in ("floor", "tol") and j["F"] < 1e-26
ok = conv and abs(x) <= Decimal("1e-6") and os.path.exists(sys.argv[3]) and abs(x - xp) <= bar
print("yes" if ok else "no", j["converged"], j["reason"], "F", j["F"], "d", abs(x), "Delta-Delta0", format(x, ".6e"),
      "prev", format(xp, ".6e"), "diff", format(x - xp, ".3e"), "bar", bar)
