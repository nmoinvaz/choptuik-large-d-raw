"""trim.py IN.json OUT.json THR: forecast only. nk_second.py's center with every entry of modulus below THR set to 0 and the arrays
cropped to what is left, so that second_forecast_361.py's path sums run over fewer terms.  Prints the l1 norm of what was dropped."""
import json, sys
import numpy as np

d = json.load(open(sys.argv[1])); S = d["S"]; thr = float(sys.argv[3]); unit = 2.0 ** -S
a = {k: np.array([[int(x) for x in r] for r in d[k]], dtype=object) for k in ("Yre", "Yim", "cre", "cim")}
keep, dropped = {}, []
for k in ("Y", "c"):
    mod = np.hypot(np.array(a[k + "re"], float), np.array(a[k + "im"], float)) * unit
    keep[k] = mod >= thr; dropped.append(float(mod[~keep[k]].sum()))
    for p in ("re", "im"): a[k + p][~keep[k]] = 0
both = keep["Y"] | keep["c"]; J = int(np.nonzero(both.any(1))[0].max()) + 1; M = (both.shape[1] - 1) // 2
h = int(np.abs(np.nonzero(both.any(0))[0] - M).max()); h += 1 - h % 2
for k, v in a.items(): d[k] = [[str(x) for x in row[M - h:M + h + 1]] for row in v[:J]]
if S > 128:                                                                  # second_forecast_361.py reads the 2^-128 grid only
    down = lambda x: str((int(x) + (1 << (S - 129))) >> (S - 128))
    for k in ("Yre", "Yim", "cre", "cim"): d[k] = [[down(x) for x in r] for r in d[k]]
    d["w"] = down(d["w"]); d["S"] = 128
json.dump(d, open(sys.argv[2], "w"))
print(f"thr {thr:g}: kept J {J} rows, |mu| <= {h}; nonzeros Y {int(keep['Y'].sum())}, c {int(keep['c'].sum())}; dropped l1 Y {dropped[0]:.2e}, c {dropped[1]:.2e}")
