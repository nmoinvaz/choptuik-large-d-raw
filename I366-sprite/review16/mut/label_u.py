import sys, os
P = "/home/sprite/w366r/solver/proof/"
src = open(P + "b5_label.py").read()
n = src.count('run(ZL="0.0081", ncell=30, verbose=False, scale=scale)')
assert n == 1
src = src.replace('run(ZL="0.0081", ncell=30, verbose=False, scale=scale)', 'run(ZL="0.00850084", ncell=30, verbose=False, scale=scale)')
sys.argv = ["b5_label.py", "check"]
sys.path.insert(0, P); os.chdir(P)
exec(compile(src, P + "b5_label.py", "exec"), {"__file__": P + "b5_label.py", "__name__": "__main__"})
