# closure.py TREE/solver/inner_amp MODULE: repository modules loaded by importing MODULE (isolated mode, script's dir added by hand)
import sys, os, importlib
d = os.path.abspath(sys.argv[1]); sys.path.insert(0, d)
before = set(sys.modules)
importlib.import_module(sys.argv[2])
root = os.path.abspath(os.path.join(d, "..", ".."))
for n, m in sorted(sys.modules.items()):
    f = getattr(m, "__file__", None)
    if f and os.path.abspath(f).startswith(root) and ".venv" not in f:
        print(os.path.relpath(os.path.abspath(f), root))
