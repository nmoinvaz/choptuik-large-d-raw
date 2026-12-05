import sys, time
sys.path.insert(0, ".")
import check_numbers as C
for name in sys.argv[1:]:
    t = time.time()
    items = getattr(C, name)()
    bad = C.evaluate(items)
    print(f"{name}: {len(items) - len(bad)} of {len(items)} pass ({time.time() - t:.1f} s)")
    for label, v, q, unit, missing in bad:
        print(f"   FAIL {label}: computed {v!r}, quoted {q!r} (unit {unit:g}) {missing}")
