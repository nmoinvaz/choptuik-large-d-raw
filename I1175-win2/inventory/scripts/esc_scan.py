# usage: python esc_scan.py FILE...   (nk.jsonl files). For each escalate event: the solves of that step (forward and the retry), the step's
# record, and the step before it.
import json, os, sys

for path in sys.argv[1:]:
    recs = []
    for line in open(path, encoding='utf-8', errors='replace'):
        line = line.strip()
        if not line:
            continue
        try:
            recs.append(json.loads(line.replace('NaN', 'null')))
        except Exception:
            pass
    print("==", os.path.basename(path), len(recs), "records")
    for i, r in enumerate(recs):
        if r.get("event") != "escalate":
            continue
        tag = r["tag"]
        base, _, itn = tag.rpartition(" it ")
        sol = [x for x in recs if x.get("event") == "solve" and x.get("tag") == tag]
        print(f"  escalate {tag!r} ({r.get('why')}, to {r.get('to')}) {r.get('utc')}")
        for x in sol:
            print(f"     solve: F {x['F']:.2e} eta {x['eta']:.1e} products {x['products']} res {x['res']:.1e} change {x['change']:.1e} "
                  f"central {x['central']} s {x['s']:.0f} dDelta {x['dDelta']:.2e}")
        nw = [x for x in recs[i + 1:] if x.get("event") == "newton" and x.get("tag") == base and str(x.get("it")) == itn]
        if nw:
            n = nw[0]
            print(f"     newton: it {n['it']} F {n['F']:.2e} -> {n['F_new']:.2e} dz {n['dz']:.1e} accepted {n['accepted']} cut {n.get('cut')} "
                  f"floor {n.get('floor')} central {n['central']} s {n['s']}")
        pv = [x for x in recs[:i] if x.get("event") == "newton" and x.get("tag") == base]
        if pv:
            p = pv[-1]
            print(f"     the step before: it {p['it']} F {p['F']:.2e} -> {p['F_new']:.2e} dz {p['dz']:.1e} accepted {p['accepted']} cut {p.get('cut')}")
