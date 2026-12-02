"""#1129: w_k a_k summed over the frozen vectors' groups (k 0-19, 20-21, 22-23) from realstart_avec.py's json.
    realstart_sums.py [realstart/avec.json]
Check: the three groups add to the json's pred to 1e-12 relative. Control: dropping group k 0-19 must fail it
for every start. Exit 0 iff the check passes and the control fires."""
import json
import sys

d = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "realstart/avec.json"))
ok, fired = True, True
for nm, r in d.items():
    t = [r["w"][k] * r["a"][k] for k in range(len(r["a"]))]
    g = [sum(t[:20]), sum(t[20:22]), sum(t[22:])]
    rel = abs(sum(g) / r["pred"] - 1)
    rc = abs((g[1] + g[2]) / r["pred"] - 1)
    ok, fired = ok and rel <= 1e-12, fired and rc > 1e-12
    print(f"{nm}: k 0-19 {g[0]:+.3e} (largest term {max(abs(x) for x in t[:20]):.3e}); k 20-21 {g[1]:+.3e}; "
          f"k 22-23 {g[2]:+.3e}; sum {sum(g):+.4e} against {r['pred']:+.4e} (rel {rel:.1e}); "
          f"control without k 0-19 rel {rc:.1e}")
print(f"realstart_sums: {'check PASS, control fired' if ok and fired else 'check or control wrong'}; "
      f"rc {0 if ok and fired else 1}")
sys.exit(0 if ok and fired else 1)
