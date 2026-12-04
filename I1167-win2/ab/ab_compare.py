#!/usr/bin/env python3
"""ab_compare.py AB_DIR: the commands of cmds.txt run in work copy A (main e423f283) and in work copy B (the branch head), compared:
the stdout of each command (the times masked, as step5_compare reads text) and every file a command wrote (a file newer than
START_MARK in the work copy: JSON by its leaves without the wall-clock keys, anything else by its bytes with CR removed).
Prints one line per command and the list of files; exit 1 if anything differs."""
import hashlib
import os
import sys

sys.path.insert(0, "D:/choptuik-i1167/solver/proof")
import step5_compare as C  # noqa: E402

AB = sys.argv[1]
cmds = [ln.split("|", 1)[0] for ln in open(os.path.join(AB, "cmds.txt"), encoding="utf-8").read().splitlines() if ln.strip()]
bad = 0
print(f"{'command':18s} {'exit A/B':9s} {'stdout lines':13s} stdout")
for c in cmds:
    exits = {}
    for v in "AB":
        for ln in open(os.path.join(AB, f"out_{v}", "_exits.txt"), encoding="utf-8").read().splitlines():
            if ln.startswith(c + " exit "):
                exits[v] = ln.split()[2]
    ta = C.norm_text(os.path.join(AB, "out_A", c + ".out"))
    tb = C.norm_text(os.path.join(AB, "out_B", c + ".out"))
    same = ta == tb and exits.get("A") == exits.get("B")
    bad += not same
    print(f"{c:18s} {exits.get('A', '?')}/{exits.get('B', '?'):6s} {len(ta):4d}/{len(tb):<8d} {'equal' if same else 'DIFFERENT'}")
    if not same and ta != tb:
        d = [(x, y) for x, y in zip(ta, tb) if x != y][:2]
        print("      first differing lines:", d)


def written(root):
    mark = os.path.getmtime(os.path.join(AB, os.path.basename(root), "START_MARK"))
    out = {}
    for d, _, fs in os.walk(os.path.join(root, "solver")):
        if "__pycache__" in d:
            continue
        for f in fs:
            p = os.path.join(d, f)
            if os.path.getmtime(p) > mark and not f.endswith(".pyc"):
                out[os.path.relpath(p, root).replace(os.sep, "/")] = p
    return out


def digest(p):
    if p.endswith(".json"):
        return C.digest(p)
    return hashlib.sha256("\n".join(C.norm_text(p)).encode("utf-8")).hexdigest()    # text: the times masked


wa, wb = written(os.path.join(AB, "A")), written(os.path.join(AB, "B"))
print(f"\nfiles written: {len(wa)} in A, {len(wb)} in B")
for f in sorted(set(wa) | set(wb)):
    if f not in wa or f not in wb:
        bad += 1
        print(f"  ONLY IN {'A' if f in wa else 'B'}: {f}")
        continue
    same = digest(wa[f]) == digest(wb[f])
    bad += not same
    print(f"  {'equal    ' if same else 'DIFFERENT'} {f}  {digest(wa[f])[:16]}")
print(f"\n{bad} differences")
sys.exit(1 if bad else 0)
