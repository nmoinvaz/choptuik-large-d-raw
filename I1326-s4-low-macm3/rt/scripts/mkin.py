"""mkin.py STATE.txt D OUT: the converter's input OUT.A.npz from a series state, with series_to_rt.py's first two maps only.

Needs LAPSE_TOP in the environment (src-topenv's series_to_grid.py).  No .rts is written here."""
import os
import subprocess
import sys

sys.path.insert(0, "/Users/nathan/Source/out-1326s4rt/src-topenv/solver/rt")
import series_to_rt as S

state, D, b = sys.argv[1:4]
if D == "12":
    sys.exit("D 12 is not wanted: the old start/12.rts is good")
print(f"{state}: D {D} Delta {S.series(state, D, b + '.series.npz'):.13f}; lapse top {os.environ['LAPSE_TOP']}", flush=True)
S.layout(D, b + ".like.npz")
r = subprocess.run([sys.executable, os.path.join(S.INNER, "series_to_grid.py"), "make", b + ".series.npz", b + ".like.npz", b + ".grid.npz", "--M=320"])
if r.returncode:
    sys.exit(r.returncode)
S.form_a(b + ".grid.npz", b + ".A.npz")
print(f"wrote {b}.A.npz", flush=True)
