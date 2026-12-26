"""pre.py D M J: one solve into states/ from the walked points' prediction, so that the walk at D starts close"""
import json, sys
sys.path.insert(0, "/Users/nathan/Source/out-1326s4low/dd/src/solver/inner_conv")
import series_low as S

out, D, M, J = "/Users/nathan/Source/out-1326s4low", sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
with open(f"{out}/walk.jsonl") as f: known = [(S.x_of(r["D"]), f"{out}/states/{r['states'][0]}") for r in map(json.loads, f) if r["solution"] == 4 and S.passes(r)]
known += [(S.x_of(v.split("=")[0]), v.split("=")[1]) for v in sys.argv[5:]]     # states not yet walked, as D=path
path, rec = S.solve(out, 4, D, M, J, 0.07, S.predict(known, S.x_of(D), M, J, 0.07))
print(f"D {D} M {M} J {J}: exit {rec['exit']}, Delta {rec.get('Delta')}, {rec['steps']} steps, {rec['seconds']:.0f} s")
sys.exit(rec["exit"])
