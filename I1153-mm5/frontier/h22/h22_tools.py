# h22_tools.py: helpers of chain2.sh. All Delta arithmetic in Decimal at 60 digits from each row's Delta_str.
#   conv JSON                      exit 0 when the pilot json says converged
#   rep NAME JSON D21 NHJSON       one report line: converged, calls, reason, F, Delta22 - Delta21, block between
#   ok2 JSONL                      exit 0 when an --it_max 2 run has its three states and max|F| fell at each call
#   rep2 NAME JSONL D21 NHJSON     report line of an --it_max 2 run: Delta and max|F| after its last call, the last call's dDelta
#                                  (the Delta's uncertainty), Delta22 - Delta21 and the block between; read from the run's jsonl
#   lagr_json TARGET D1 J1 D2 J2 D3 J3    Lagrange parabola through three (D, Delta) at TARGET; J is a json (Delta_str) or a jsonl (its last row)
#   selftest                       planted truth (an exact quadratic) and its mutation
import json, sys
from decimal import Decimal, getcontext
getcontext().prec = 60

def lagrange(xs, ys, x):
    s = Decimal(0)
    for i in range(3):
        t = ys[i]
        for j in range(3):
            if j != i:
                t = t * (x - xs[j]) / (xs[i] - xs[j])
        s += t
    return s

def delta_of(p):
    if p.endswith(".jsonl"):
        rows = [json.loads(l) for l in open(p) if l.strip()]
        return Decimal(rows[-1]["Delta_str"])
    return Decimal(json.load(open(p))["Delta_str"])

def rep2(name, pl, d21, nhp):
    rows = [json.loads(l) for l in open(pl) if l.strip()]
    nh = json.load(open(nhp))
    last, prev = rows[-1], rows[-2]
    d = Decimal(last["Delta_str"]) - Decimal(d21)
    u = Decimal(last["Delta_str"]) - Decimal(prev["Delta_str"])
    fs = " ".join(f"{r['F']:.3e}" for r in rows)
    return (f"{name} check: calls {last['it']} max|F| by state {fs} Delta after call {last['it']} {last['Delta_str']} "
            f"last call's dDelta (uncertainty of Delta) {u:.4e} Delta22-Delta21 {d:.6e} block between {nh['block_between']:.3e}")

def ok2(p):
    F = [json.loads(l)["F"] for l in open(p) if l.strip()]
    return len(F) == 3 and F[2] < F[1] < F[0]

def conv(p):
    return json.load(open(p))["converged"] is True

def rep(name, p, d21, nhp):
    j = json.load(open(p)); nh = json.load(open(nhp))
    d = Decimal(j["Delta_str"]) - Decimal(d21)
    return (f"{name} check: converged {j['converged']} calls {j['newton_calls']} reason {j['reason']} F {j['F']:.3e} "
            f"Delta22 {j['Delta_str']} Delta22-Delta21 {d:.4e} block between {nh['block_between']:.3e} node_half F_new {nh['F_new']:.3e}")

def selftest():
    xs = [Decimal("3.011"), Decimal("3.0109375"), Decimal("3.01090625")]
    q = lambda x: Decimal("2.07") + Decimal("-3.5") * (x - Decimal("3.01")) + Decimal("1234.5") * (x - Decimal("3.01")) ** 2
    t = Decimal("3.010875")
    err = abs(lagrange(xs, [q(x) for x in xs], t) - q(t))
    bad = abs(lagrange([xs[0], xs[1] + Decimal("1e-9"), xs[2]], [q(x) for x in xs], t) - q(t))
    print("planted quadratic: error", f"{err:.2e}", "mutated node (x1 + 1e-9): error", f"{bad:.2e}")
    ok = err < Decimal("1e-50") and bad > Decimal("1e-9")
    print("selftest", "ok" if ok else "FAILED")
    return 0 if ok else 1

if __name__ == "__main__":
    c = sys.argv[1]
    if c == "conv":
        sys.exit(0 if conv(sys.argv[2]) else 1)
    elif c == "rep":
        print(rep(*sys.argv[2:6]))
    elif c == "ok2":
        sys.exit(0 if ok2(sys.argv[2]) else 1)
    elif c == "rep2":
        print(rep2(*sys.argv[2:6]))
    elif c == "lagr_json":
        t = Decimal(sys.argv[2])
        xs = [Decimal(sys.argv[3]), Decimal(sys.argv[5]), Decimal(sys.argv[7])]
        ys = [delta_of(p) for p in (sys.argv[4], sys.argv[6], sys.argv[8])]
        print(lagrange(xs, ys, t))
    elif c == "selftest":
        sys.exit(selftest())
