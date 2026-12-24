import json
import sys

for f in sys.argv[1:]:
    print("==", f)
    for line in open(f):
        r = json.loads(line)
        m = r.get("moved")
        print(r["name"], r["A"], r["w"], r["ok"], r.get("status"), r.get("evals"), r.get("sec"),
              None if m is None else round(m, 4), r.get("ratios"), r.get("p"))
