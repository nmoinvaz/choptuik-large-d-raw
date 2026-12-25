# forecast_rt.py : Delta below D 30 by polynomials in 1/(D - 2) through the 48-point Gundlach values, three point sets
import json
import mpmath as mp

mp.mp.dps = 30
v = {D: mp.mpf(json.loads(open(f"{'top33' if D in ('30',) else 'lift48'}/D{D}.npz.jsonl").readlines()[-1])["Delta"])
     for D in ("30", "32", "35", "40", "42.75")}
v["46"] = mp.mpf(json.loads(open("pilot/lr46/m48_h23.npz.jsonl").readlines()[-1])["Delta"])
sets = dict(three=["30", "32", "35"], four=["30", "32", "35", "40"], all=list(v))
for D in [mp.mpf(a) for a in __import__("sys").argv[1:]] or (29, 27, 25, 22, 20):
    out = []
    for name, s in sets.items():
        x = [1 / (mp.mpf(k) - 2) for k in s]
        at = 1 / mp.mpf(D - 2)
        val = mp.fsum(v[k] * mp.fprod((at - x[m]) / (x[j] - x[m]) for m in range(len(x)) if m != j) for j, k in enumerate(s))
        out.append(f"{name} {mp.nstr(val, 9)}")
    print(f"D {D}: " + ", ".join(out))
