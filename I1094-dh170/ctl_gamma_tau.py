import sys
sys.path.insert(0, sys.argv[1])
import check_numbers as cn
path = sys.argv[2] if len(sys.argv) > 2 else None
items = cn.gamma_tau_3044(path)
bad = 0
for label, comp, quoted, unit, _ in items:
    ok = abs(comp - quoted) <= unit / 2
    bad += not ok
    print(f"{'pass' if ok else 'FAIL'}  {label}: computed {comp!r}, quoted {quoted!r}, unit {unit}")
print(f"{len(items) - bad} of {len(items)} pass")
sys.exit(1 if bad else 0)
