"""margin_one.py DIR i ...: runs the author's nk_box.margin for node i of 55 (no change to the program), options as in box.json"""
import sys
sys.path.insert(0, "/home/sprite/w361box4rev/solver/inner_conv")
d, nodes = sys.argv[1], [int(v) for v in sys.argv[2].split(",")]
sys.argv = ["nk_box.py", "--Jc=130", "--Mc=71", "--M2=131", "--dN=170", "--d1=28", "--rho=41/1024"]
import nk_box, time
from fractions import Fraction
s = nk_box.Box(Fraction(21, 6250), Fraction(1, 198), 12, d, 76, 31)
for i in nodes:
    t = time.time(); r = nk_box.margin((s, 55, i)); print("node", r[0], "e", r[1], "weights", r[2], "balls", r[3], "largest (rise, radius, constant)", r[4], f"{time.time() - t:.0f} s", flush=True)
