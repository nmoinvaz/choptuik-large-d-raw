"""law.py: the ladder's forecast (notes/ECHO_LADDER.md section 7: a polynomial in 1/(n+1) through the last k solutions) applied to the series' own values.
The values are read from the logs of blend.py (D 66, 74), conv_ladder.csv and the walks (D inf)."""
import csv, re
import numpy as np
O = "D:/choptuik-1326ser-out/"; L = "D:/choptuik-1326ser/solver/inner_conv/data/conv_ladder.csv"
def states(log):
    return {int(m[1]): dict(Delta=float(m[2]), A=float(m[3]), h3=float(m[4])) for m in re.finditer(r"state (\d): .*?Delta (\S+)  A (\S+)  h3 (\S+)", open(O + log).read())}
def walk(p):
    r = list(csv.DictReader(open(O + p)))[-1]; assert r["D"] == "inf", p; return dict(Delta=float(r["Delta"]), A=float(r["A"]), w=float(r["w_over_winf"]))
d66 = states("logs/bl66.log"); d74 = states("logs/bl74.log")
r7 = [r for r in csv.DictReader(open(L)) if r["solution"] == "7" and r["D"] == "66"][0]; d66[7] = dict(Delta=float(r7["Delta"]), A=float(r7["A"]), h3=0.1748)
dinf = {int(r["solution"]): dict(Delta=float(r["Delta"]), A=float(r["A"]), w=float(r["w_over_winf"])) for r in csv.DictReader(open(L)) if r["D"] == "inf"}
dinf[7] = walk("states/walk7/walk.csv")
try: dinf[6] = walk("states/walk6c/walk.csv")
except Exception as e: print("6 at D inf not there yet")
def fit(tab, key, n, k):
    ks = sorted(i for i in tab if i < n)[-k:]; assert len(ks) == k; x = [1 / (i + 1) for i in ks]
    return float(np.polyval(np.polyfit(x, [tab[i][key] for i in ks], k - 1), 1 / (n + 1)))
for tag, tab, keys in (("D 66", d66, ("Delta", "A", "h3")), ("D 74", d74, ("Delta", "A", "h3")), ("D inf", dinf, ("Delta", "A", "w"))):
    for n in sorted(tab): print(f"{tag} solution {n}: " + "  ".join(f"{k} {tab[n][k]:.6f}" for k in keys))
    for n in (7, 8):
        if not all(i in tab for i in range(n - 3, n)): continue
        for k in (3, 4, 5):
            if not all(i in tab for i in range(n - k, n)): continue
            got = "  ".join(f"{q} {fit(tab, q, n, k):.6f}" + (f" (off {fit(tab, q, n, k) - tab[n][q]:+.1e})" if n in tab else "") for q in keys)
            print(f"{tag} forecast of {n} from the {k} below it: {got}")
