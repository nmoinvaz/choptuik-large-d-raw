"""#1230 step 1 -> 2/3: gather coords.py's outputs and avail.json into coords_all.json.
  python3 collect.py avail.json coords1.json [coords2.json ...] --out=coords_all.json
coords_all.json: Ds (ints, sorted), c[str(D)] (24 strings, 40 digits), avail[k][str(D)], sizes[k] (rms of the coordinate over the D
it is used at), thresh. A D missing from the coordinate files is an error (all 22 are needed)."""
import json, sys
import mpmath as mp

mp.mp.dps = 60
pos = [a for a in sys.argv[1:] if not a.startswith("--")]
out = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--out=")), "coords_all.json")
av = json.load(open(pos[0]))
c = {}
for p in pos[1:]:
    for path, rec in json.load(open(p)).items():
        c[str(int(float(rec["D"])))] = rec["c"]
Ds = av["Ds"]
miss = [D for D in Ds if str(D) not in c]
if miss:
    sys.exit(f"missing coordinates at D {miss}")
sizes = []
for k in range(24):
    v = [mp.mpf(c[str(D)][k]) for D in Ds if av["avail"][k][str(D)]]
    sizes.append(float(mp.sqrt(mp.fsum(x * x for x in v) / len(v))))
json.dump(dict(Ds=Ds, c={str(D): c[str(D)] for D in Ds}, avail=av["avail"], sizes=sizes, thresh=av["thresh"],
               kfreeze=av["kfreeze"], M=av["M"]), open(out, "w"), indent=0)
print(f"wrote {out}: {len(Ds)} D, sizes v00 {sizes[0]:.2e} v10 {sizes[10]:.2e} v20 {sizes[20]:.2e} v22 {sizes[22]:.2e} v23 {sizes[23]:.2e}")
