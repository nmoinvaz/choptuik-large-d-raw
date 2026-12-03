"""Complex mult-add count and kernel time of the head's exact recursion over a range of odd nu, per perturbation, with the counting of
prec_probe.py's ops(): the two-input convolutions of the inputs (pairs with at most one perturbation factor) up to
L = j0 + 5 terms, and four products per convolution term of the order-3 recursion up to J = j0 + 2. Prints Plan A
(every odd nu <= 99) and Plan B (odd nu up to the first nu where B7's closed form meets Lambda_head, minus 2)."""
import sys

SH = {"m": -2, "0": 0, "p": 2}


def ops(nu, pk):
    j0 = max(2 * nu, 10)
    J = j0 + 2
    L = J + 3
    n_seq = 4 if SH[pk] else 3
    pairs = sum(1 for gp in [0, 0, 1, 1][:n_seq] for gq in [0, 0, 1, 1][:n_seq] if gp + gq <= 1)
    lap = pairs * L * (L - 1) // 2
    rec = 4 * sum(2 * jv + 1 for jv in range(J + 1))
    return lap + rec


import re
U = {}
for line in open("microF.log"):
    m = re.match(r"(\w+) (\d+) exit 0 user ([\d.]+)", line)
    if m:
        U[(m.group(1), int(m.group(2)))] = float(m.group(3))
# gross kernel cost of one complex ball product inside a fold, loop overhead included (microF.sh)
MS = (U[("cmul", 5010)] - U[("cmul", 10)]) / 5000 * 1000
NET = MS - (U[("int", 5010)] - U[("int", 10)]) / 5000 * 1000
print("cmul %.3f ms per op gross, %.3f ms net of the loop (microF.log)" % (MS, NET))
for plan, top in (("A", {"m": 99, "0": 99, "p": 99}), ("B", {"m": 21, "0": 19, "p": 31})):
    tot = 0
    for pk in "m0p":
        n = sum(ops(nu, pk) for nu in range(3, top[pk] + 1, 2))
        tot += n
        print("plan %s  mu %s  odd nu 3..%d  mult-adds %.3e" % (plan, pk, top[pk], n))
    print("plan %s  total mult-adds %.3e  at %.2f ms each: %.1f min" % (plan, tot, MS, tot * MS / 1000 / 60))
