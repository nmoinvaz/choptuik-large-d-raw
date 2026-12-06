"""#1230 step 3: leave D 1000 out, fit v22 and v23 across D, predict D 1000, compare with the stored coordinate.
Criteria: criteria_step2.md as amended by criteria_step2_amendment.md (rule 3 reported, not scored; stop rule fixed there).
  ~/venv-i1157/bin/python -I fit_real.py coords_all.json V_D1000.json --out=fit_real.json [--target=1000] [--ks=22,23]
Per fitted coordinate k: the degree chosen of n fitted D; a = predicted - stored at the target; the three error bars (loo_nbr,
loo_rms, spread; none rigorous); the leave-one-out error at every fitted D; each against the error the coordinate may have for
1e-26 in Delta (1e-26 / |w_k|); the stop rule (LOO errors above 1e-20 at more than half of the fitted D, or degree >= 8 ->
"the fit does not reach the 1e-26 level" and no prediction quoted); w.a over the fitted coordinates.
The other coordinates are listed with their stored values only: no fit, no claim (w lies on v22 and v23).
--preview marks the output as a code-path check, not a result."""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mpmath as mp
import fitlib as fl

mp.mp.dps = 150
pos = [a for a in sys.argv[1:] if not a.startswith("--")]
arg = lambda n, d: next((a.split("=", 1)[1] for a in sys.argv if a.startswith(f"--{n}=")), d)
T = int(arg("target", "1000"))
KS = [int(x) for x in arg("ks", "22,23").split(",") if x]
LOO_BAR, DEG_BAR, TARGET_DELTA = mp.mpf("1e-20"), 8, mp.mpf("1e-26")
cj = json.load(open(pos[0]))
V = json.load(open(pos[1]))
w = [mp.mpf(s) for s in V["w"]]
Ds = cj["Ds"]
rows, wa = [], mp.mpf(0)
loo_tab = {}
for k in KS:
    fitD = [D for D in Ds if D != T and cj["avail"][k][str(D)]]
    ys = [mp.mpf(cj["c"][str(D)][k]) for D in fitD]
    stored = mp.mpf(cj["c"][str(T)][k])
    allow = TARGET_DELTA / abs(w[k])
    r = fl.fit(fitD, ys, targets=(T,))
    p = r["pred"][T]
    a = p["pred"] - stored
    loo = [(D, e) for D, e in r["loo"]]
    n_big = sum(1 for _, e in loo if abs(e) > LOO_BAR)
    stop = n_big > len(loo) / 2 or r["degree"] >= DEG_BAR
    if not stop:
        wa += w[k] * a
    loo_tab[k] = [(D, mp.nstr(e, 40)) for D, e in loo]
    rows.append(dict(k=k, n=len(fitD), degree=r["degree"], stored=mp.nstr(stored, 20), pred=mp.nstr(p["pred"], 40),
                     a=mp.nstr(a, 40), a_over_allow=mp.nstr(abs(a) / allow, 4), allow=mp.nstr(allow, 3),
                     loo_nbr=mp.nstr(p["loo_nbr"], 4), loo_rms=mp.nstr(r["loo_rms"], 4), spread=mp.nstr(p["spread"], 4),
                     nbrs=p["nbrs"], n_loo_above_1e20=n_big, stop=bool(stop), w=mp.nstr(w[k], 4),
                     wa=mp.nstr(w[k] * a, 4), by_degree={d: mp.nstr(v[0], 3) for d, v in r["by_degree"].items()}))
    print(f"\nv{k:02d}: {len(fitD)} fitted D, degree {r['degree']} chosen (stop rule: >= {DEG_BAR}), stored at D {T} {mp.nstr(stored, 20)}")
    print(f"  a = predicted - stored = {mp.nstr(a, 6)}  ({mp.nstr(abs(a) / allow, 3)} x the {mp.nstr(allow, 3)} allowed for 1e-26 in Delta)")
    print(f"  error bars: loo_nbr {mp.nstr(p['loo_nbr'], 4)} (D {p['nbrs']}), loo_rms {mp.nstr(r['loo_rms'], 4)}, spread {mp.nstr(p['spread'], 4)}")
    print(f"  LOO errors above 1e-20 at {n_big} of {len(loo)} D (stop rule: more than half); by degree (rms LOO): "
          + ", ".join(f"{d}:{mp.nstr(v[0], 2)}" for d, v in r["by_degree"].items()))
    print("  LOO error at every fitted D: " + "  ".join(f"{D}:{mp.nstr(e, 3)}" for D, e in loo))
    print("  -> " + ("the fit does not reach the 1e-26 level (stop rule); no prediction quoted as a start" if stop
                     else "stop rule not triggered"))
print(f"\nw.a over fitted coordinates not stopped: {mp.nstr(wa, 6)}  (1e-25 target; #1129's start 6.8e-16; ladder fit's Delta E 5.9e-24)")
others = []
for k in range(24):
    if k in KS:
        continue
    Dk = [D for D in Ds if cj["avail"][k][str(D)]]
    others.append(dict(k=k, D=Dk, c=[mp.nstr(mp.mpf(cj["c"][str(D)][k]), 20) for D in Dk]))
print("\nthe other coordinates, stored values only (no fit, no claim; w lies on v22 and v23):")
for o in others:
    print(f"  v{o['k']:02d}  " + "  ".join(f"D {D}: {c}" for D, c in zip(o["D"], o["c"])))
json.dump(dict(preview="--preview" in sys.argv, target=T, ks=KS, rows=rows, wa=mp.nstr(wa, 10), loo=loo_tab, others=others),
          open(arg("out", "fit_real.json"), "w"), indent=1)
