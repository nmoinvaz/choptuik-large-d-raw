"""mktree.py SRC DST CSV: DST is a symlink copy of SRC except hp/data/delta_series.csv, which is CSV (a real file).
The checks read ROOT/hp/data/delta_series.csv; everything else is shared with SRC."""
import os
import shutil
import sys

src, dst, csv = (os.path.abspath(a) for a in sys.argv[1:4])
rel = sys.argv[4] if len(sys.argv) > 4 else "delta_series.csv"          # the file of hp/data to replace
if os.path.exists(dst):
    sys.exit(f"{dst} exists")
os.makedirs(os.path.join(dst, "hp", "data"))
for top in os.listdir(src):
    if top != "hp":
        os.symlink(os.path.join(src, top), os.path.join(dst, top))
for f in os.listdir(os.path.join(src, "hp")):
    if f != "data":
        os.symlink(os.path.join(src, "hp", f), os.path.join(dst, "hp", f))
for f in os.listdir(os.path.join(src, "hp", "data")):
    if f != rel:
        os.symlink(os.path.join(src, "hp", "data", f), os.path.join(dst, "hp", "data", f))
shutil.copy(csv, os.path.join(dst, "hp", "data", rel))
