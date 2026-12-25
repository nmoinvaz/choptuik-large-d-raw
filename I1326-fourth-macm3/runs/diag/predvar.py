# predvar.py : error in Delta of the three-point predictor from D 35, 32, 30, by the variable of the polynomial, for two targets
import json
import mpmath as mp

v = {35: "lift48/D35.npz.jsonl", 32: "lift48/D32.npz.jsonl", 30: "lift48/D30.npz.jsonl"}
v = {D: mp.mpf(json.loads(open(p).readlines()[-1])["Delta"]) for D, p in v.items()}
ref = {29: mp.mpf("2.23498692"), 28: mp.mpf("2.27059098")}
names = {"D": lambda D: mp.mpf(D), "1/D": lambda D: 1 / mp.mpf(D), "D^-1/2": lambda D: 1 / mp.sqrt(D), "1/(D-2)": lambda D: 1 / mp.mpf(D - 2)}
for t, want in ref.items():
    for name, f in names.items():
        x = {D: f(D) for D in v}
        val = mp.fsum(v[k] * mp.fprod((f(t) - x[m]) / (x[k] - x[m]) for m in v if m != k) for k in v)
        print(f"D {t} by {name}: {mp.nstr(val - want, 3)}")
