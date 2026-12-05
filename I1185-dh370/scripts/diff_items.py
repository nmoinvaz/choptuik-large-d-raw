import json, sys
a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2]))
for c in ("k20_stages", "k22_stages"):
    if c not in a or isinstance(a[c], str):
        print(c, a.get(c)); continue
    A = {r[0]: r for r in a[c]["items"]}; B = {r[0]: r for r in b[c]["items"]}
    rows = []
    for k in A:
        if k in B:
            rows.append((abs(B[k][1] - A[k][1]) / A[k][3], k, A[k][1], B[k][1], A[k][3]))
    rows.sort(reverse=True)
    print(f"{c}: before bad {a[c]['bad']} of {a[c]['n']}, after bad {b[c]['bad']} of {b[c]['n']} (shift_caught {b[c]['shift_caught']}); largest change in units:")
    for r in rows[:4]:
        print(f"   {r[0]:.3g} unit  {r[1][:70]}  {r[2]!r} -> {r[3]!r} (unit {r[4]:g})")
