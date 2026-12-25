#!/usr/bin/env python3
"""disc_only.py ARGS...: nk_box_second.py (the copy in old_program) stopped right after its disc step, where Lemma 1
is applied on the complex disc.  Exit 0: the Lemma closes; 1: "Lemma 1 does not close".  Writes no record."""
import sys

sys.path[:0] = ["/Users/nathan/Source/out-361low2/old_program", "/Users/nathan/Source/choptuik-361box3/solver/inner_conv"]
import nk_box_second as nk

say = nk.say


def stop(msg):
    say(msg)
    if msg.startswith("disc:"): raise SystemExit(0)


nk.say = stop
sys.argv = ["nk_box_second.py"] + sys.argv[1:]
sys.exit(nk.main())
