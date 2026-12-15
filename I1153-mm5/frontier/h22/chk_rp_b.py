# chk_rp_c.py JSON D0 NPZ N [BAR] [--plant J] [--wait_cap S] [--mark K:pending|failed] : the walk check of both lanes after t5's
# 2026-12-15 15:04 UTC order (the wait for the other lane's point added at 15:07), in place of chk_rp_b.py. "yes" when the run
# converged with |F| < 1e-26 (reason floor or tol), |Delta - Delta0| <= 1e-6, the state file exists, and the 6th difference of
# Delta ending at point N, sum over k = 0..6 of (-1)^k C(6, k) Delta(N - k), is within BAR (default 5e-11). Point N's weight is 1,
# as in chk_rp_b.py's x(N) - x(N - 2), so a jump of point N moves both by its size; the smooth part of Delta that chk_rp_b.py's
# parabola leaves (about 8 times the 4th difference, -26e-12 at n 24 and +18e-12 at n 31) falls to the lanes' alternation, below
# 2e-12 on n 8-31. The fields of chk_rp_b.py's line are kept (prev and diff are its x(N - 2) and x(N) - x(N - 2), for the record
# only), then d6 and the seconds waited. Points N - 1 .. N - 6 come from lane_tools.py jpath, in the folder two levels above JSON.
# Point N - 1 is the other lane's: while any of N - 1 .. N - 6 is pending (lane_tools.py ok 1, no check.txt yet), the check waits,
# polling every 30 s, up to --wait_cap seconds (default 10800, more than a point's wall), and says "no" if one is still pending
# then or has failed its own walk check (ok 2, which a stopped lane leaves), without forming d6. Controls: --plant J adds J to
# Delta(N), and with J = 6e-11 it must print no; --mark K:pending (with a small --wait_cap) and --mark K:failed treat point K so,
# and each must print no.
import json, os, sys, time
from decimal import Decimal, getcontext
from math import comb
getcontext().prec = 60
args = sys.argv[1:]
def opt(name, default):
    if name not in args:
        return default
    i = args.index(name)
    v = args[i + 1]
    del args[i:i + 2]
    return v
plant = Decimal(opt("--plant", "0"))
cap = float(opt("--wait_cap", "10800"))
mark = opt("--mark", "")
mark = {int(mark.split(":")[0]): {"pending": 1, "failed": 2}[mark.split(":")[1]]} if mark else {}
H = os.path.dirname(os.path.dirname(os.path.abspath(args[0])))
sys.path.insert(0, H)
import lane_tools
j = json.load(open(args[0]))
n = int(args[3]); bar = Decimal(args[4] if len(args) > 4 else "5e-11")
state = lambda k: mark.get(k, lane_tools.ok(k))
t0 = time.monotonic()
while any(state(k) == 1 for k in range(n - 6, n)) and time.monotonic() - t0 < cap:
    time.sleep(min(30.0, max(0.0, cap - (time.monotonic() - t0))))
waited = round(time.monotonic() - t0)
bad = {k: state(k) for k in range(n - 6, n) if state(k) != 0}
if bad:
    print("no", j["converged"], j["reason"], "F", j["F"], "points", " ".join(
        f"{k} {'pending' if s == 1 else 'failed its walk check'}" for k, s in bad.items()), f"after waiting {waited} s; d6 not formed")
    sys.exit(0)
delta = lambda k: Decimal(json.load(open(lane_tools.jpath(k)))["Delta_str"])
dn = Decimal(j["Delta_str"]) + plant
x = dn - Decimal(args[1])
xp = delta(n - 2) - lane_tools.d0(n - 2)
d6 = dn + sum((-1) ** k * comb(6, k) * delta(n - k) for k in range(1, 7))
conv = j["converged"] is True and j["reason"] in ("floor", "tol") and j["F"] < 1e-26
ok = conv and abs(x) <= Decimal("1e-6") and os.path.exists(args[2]) and abs(d6) <= bar
print("yes" if ok else "no", j["converged"], j["reason"], "F", j["F"], "d", abs(x), "Delta-Delta0", format(x, ".6e"),
      "prev", format(xp, ".6e"), "diff", format(x - xp, ".3e"), "d6", format(d6, ".3e"), "bar", bar, "waited", waited,
      *(["plant", plant] if plant else []))
