import json, glob, collections, subprocess, sys, os
SP = os.path.dirname(os.path.abspath(__file__))
seen = collections.defaultdict(lambda: collections.Counter())
for f in glob.glob(SP + "/audit_*.json"):
    for loc, et, bt, n in json.load(open(f)):
        seen[loc][(et, bt)] += n
# the left sites (pre-F1 tree has the ten; the audit ran on that tree, so use the audit's line numbers of HEAD)
left = subprocess.run(["git", "show", "HEAD:solver/proof/check_la_sites.py"], capture_output=True, text=True, cwd=os.path.expanduser("~/Source/choptuik-1164")).stdout
sites = [l for l in open(SP + "/left_sites.txt").read().splitlines()]
bad = []; ok = []; unseen = []
for l in sites:
    loc = l.split(" in ")[0]
    if loc in seen:
        types = {et for et, _ in seen[loc]}
        (ok if types == {"builtins.int"} else bad).append((l, dict(seen[loc])))
    else:
        unseen.append(l)
print("int only:", len(ok), "non-int seen:", len(bad), "not run:", len(unseen))
for l, d in bad: print("NONINT", l, d)
open(SP + "/unseen.txt", "w").write("\n".join(unseen))
