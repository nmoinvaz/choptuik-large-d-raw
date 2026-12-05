import json, sys, math
a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2]))
n = nch = 0; rows = []
for ck in a:
    ia = a[ck]['items']; ib = b.get(ck, {}).get('items', [])
    if a[ck]['status'] != b.get(ck, {}).get('status'):
        print(f"status differs for {ck}: {a[ck]['status']} {a[ck].get('why','')} vs {b.get(ck,{}).get('status')} {b.get(ck,{}).get('why','')}")
    if len(ia) != len(ib): print(f"{ck}: item counts {len(ia)} vs {len(ib)}")
    for x, y in zip(ia, ib):
        n += 1
        if x['val'] is None or y['val'] is None:
            if x['val_repr'] != y['val_repr']: nch += 1; rows.append((ck, x['label'], 'nonnumeric', x['val_repr'], y['val_repr'], x['unit']))
            continue
        if x['val'] != y['val']:
            nch += 1; rows.append((ck, x['label'], x['val'], y['val'], x['quoted'], x['unit']))
print(f"{n} items, {nch} with a changed value")
for r in rows:
    if r[2] == 'nonnumeric': print("  ", r); continue
    ck, lab, v0, v1, q, u = r
    print(f"  {ck} | {lab[:70]} | {v0!r} -> {v1!r} | diff {v1 - v0:+.2e} | quoted {q} unit {u:g} | diff/unit {(v1 - v0)/u:+.2e}")
