"""Planted check of #1214: the enumerator's relations on the four toys, then the numerics (toy_numeric.py).
python planted_check.py; exit 0 iff every pre-registered rule holds. The mutated toys are the controls: the
unmutated relation must fail on them."""
import subprocess
import sys

import sympy as sp

import balance as B

ok = True


def rels(k, kc, with_c):
    S = B.toy_system(k, kc, 0.30, with_c)
    out = []
    for b in S.enumerate():
        out.append((b["a"], b.get("c", "n/a"), [str(r) for r in S.relations(b, [S.vs[0]])]))
    return out


want = {
    "T1 (k=1)": (rels(1, 1, False), [(frozenset({"A2", "A3"}), "n/a", ["Eq(beta, 4/5)"])]),
    "T2 (k=1, kc=1): c-eq has no power-law balance": (rels(1, 1, True), [(frozenset({"A2", "A3"}), None, ["Eq(beta, 4/5)"])]),
    "T1 mutated (k=2)": (rels(2, 2, False), [(frozenset({"A2", "A3"}), "n/a", ["Eq(beta, 13/10)"])]),
    "T2 mutated (kc=2): c frozen": (rels(1, 2, True), [(frozenset({"A2", "A3"}), frozenset({"C1"}), ["Eq(beta, 4/5)"])]),
}
for name, (got, exp) in want.items():
    good = got == exp
    ok &= good
    print("enumerator %-48s %s   got %s" % (name, "PASS" if good else "FAIL", got))
# the unmutated relation must not survive on the mutated toy (control that the comparison can fail)
good = rels(2, 2, False)[0][2] != ["Eq(beta, 4/5)"]
ok &= good
print("enumerator control: unmutated relation absent on T1 mutated: %s" % ("PASS" if good else "FAIL"))
r = subprocess.run([sys.executable, "toy_numeric.py"], capture_output=True, text=True)
print(r.stdout.strip())
ok &= r.returncode == 0
print("PLANTED CHECK:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
