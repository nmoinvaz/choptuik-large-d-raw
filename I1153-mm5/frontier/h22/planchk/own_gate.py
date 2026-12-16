#!/usr/bin/env python3
"""own_gate.py LOG... [--limit=1e-20] [--mutate] : the |F| of each rii.py --check_only log (line "plan own; |F| x"); exit 0 when every one
is at most the limit, 1 otherwise or when a log has no such line. --mutate multiplies each by 1e30 and must fail."""
import re, sys
lim = next((float(a.split("=")[1]) for a in sys.argv if a.startswith("--limit=")), 1e-20)
mut = "--mutate" in sys.argv
bad = 0
for p in (a for a in sys.argv[1:] if not a.startswith("--")):
    try:
        m = re.search(r"plan own; \|F\| ([0-9.eE+-]+)", open(p).read())
    except OSError:
        m = None
    if not m:
        print(f"{p}: no own-plan |F| line: FAIL"); bad = 1; continue
    f = float(m.group(1)) * (1e30 if mut else 1)
    ok = f <= lim
    bad |= not ok
    print(f"{p.split('/')[-1][:-4]} own-plan |F| {f:.3e} (limit {lim:g}): {'ok' if ok else 'FAIL'}")
sys.exit(bad)
