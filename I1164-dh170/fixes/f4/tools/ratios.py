"""python3 ratios.py AUDIT_DIR...: per (script, fn) over every *.audit.json: calls, largest argument radius,
largest detla/old radius ratio, calls whose two results do not overlap, old-path exceptions, and which commands reach it."""
import collections, glob, json, os, sys

agg = collections.OrderedDict()
for d in sys.argv[1:]:
    for f in sorted(glob.glob(os.path.join(d, "*", "*.audit.json"))):
        cmd = os.path.basename(f).replace(".audit.json", "")
        for site, fn, calls, ar, ratio, nov, err in json.load(open(f)):
            k = (site.split(":")[0], fn)
            a = agg.setdefault(k, dict(calls=0, ar=0.0, ratio=0.0, nov=0, err=0, cmds=set(), at=""))
            a["calls"] += calls
            a["nov"] += nov
            a["err"] += err
            a["cmds"].add(cmd)
            a["ar"] = max(a["ar"], ar)
            if ratio > a["ratio"]:
                a["ratio"], a["at"] = ratio, site
print(f"{'script':26s} {'fn':10s} {'calls':>9s} {'max arg rad':>12s} {'max ratio':>10s} {'no-ovl':>6s} {'err':>4s}  worst site / commands")
for (s, fn), a in sorted(agg.items(), key=lambda kv: -kv[1]["ratio"]):
    print(f"{s:26s} {fn:10s} {a['calls']:9d} {a['ar']:12.2e} {a['ratio']:10.4g} {a['nov']:6d} {a['err']:4d}  {a['at']} {','.join(sorted(a['cmds']))}")
