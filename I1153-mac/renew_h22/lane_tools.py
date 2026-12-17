# lane_tools.py: helpers of lane.sh (two-lane walk of #1153, t5's 12:59 order). Delta arithmetic in Decimal at 60 digits.
#   point K: 0 R1fin (D 3.0109375), 1 F (3.01090625), 2 W1 (3.010875), 3 W2 (3.01084375), K >= 4 is W(K-1) at D(K) = 3.0109375 - K 3.125e-5.
#   dstr K          D(K) as a decimal string
#   tag K           the pilot's --tag for point K (W1's and W2's style: nh + digits after '3.0')
#   json K | npz K  the converged state's files of point K
#   ok K            exit 0 when point K passed its walk check, 1 while pending, 2 when its check said no
#   d0 N            Delta0 of point N, 6 P(N-2) - 8 P(N-3) + 3 P(N-4); cross-checked against the Lagrange parabola; prints the digits
# A chart renewal (renew.sh) re-solves points on a new chart: chart_map.txt in this folder (or the file LANE_MAP names) lists
# them, one line "K PATH" per point (PATH relative to this folder or absolute, # starts a comment), and json K and npz K
# then give the renewed state's files. Without the file every answer is the one before renewals.
import glob, json, os, sys
from decimal import Decimal, getcontext
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h22_tools
getcontext().prec = 60
H = os.path.dirname(os.path.abspath(__file__))
PROBE = os.environ.get("LANE_PROBE", H + "/probe_stop.txt")
STEP = Decimal("0.00003125")
MAP = os.environ.get("LANE_MAP") or H + "/chart_map.txt"  # unset or empty: this folder's


def chart_map():
    """point K -> the renewed state's json, from MAP when it exists"""
    out = {}
    if not os.path.exists(MAP):
        return out
    for ln in open(MAP):
        ln = ln.split("#")[0].split()
        if ln:
            k, p = int(ln[0]), ln[1]
            if k in out:
                raise SystemExit(f"{MAP}: point {k} listed twice")
            out[k] = p if os.path.isabs(p) else os.path.join(H, p)
    return out

def dval(k):
    return Decimal("3.0109375") - k * STEP

def dstr(k):
    return format(dval(k).normalize(), "f")

def tag(k):
    s = dstr(k)
    assert s.startswith("3.0")
    return "nh3" + s[3:] + "h22w" if k != 2 else "nh3108750h22w"

def jpath(k):
    m = chart_map()
    if k in m:
        return m[k]
    fixed = {0: "R1fin/fin3109375h22_D3.010937_M320.json", 1: "F/nh31090625h22_D3.010906_M320.json",
             2: "W/nh3108750h22w_D3.010875_M320.json", 3: "W2/nh31084375h22w_D3.010844_M320.json"}
    if k in fixed:
        return H + "/" + fixed[k]
    g = sorted(glob.glob(H + f"/W{k-1}/" + tag(k) + "_D*_M320.json"))
    return g[0] if g else H + f"/W{k-1}/MISSING.json"

def ok(k):
    if k <= 2:
        return 0
    if k == 3:
        lines = [l for l in open(PROBE) if "W2 walk check:" in l] if os.path.exists(PROBE) else []
    else:
        p = H + f"/W{k-1}/check.txt"
        lines = open(p).read().splitlines() if os.path.exists(p) else []
    if not lines:
        return 1
    return 0 if lines[-1].split("walk check:")[-1].strip().startswith("yes") or lines[-1].startswith("yes") else 2

def d0(n):
    xs = [dval(n - 2), dval(n - 3), dval(n - 4)]
    ys = [Decimal(json.load(open(jpath(k)))["Delta_str"]) for k in (n - 2, n - 3, n - 4)]
    lag = h22_tools.lagrange(xs, ys, dval(n))
    direct = 6 * ys[0] - 8 * ys[1] + 3 * ys[2]
    assert abs(lag - direct) < Decimal("1e-50"), (lag, direct)
    return direct

if __name__ == "__main__":
    c, a = sys.argv[1], int(sys.argv[2])
    if c == "dstr": print(dstr(a))
    elif c == "tag": print(tag(a))
    elif c == "json": print(jpath(a))
    elif c == "npz": print(jpath(a)[:-5] + ".npz")
    elif c == "ok": sys.exit(ok(a))
    elif c == "d0": print(d0(a))
