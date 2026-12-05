#!/usr/bin/env python3
"""#1206 Amendment 6: how far each row group moves when its D is read as the double instead of the decimal of its string.

For a coefficient file, per group (dd and lowD, direct, tilted) of the primary scan's rows: max over rows of
|formula(D string) - formula(float D)| / sigma, and the row where it occurs. This is the formula's own sensitivity to the reader, not the
solver's: whether a dd or tilted row was solved at its double or at its decimal is not recorded. A group whose shift is far below 1 sigma
cannot decide it. Reported, not a rule.
    python3 row_shift.py COEF.json [COEF.json ...]
"""
import json
import os
import sys

import mpmath as mp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))     # -I drops the script's directory
import eval_check as EC  # noqa: E402
import scan_real as SR  # noqa: E402

mp.mp.dps = 60


def main():
    rows = SR.load(1e-25, 1.0, False)
    for path in sys.argv[1:]:
        j = json.load(open(path))
        c, ns = [mp.mpf(v) for v in j["c"]], mp.mpf(j["n_s_exact"])
        print(f"{os.path.basename(path)}: {len(rows)} rows")
        print(f"  {'group':8s} {'rows':>5s} {'max shift / sigma':>18s} {'at D':>12s} {'rows above 0.01 sigma':>22s} {'sigma there':>12s}")
        for g in ("dd", "direct", "tilted"):
            sh = [(abs(EC.delta_at(c, ns, mp.mpf(r.Ds)) - EC.delta_at(c, ns, mp.mpf(r.D))) / r.sigma, r) for r in rows if r.group == g]
            m = max(sh, key=lambda t: t[0])
            print(f"  {g:8s} {len(sh):5d} {float(m[0]):18.3g} {m[1].Ds:>12s} {sum(1 for t in sh if t[0] > 0.01):22d} {m[1].sigma:12.2e}")


if __name__ == "__main__":
    main()
