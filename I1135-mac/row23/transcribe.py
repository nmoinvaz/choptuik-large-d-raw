"""Row 23 (#1135): the stored forcings of L2Forcing.lean equal those of data/l2_c2_forcing.json.

Reads F2W, F2E, F0W, F0E, GW and GE from the Lean file (the expression after `=>`), parses them with sympy and
subtracts the JSON's `l2`, `l0` and `G` rows. Exits 1 on any nonzero difference.
--mutate=N scales the N-th integer coefficient of F2W by 2 before the comparison; the check must then fail.

Usage: python3 transcribe.py LEAN_FILE JSON_FILE [--mutate=N]
"""
import json
import re
import sys

import sympy as sp

lean_path, json_path = sys.argv[1], sys.argv[2]
mutate = None
for a in sys.argv[3:]:
    if a.startswith("--mutate="):
        mutate = int(a.split("=")[1])

src = open(lean_path, encoding="utf-8").read()
data = json.load(open(json_path, encoding="utf-8"))
syms = {f"P{k}": sp.Symbol(f"P{k}") for k in range(1, 5)} | {f"C{k}": sp.Symbol(f"C{k}") for k in range(4)}


def lean_expr(name):
    m = re.search(rf"^def {name} : Jet → ℝ\n  \| ⟨[^⟩]*⟩ =>\s*(.*?)\n\n", src, re.S | re.M)
    if m is None:
        sys.exit(f"{name}: not found")
    text = " ".join(m.group(1).split())
    if mutate is not None and name == "F2W":
        nums = list(re.finditer(r"\b\d+\b", text))
        n = nums[mutate]
        text = text[: n.start()] + str(2 * int(n.group())) + text[n.end():]
        print(f"mutated F2W coefficient {mutate}: {n.group()} -> {2 * int(n.group())}")
    return sp.sympify(text.replace("^", "**"), locals=syms)


pairs = [("F2W", "l2", "W"), ("F2E", "l2", "E^t_t"), ("F0W", "l0", "W"), ("F0E", "l0", "E^t_t"),
         ("GW", "G", "W"), ("GE", "G", "E^t_t")]
bad = 0
for name, key, row in pairs:
    d = sp.simplify(lean_expr(name) - sp.sympify(data[key][row], locals=syms))
    print(f"{name} - {key}[{row}]: {d}")
    bad += d != 0
print("PASS" if bad == 0 else f"FAIL: {bad} of {len(pairs)} differ")
sys.exit(1 if bad else 0)
