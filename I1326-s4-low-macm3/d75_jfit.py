"""D 7.5: what the runs cost and what a J fit on two orders per M can say. Run from the raw folder.

    python3 d75_jfit.py [--planted [--mutate=rate]]     (--planted exits 1 when the known limit is missed)
"""
import glob, re, sys

FAST = 6.321292761727  # the coordinator's collocation value at D 7.5 (M 73, 148 radial points), sent after mine was pushed


def limit(v5000, v5600, r):
    """The limit of v(J) = L - C q^J from two orders 600 apart, r = q^600."""
    return v5600 + (v5600 - v5000) * r / (1 - r)


if "--planted" in sys.argv:
    L, C, r = 6.3213, 3e-6, 0.085
    got = limit(L - C, L - C * r, 0.5 if "--mutate=rate" in sys.argv else r)
    print(f"planted limit {L}, got {got:.12f}, off {got - L:+.1e}")
    sys.exit(0 if abs(got - L) < 1e-12 else 1)

v, sec, mem = {}, {}, {}
for f in glob.glob("dd/check_D*.log"):
    text = open(f).read()
    for D, M, J, d, s in re.findall(r"^D (\S+) M (\d+) J (\d+) a 0.07: Delta (\S+), (\S+) s, exit 0", text, re.M):
        key = (D, int(M), int(J))
        v[key], sec[key] = float(d), float(s)
        mem[key] = max([int(m) for m in re.findall(r"(\d+)\s+maximum resident", text)] or [0])

at = [k for k in sec if k[0] == "7.5"]
print(f"D 7.5: {len(at)} finished solves, {sum(sec[k] for k in at):.0f} s on one thread each, "
      f"largest resident set {max(mem[k] for k in at) / 1e9:.1f} GB")
for k in sorted(at): print(f"  M {k[1]} J {k[2]}: {v[k]:.12f}  {sec[k]:.0f} s")

print("\nJ series of the other D (M, J, Delta, step from the J before)")
for D, M in (("7.5", 33), ("8", 33), ("8", 49), ("8", 57)):
    last = None
    for J in sorted(k[2] for k in v if k[0] == D and k[1] == M):
        d = v[D, M, J]
        print(f"  D {D} M {M} J {J}: {d:.12f}" + ("" if last is None else f"  {d - last:+.2e}"))
        last = d
r8 = abs(v["8", 49, 5000] - v["8", 49, 4400]) / abs(v["8", 49, 4400] - v["8", 49, 3600])
print(f"  rate at D 8 M 49: step 4400-5000 over step 3600-4400 = {r8:.1e}")

print("\nfit v(J) = L - C q^J at D 7.5 (two orders per M, so r = q^600 is assumed, not fitted)")
for M in (49, 57):
    a, b = v["7.5", M, 5000], v["7.5", M, 5600]
    for r in (r8, 0.05, 0.1, 0.25, 0.5):
        print(f"  M {M} r {r:.1e}: L = {limit(a, b, r):.12f}, L - fast = {limit(a, b, r) - FAST:+.1e}")
    need = (FAST - b) / (FAST - a)
    print(f"  M {M}: L equals the fast value at r = {need:.3f}  (q per 100 orders {need ** (1 / 6):.2f})")
