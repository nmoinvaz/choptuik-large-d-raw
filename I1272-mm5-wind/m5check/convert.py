"""I1272-mac/m5/<tag>_grid.jsonl (grid5.py's records) -> conv_<tag>.jsonl in m7_wind.py's grid format (a point counts
as solved when grid5.py's read did: no failure and r3 < 0.1)."""
import json
import sys
for t in sys.argv[1:]:
    with open(f"conv_{t}.jsonl", "w") as out:
        for line in open(f"{t}_grid.jsonl"):
            r = json.loads(line)
            ok = not r.get("fail") and r["r3"] < 0.1
            out.write(json.dumps({"i": r["i"], "j": r["j"], "A": repr(r["A"]), "w": repr(r["w"]),
                                  "status": "converged" if ok else "fail",
                                  "r1": [repr(x) for x in r["r1"]] if ok else None}) + "\n")
