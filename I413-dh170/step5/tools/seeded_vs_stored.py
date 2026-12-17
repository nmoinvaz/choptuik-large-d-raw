# the steps the Mac seeded: each output of this run against the repository's file at ecf4904e (leaves bit for bit, wall-clock keys ignored; text with times masked)
# usage: seeded_vs_stored.py <archive solver/proof of the compare script> <this run's folder> <pristine solver/proof>
import os, sys, hashlib
proof, run, stored = sys.argv[1:4]
sys.path.insert(0, proof)
import step5_compare as C, step5_inventory as INV
ids = ["m5_chart", "box_M5_1e-10", "kr_M5_sub", "exp6a_M5_sub"] + [f"cover_M3_row{j}" for j in range(12)]
bad = 0
for s in INV.STEPS:
    if s["id"] not in ids:
        continue
    for o in s["out"]:
        a, b = os.path.join(run, o), os.path.join(stored, o)
        if not os.path.exists(a) or not os.path.exists(b):
            print(f"MISSING {s['id']} {o}: run {os.path.exists(a)} stored {os.path.exists(b)}"); bad += 1; continue
        ha, hb = hashlib.sha256(open(a, 'rb').read()).hexdigest()[:12], hashlib.sha256(open(b, 'rb').read()).hexdigest()[:12]
        if o.endswith(".json"):
            la, lb = C.load_leaves(a), C.load_leaves(b)
            nd = sum(1 for k in set(la) | set(lb) if la.get(k) != lb.get(k))
            print(f"{'ok  ' if nd == 0 else 'DIFF'} {s['id']} {o}: {len(la)} leaves, {nd} differ; bytes {'equal' if ha == hb else 'differ'}")
            bad += nd > 0
        else:
            eq = C.norm_text(a) == C.norm_text(b)
            print(f"{'ok  ' if eq else 'DIFF'} {s['id']} {o}: text equal after times masked: {eq}; bytes {'equal' if ha == hb else 'differ'}")
            bad += not eq
print("PROBLEMS", bad)
sys.exit(1 if bad else 0)
