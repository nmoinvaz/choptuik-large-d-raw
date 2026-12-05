#!/usr/bin/env python3
"""check_replay.py DIAG.json REC.jsonl [--mutate]: the replay's lam sequence and F_new must match the polish record's history
(F_new to 1e-6 relative; stalled iterate: lam 0.0 in the record, no accepted trial in the replay). Exit 1 on a mismatch.
--mutate shifts the record's first F_new by 1e-3 relative and must fail."""
import json
import sys

d = json.load(open(sys.argv[1]))
h = json.loads(open(sys.argv[2]).readline())["hist"]
mut = "--mutate" in sys.argv
bad = 0
n = min(len(d["iters"]), len(h))
for b, r in zip(d["iters"][:n], h[:n]):
    fn = r.get("F_new")
    if mut and b["it"] == 0 and fn is not None:
        fn *= 1 + 1e-3
    if r["lam"] == 0.0:
        ok = bool(b.get("stalled")) and "lam" not in b
        print(f"it {b['it']}: record lam 0.0 (stalled), replay stalled {bool(b.get('stalled'))}  {'ok' if ok else 'MISMATCH'}")
    else:
        ok = b.get("lam") == r["lam"] and abs(b["F_new"] - fn) <= 1e-6 * abs(fn)
        print(f"it {b['it']}: lam {r['lam']} vs {b.get('lam')}  F_new {fn:.6e} vs {b.get('F_new', float('nan')):.6e}  {'ok' if ok else 'MISMATCH'}")
    bad += not ok
print(f"iterates compared {n} of record {len(h)} / replay {len(d['iters'])}; mismatches {bad}")
sys.exit(1 if bad else 0)
