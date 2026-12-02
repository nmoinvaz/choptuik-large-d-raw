"""#1098's kmax rule for D >= 2231 (recipe v2 amendment, 2026-11-26; v2 for patched tails, 2026-11-30): the tail runs to
kmax 23 and is extended to h25 when h23's release took a step or the fall from h19 to h21 is slow, r = |c21/c19| > 0.05.

c_k is harmonic k's own change of Delta: P_k - P_(k-2), where P_k = Delta after k's accepted outer steps + the pending
first-order dDelta logged at k's release. A pending left at a release is taken up by the next harmonic's steps, so P_k
counts it once. On an unpatched tail c_k is k's accepted change to within the pendings (about 1e-27 against c21's
1e-24); on a patched tail (patch_held2.py), where h17..h23 are released with no step, c_k is the move of the pending.

When |c21| and |c23| are both at or below --floor (1e-27), r is the ratio of two noise terms and carries nothing; the
falloff is then not measured, and kmax 23 suffices if h23 took no step. A c23 above the floor (a turn) or a c21 above
it with a slow fall extends the tail, as before. The geometric remainder past h21 (or past h23 in the floor case, at the
bar rate) is printed as information; err_tail is the record's.

Reads a tail's release_ls.jsonl (json only) and prints c19, c21, c23, r, h23's steps and pending, and the verdict;
exit 0 when kmax 23 suffices, 2 when h25 is needed, 1 when the log does not have h17..h23's releases yet.

    python3 kmax_rule.py TAIL/release_ls.jsonl [--k 23] [--rmax 0.05] [--floor 1e-27]
"""
import json
import sys
from decimal import Decimal, getcontext


def read(path):
    """Per harmonic: accepted change of Delta (ch), accepted steps, pending dDelta at release (pend)."""
    getcontext().prec = 60
    prev, ch, steps, pend = None, {}, {}, {}
    for line in open(path):
        if not line.strip():
            continue
        r = json.loads(line)
        h = r["harm"]
        if r.get("accepted") and "Delta" in r:
            d = Decimal(r["Delta"])
            if prev is not None:
                ch[h] = ch.get(h, Decimal(0)) + d - prev
            prev = d
            steps[h] = steps.get(h, 0) + 1
        if r.get("done"):
            pend[h] = Decimal(repr(r.get("dDelta_full") or 0.0))
    return ch, steps, pend


def rule(ch, steps, pend, k=23, rmax=0.05, floor=1e-27):
    """(exit code, message) of the kmax-k rule."""
    k0, k1, k2 = k - 6, k - 4, k - 2
    if any(j not in pend for j in (k0, k1, k2, k)):
        return 1, f"not yet: releases for h{sorted(pend)}, need h{k0}..h{k}"
    c = {j: ch.get(j, Decimal(0)) + pend[j] - pend[j - 2] for j in (k1, k2, k)}
    st = steps.get(k, 0)
    fl, rm = Decimal(str(floor)), Decimal(str(rmax))
    r = abs(c[k2] / c[k1]) if c[k1] else Decimal("inf")
    at_floor = abs(c[k2]) <= fl and abs(c[k]) <= fl
    if at_floor:
        ext = st > 0
        rem = float(abs(c[k]) * rm / (1 - rm))
        why = (f"|c{k2}|, |c{k}| at or below the floor {floor:g}: r not measured; remainder past h{k} at the bar rate "
               f"{rem:.2e}")
    else:
        ext = st > 0 or r > rm
        rem = float(abs(c[k2]) * r / (1 - r)) if r < 1 else float("inf")
        why = f"r {float(r):.3g} (bar {rmax}); the geometric remainder past h{k2} {rem:.2e}"
    msg = (f"c{k1} {float(c[k1]):+.3e}, c{k2} {float(c[k2]):+.3e}, c{k} {float(c[k]):+.3e}; {why} (information; "
           f"err_tail is the record's); h{k}: {st} steps, pending {float(pend[k]):+.2e}: "
           + (f"extend to h{k + 2}" if ext else f"kmax {k} suffices"))
    return (2 if ext else 0), msg


def main():
    a = sys.argv[1:]
    opt = dict(zip(a[1::2], a[2::2]))
    code, msg = rule(*read(a[0]), k=int(opt.get("--k", "23")), rmax=float(opt.get("--rmax", "0.05")),
                     floor=float(opt.get("--floor", "1e-27")))
    print(msg)
    return code


if __name__ == "__main__":
    sys.exit(main())
