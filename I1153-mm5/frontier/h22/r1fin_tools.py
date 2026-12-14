# r1fin_tools.py check JSON JSONL : t5's checks on the floor run of R1 (#1153, hc 08:15 UTC 14 Dec):
#   state 0's |F| equals 8.7e-14 to 2 digits; Delta within 1e-10 of 2.0793332003707966; pass = converged true.
# prints "<verdict> | ..." with |F| of state 0, |F| final, Delta string, its distance from R1's stored Delta (Decimal), reason, calls, wall
import json, sys
from decimal import Decimal, getcontext
getcontext().prec = 60
R1 = Decimal("2.0793332003707966089465462605249919485190086415076")
if sys.argv[1] != "check":
    raise SystemExit("usage: r1fin_tools.py check JSON JSONL")
j = json.load(open(sys.argv[2]))
rows = [json.loads(l) for l in open(sys.argv[3]) if l.strip()]
f0 = rows[0]["F"]; dl = Decimal(j["Delta_str"]) - R1
c0 = f"{f0:.1e}" == "8.7e-14"
cd = abs(Decimal(j["Delta_str"]) - Decimal("2.0793332003707966")) < Decimal("1e-10")
ok = bool(j["converged"]) and c0 and cd
print("%s | state 0 |F| %.4e (%s) | Delta within 1e-10 of 2.0793332003707966: %s | converged %s reason %s | final |F| %.3e | calls %d | wall %.0f s | Delta %s | Delta - R1's stored Delta %s"
      % ("pass" if ok else "FAIL", f0, "ok" if c0 else "NOT 8.7e-14", "yes" if cd else "NO", j["converged"], j["reason"], j["F"],
         len(rows) - 1, j["wall_s"], j["Delta_str"], dl))
sys.exit(0 if ok else 1)
