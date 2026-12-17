#!/usr/bin/env python3
"""Write an exact --save-B file (#381) in the format of 7a36683, as lemma6_jump_M.enc_arb wrote it before #381: each
midpoint to int(prec * 0.302) + 10 digits and each radius to 25, at VI.PREC, with no "balls" key.

    python3 to_7a36683.py <choptuik-large-d/solver/proof> <exact B.json> <out.json>
"""
import json
import sys

sys.path.insert(0, sys.argv[1])
import lemma6_jump_M as J  # noqa: E402
import validated_int as VI  # noqa: E402
from flint import ctx  # noqa: E402

ctx.prec = VI.PREC
sb, V, X = J.load_B(sys.argv[2])
assert sb.get("balls") == J.EXACT, "not an exact B file"
n = int(ctx.prec * 0.302) + 10


def old(a):
    return [a.mid().str(n, radius=False, more=True), a.rad().str(25, radius=False, more=True)]


def cell(z):
    return [old(z.real), old(z.imag)]


nd = V.nrows()
out = {k: v for k, v in sb.items() if k not in ("balls", "X", "B")}
out["X"] = [cell(z) for z in X]
out["B"] = [[cell(V[i, j]) for j in range(nd)] for i in range(nd)]
with open(sys.argv[3], "w") as fh:
    json.dump(out, fh)
