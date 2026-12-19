"""I1302-mac-rs: each record's gates, and its --compare rows grouped by field (the largest over each family's blocks)"""
import json
import sys

for path in sys.argv[1:]:
    rec = json.load(open(path))
    print(f"== {path.split('/')[-1]}: ok {rec['ok']}, {rec['seconds']} s")
    for k, g in rec["gates"].items():
        print(f"  {k} {'pass' if g['ok'] else 'FAIL'}: " + ", ".join(f"{a} {v}" for a, v in g.items() if a not in ("ok", "blocks")))
    c = rec.get("compare")
    if not c:
        continue
    rows = c["rows"]
    groups = {}
    for r in rows:
        n = r["name"]
        key = n if r["block"] is None or n in ("p1", "c0", "m_h", "a_h") else n[0]
        groups.setdefault(key, []).append(r)
    print(f"  compare Delta {c['Delta_diff']:.6e}")
    for key, rs in groups.items():
        w = max(rs, key=lambda r: r["max_abs"])
        wr = max(rs, key=lambda r: r["rel"] or 0)
        print(f"  {key:>4}: {len(rs)} blocks, max|d| {w['max_abs']:.3e} ({w['name']}), max rel {wr['rel']:.3e} ({wr['name']})")
