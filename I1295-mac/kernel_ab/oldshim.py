"""Run a script with hpkernel.Solver wrapped so that set_tilt drops an empty eighth argument (the tilt grid), which
kernels built before the grid existed do not take. Usage: python oldshim.py SCRIPT ARGS..."""
import runpy
import sys

import hpkernel
import hpkernel.driver

_Solver = hpkernel.Solver


class Solver:
    def __init__(self, *a, **k):
        object.__setattr__(self, "_s", _Solver(*a, **k))

    def __getattr__(self, name):
        return getattr(self._s, name)

    def __setattr__(self, name, value):
        setattr(self._s, name, value)

    def set_tilt(self, *a):
        if len(a) == 8:
            if a[7] is not None:
                raise SystemExit("oldshim: a tilt grid was given; this kernel has no grid")
            a = a[:7]
        return self._s.set_tilt(*a)


hpkernel.Solver = Solver
hpkernel.driver.Solver = Solver
sys.argv = sys.argv[1:]
runpy.run_path(sys.argv[0], run_name="__main__")
