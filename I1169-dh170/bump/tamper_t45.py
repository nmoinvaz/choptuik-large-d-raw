"""The control of `ref --compare=T45-win/scratch/t45/diag/ref_new.json` for a machine that checks against the Windows
reference: one hash character of M 48 changed in a copy, as run_bump.sh does for T81/ref_main.json.

    python3 tamper_t45.py T45-win/scratch/t45/diag/ref_new.json OUT.json
"""
import json
import sys

d = json.load(open(sys.argv[1]))
k = sorted(d["48"])[0]
v = d["48"][k]
d["48"][k] = v[:-1] + ("0" if v[-1] != "0" else "1")
json.dump(d, open(sys.argv[2], "w"), indent=1)
print(f"ref M 48 {k}: last character of {v[:16]}... changed")
