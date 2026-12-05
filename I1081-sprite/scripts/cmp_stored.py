#!/usr/bin/env python3
"""Compare stored c1check step logs (raw-data repo) with a fresh new-code log. Usage: cmp_stored.py FRESH.log STORED.log...
The stored step log's first line is the command (skipped); the fresh log's trailing 'exit'/'wall' lines are skipped.
Per stored file: IDENTICAL, or the lines that differ (a line only in the fresh log is a diagnostic line added by 432a4b23)."""
import difflib, sys
fresh = [l.rstrip("\n") for l in open(sys.argv[1]) if not l.startswith(("exit ", "wall "))]
for p in sys.argv[2:]:
    st = [l.rstrip("\n") for l in open(p)][1:]
    d = [l for l in difflib.unified_diff(st, fresh, "stored", "fresh", lineterm="", n=0) if not l.startswith(("---", "+++", "@@"))]
    print(f"{'IDENTICAL' if not d else 'DIFFERS  ':9} {p}")
    for l in d:
        print("     ", l[:150])
