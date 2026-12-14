# w1b_tools.py class JSON D0 NPZ : "converged-pass", "converged-miss" or "not-converged" for a walk run, with its numbers
#              (converged as chk_rp.py reads it: converged, or it_max with |F| < 1e-26; bar |Delta - Delta0| <= 1e-6)
# w1b_tools.py cmp JSON_W1 JSON_W1B NPZ_W1B : t5's pass for the second start: "unique" when both are converged and
#              |Delta(W1b) - Delta(W1)| < 1e-10, "two-solutions" when it is above 1e-8, "report" in between, "not-converged" otherwise
import json, os, sys
from decimal import Decimal, getcontext
getcontext().prec = 60


def conv(j):
    return j["converged"] is True or (j["reason"] == "it_max" and j["F"] < 1e-26)


def main(a):
    if a[0] == "class":
        j = json.load(open(a[1])); d = abs(Decimal(j["Delta_str"]) - Decimal(a[2]))
        if not (conv(j) and os.path.exists(a[3])):
            return print("not-converged", j["converged"], j["reason"], "F", j["F"], "d", d)
        print("converged-pass" if d <= Decimal("1e-6") else "converged-miss", j["converged"], j["reason"], "F", j["F"], "d", d)
    elif a[0] == "cmp":
        j1, j2 = json.load(open(a[1])), json.load(open(a[2]))
        d = abs(Decimal(j2["Delta_str"]) - Decimal(j1["Delta_str"]))
        if not (conv(j1) and conv(j2) and os.path.exists(a[3])):
            return print("not-converged", "W1", j1["reason"], j1["F"], "W1b", j2["reason"], j2["F"], "d", d)
        v = "unique" if d < Decimal("1e-10") else ("two-solutions" if d > Decimal("1e-8") else "report")
        print(v, "d", d, "W1b F", j2["F"], "reason", j2["reason"], "calls", j2.get("newton_calls"))
    else:
        raise SystemExit("class|cmp")


main(sys.argv[1:])
