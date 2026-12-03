"""Digits lost by the head sum H_mu(nu): relative radius of H with omega a ball of radius RAD (0: arb's own ball at
PREC bits) for nu = 3..99, mu = 0."""
import sys
import time
sys.path.insert(0, "/Users/nathan/Source/choptuik-1135/solver/proof")
from flint import acb, arb, ctx  # noqa: E402
import route3_cancel as R  # noqa: E402


def H(nu, sh, prec, rad):
    ctx.prec = prec
    w = 2 * arb.pi() / arb("1.64389375")
    if rad is not None:
        w = arb(w.mid(), arb(rad).upper())
    wv = acb(w)
    amp = acb("0.7", "0.3")
    labels = [(1, acb(0, -1), 0), (-1, acb(0, 1), 0), (nu + sh, amp, 1)]
    if sh:
        labels.append((nu, acb(0), 1))
    j0 = max(2 * nu, 10)
    DR, _, _ = R.dr_builder(labels, nu, j0 + 2, wv, 1)
    s = arb(0)
    for jv in range(j0):
        s += abs(DR(jv) / amp)
    return s


for nu in (3, 11, 21, 41, 61, 81, 99):
    row = []
    for prec, rad in ((256, None), (512, None), (512, "1e-20"), (512, "1e-40"), (512, "1e-60")):
        t0 = time.time()
        s = H(nu, 0, prec, rad)
        row.append("%s/%s %.1e" % (prec, rad, float(s.rad()) / float(s.mid())))
    print("nu %2d  " % nu + "  ".join(row) + "  %.1f s" % (time.time() - t0), flush=True)
