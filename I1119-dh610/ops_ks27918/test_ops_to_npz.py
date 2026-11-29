# a synthetic dump in the layout of ops.patch, to check ops_to_npz.py (run with the venv's python)
import os, struct, subprocess, sys, tempfile
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
d = tempfile.mkdtemp()
lx, ly, npart = 5, 3, 8
x = np.random.rand(lx, npart, 8); y = np.random.rand(ly, npart, 8)
b = (struct.pack("<7Q", lx, ly, npart, 10, 100, 7, 9) + struct.pack("<4i", 40, 50, 128, 424)
     + struct.pack("<24i", *range(24)) + x.tobytes() + y.tobytes())
open(d + "/pair0.bin", "wb").write(b)
r = subprocess.run([sys.executable, "-I", here + "/ops_to_npz.py", d + "/pair0.bin"], capture_output=True, text=True)
assert r.returncode == 0, r.stderr
z = np.load(d + "/pair0.npz")
assert (z["x"] == x).all() and (z["y"] == y).all()
assert z["s"].tolist() == list(range(8)) and z["frame_x"].tolist() == list(range(8, 16)) and z["frame_y"].tolist() == list(range(16, 24))
assert int(z["start_x"]) == 7 and int(z["start_y"]) == 9 and int(z["spread"]) == 50 and int(z["prec"]) == 424
# control: a truncated file must fail
open(d + "/pair1.bin", "wb").write(b[:-8])
r = subprocess.run([sys.executable, "-I", here + "/ops_to_npz.py", d + "/pair1.bin"], capture_output=True, text=True)
assert r.returncode != 0, "the truncated dump was accepted"
print("ops_to_npz ok")
