import runpy, sys
sys.path.insert(0, ".")
import fixed_point_M as FPM
d = list(FPM.run_M.__defaults__)
assert d[3] == 320
d[3] = 384
FPM.run_M.__defaults__ = tuple(d)
sys.argv = sys.argv[1:]
runpy.run_path(sys.argv[0], run_name="__main__")
