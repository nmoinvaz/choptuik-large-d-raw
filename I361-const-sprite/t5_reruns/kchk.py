import sys
sys.path.insert(0, ".")
import lemmau_second as LU
c0 = LU.my_consts()
def show(c): return {k: (float(v) if not isinstance(v, (dict, list, tuple)) else "...") for k, v in c.items()}
print("my_consts", show(c0))
print("review 1: closes 4.034", LU.closes(4.034, "mine")[0], " 4.032", LU.closes(4.032, "mine")[0])
