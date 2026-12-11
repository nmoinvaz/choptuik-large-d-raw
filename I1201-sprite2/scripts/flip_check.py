#!/usr/bin/env python3
"""Addendum / controls2 B1: the verdict-flip controls on today's table.  flip_check.py R5_DIR REAL_DIR
Truth P must read "power" and truth finite must read "finite", on each of seeds 1 to 3 (controls2/CRITERIA.md B1).  Exit 1 if any control misses."""
import os, sys
sys.path.insert(0, os.path.expanduser("~/w1201b/solver/lowd_law"))
import controls2_report as C
import summary
r5 = sys.argv[1]
bad = 0
for t, want in (("P", "power"), ("finite", "finite")):
    words = []
    for s in (1, 2, 3):
        o = C.merge(f"{r5}/B_{t}_s{s}")
        cnt, best, wins, ok, ident, miss = summary.verdict(o)
        word = best if ok else "undecided"
        words.append(word)
        print(f"truth {t} seed {s}: word {word}; cells finite/power/undecided {cnt['finite']}/{cnt['power']}/{cnt['undecided']}; identification below 0.9 in the windows giving {best}: {miss or 'none'}")
    n_ok = sum(w == want for w in words)
    bad += n_ok != 3
    print(f"  truth {t}: {n_ok} of 3 seeds read {want!r}  bar 3 of 3: {'PASS' if n_ok == 3 else 'FAIL'}")
print("failures:", bad)
sys.exit(1 if bad else 0)
