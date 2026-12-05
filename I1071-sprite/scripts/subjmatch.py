#!/usr/bin/env python3
"""For each '+' commit of each branch, the main commit with the same (or near-same) subject.
usage: subjmatch.py REPO MAINREF ANALYSIS.json OUT.json"""
import sys, json, subprocess, re, difflib
repo, mainref, ana, out = sys.argv[1:5]
A = json.load(open(ana))
raw = subprocess.run(["git", "-C", repo, "log", "--format=%H%x1f%ad%x1f%s", "--date=short", mainref], capture_output=True, text=True).stdout.splitlines()
msgs = {}
for ln in raw:
    h, d, s = ln.split("\x1f", 2)
    msgs.setdefault(s.strip(), (h, d))
keys = list(msgs)
low = {k.lower(): k for k in keys}
res = {}
for b, r in A.items():
    rows = []
    for c in r["commits"]:
        s = c["subject"].strip()
        m = msgs.get(s)
        kind = "exact" if m else None
        if not m:
            cand = difflib.get_close_matches(s.lower(), list(low), n=1, cutoff=0.86)
            if cand:
                k = low[cand[0]]; m = msgs[k]; kind = f"near({difflib.SequenceMatcher(None, s.lower(), k.lower()).ratio():.2f}): {k[:70]}"
        rows.append(dict(hash=c["hash"], subject=s, main=(m[0] if m else None), main_date=(m[1] if m else None), kind=kind))
    res[b] = dict(n=len(rows), n_match=sum(1 for x in rows if x["main"]), rows=rows)
json.dump(res, open(out, "w"), indent=1)
