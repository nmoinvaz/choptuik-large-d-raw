# Evaluates check_numbers.formula_table and formula_refit alone (the full run needs hpkernel) (#1212).
import sys
sys.path.insert(0, "/home/sprite/w1212")
import check_numbers as C
C.ROOT = "/home/sprite/w1212"
rc = 0
for fn in (C.formula_table, C.formula_refit):
    items = fn()
    bad = C.evaluate(items)
    print(f"{fn.__name__}: {len(items) - len(bad)} of {len(items)} items pass")
    for b in bad:
        print("FAIL", b)
        rc = 1
sys.exit(rc)
