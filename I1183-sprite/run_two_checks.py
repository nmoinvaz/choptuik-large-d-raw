# run_two_checks.py: the two check_numbers.py checks that read the stored matter fits, evaluated as main() does, plus main()'s
# one-unit-shift selftest on their items (check_numbers.py itself cannot run here: its hopf_law check imports hpkernel, which is not built)
import sys
sys.path.insert(0, "/home/sprite/w1183")
import check_numbers as C
for fn in (C.other_matter_ell, C.other_matter_sigma):
    items = fn()
    bad = C.evaluate(items)
    caught = sum(1 for it in items if C.evaluate([it], shift=True))
    print(f"{fn.__name__:20s} {len(items) - len(bad)} of {len(items)} pass; one-unit shift rejected for {caught} of {len(items)}")
    for label, v, q, unit, missing in bad:
        print("   FAIL", label, v, q, unit, missing)
