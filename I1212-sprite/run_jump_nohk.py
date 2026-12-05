# Runs hp/jump.py as written, with a permissive stub for the hpkernel package that the sprite lacks (#1212 deviation).
# series_check reads only data/*.csv; no stubbed name is called on that path.
import runpy
import sys
import types


class Stub(types.ModuleType):
    def __getattr__(self, name):
        if name.startswith("__"):
            raise AttributeError(name)
        return lambda *a, **k: (_ for _ in ()).throw(RuntimeError(f"hpkernel stub called: {name}"))


for name in ("hpkernel", "hpkernel.driver"):
    sys.modules[name] = Stub(name)
sys.argv = ["jump.py"] + sys.argv[1:]
sys.path.insert(0, "/home/sprite/w1212/hp")
runpy.run_path("/home/sprite/w1212/hp/jump.py", run_name="__main__")
