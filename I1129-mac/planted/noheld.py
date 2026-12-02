"""#1129 basin item: a copy of a ladder record with meta 'held' emptied, for join_start.py (which refuses held
harmonics). HeldS's offset enters only the horizon block's p rows as a constant (form_s.HeldS), so the path to x_J does
not read it and the planted residual F(z) - F(z0) cancels it. The state's values are copied unchanged.
Usage: noheld.py IN.npz OUT.npz"""
import sys
import json
import numpy as np

z = np.load(sys.argv[1])
d = {k: z[k] for k in z.files}
m = json.loads(str(d["meta"]))
print(f"{sys.argv[1]}: held {m.get('held')}, held_delta {m.get('held_delta') is not None}, kfreeze {m.get('kfreeze')}")
m["held_removed"] = m.get("held")
m["held"] = []
d["meta"] = np.array(json.dumps(m))
np.savez(sys.argv[2], **d)
w = np.load(sys.argv[2])
same = all(np.array_equal(w[k], z[k]) for k in z.files if k != "meta")
print(f"saved {sys.argv[2]}; arrays identical: {same}")
sys.exit(0 if same else 1)
