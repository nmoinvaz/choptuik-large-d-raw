"""tag.py CODE DIR a b K J M OPTIONS...: the fingerprint nk_box.py of folder CODE gives the box, by its own Box.tag()"""
import sys
from fractions import Fraction
code, folder, a, b, K, J, M, *opt = sys.argv[1:]
sys.argv = ["nk_box.py", *opt]
sys.path.insert(0, code)
import nk_box
t = nk_box.Box(Fraction(a), Fraction(b), int(K), folder, int(J), int(M)).tag()
print(*t)
