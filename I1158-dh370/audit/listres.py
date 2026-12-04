import glob, json, os, sys
only = sys.argv[1] if len(sys.argv) > 1 else "nonequal"
for p in sorted(glob.glob("results/*.json")):
    r = json.load(open(p))
    for f, v in r["files"].items():
        st = v["status"]
        if only == "nonequal" and st == "equal":
            continue
        d = v.get("differ", "")
        n = v.get("lines", v.get("leaves", ""))
        mr = v.get("max_rel", "")
        mr = f"{mr:.2g}" if isinstance(mr, float) else mr
        print(f"{r['id']}\t{f}\t{st}\t{d}/{n}\tmax_rel={mr}\tstruct={v.get('structural','')}\t{v.get('kind','')}\texit={r['exit']}/{r['expected_exit']}")
