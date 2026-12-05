"""predicted verdicts of the split from the run JSONs of I1185b-dh370 (read before any rebuild): margin = unit / (|quoted| err),
err the worst audited call of the runs the check reads, via the chain's first function; the pilot's calls on the check's own path
are not read here and are of order 1e-16"""
import json, sys, os
RD = os.path.expanduser("~/Source/i1181s-dh370-work/rd/runs3")
items = json.load(open(os.path.expanduser("~/Source/i1181s-dh370-work/rb2/items.json")))
runs = {"real": json.load(open(f"{RD}/lam_fold_fit_real.json")), "planted": json.load(open(f"{RD}/raw_lam_fold_fit_planted.json"))}
def worst(j, key):
    return max((v["max_err"], v["max_err_result"]) for s in j["sites"] for k, v in s.get("by_via", {}).items() if k.split(">")[0] == key and "max_err" in v)
PLANTED = {"plants not as expected", "G: the chirped plant's r(C)"}
e = {"real": worst(runs["real"], "cmd_real"), "planted": worst(runs["planted"], "cmd_planted")}
print("worst err, err_result: real", e["real"], "planted", e["planted"])
def verd(m): return "OK" if m >= 10 else "WATCH" if m >= 1 else "BAD"
lf = [i for i in items if i["check"] == "lam_fold"]
pooled = (max(e["real"][0], e["planted"][0]), max(e["real"][1], e["planted"][1]))
for name, sel, ee in (("lam_fold (after split)", [i for i in lf if i["label"] not in PLANTED], e["real"]),
                      ("lam_fold_planted", [i for i in lf if i["label"] in PLANTED], e["planted"]),
                      ("lam_fold pooled (mutation, before the split)", lf, pooled)):
    ms = []
    for i in sel:
        d = abs(i["quoted"]) * ee[0]
        mr = abs(i["unit"]) / (abs(i["quoted"]) * ee[1]) if i["quoted"] else float("inf")
        m = abs(i["unit"]) / d if d else float("inf")
        ms.append((m, mr, i["label"]))
    from collections import Counter
    print(name, len(sel), "items: verdict", dict(Counter(verd(m) for m, _, _ in ms)), "verdict_result", dict(Counter(verd(m) for _, m, _ in ms)),
          "min margin %.3g (%s), min margin_result %.3g" % (min(ms)[0], min(ms)[2], min(x[1] for x in ms)))
    print("   BAD:", [l for m, _, l in ms if verd(m) == "BAD"])
