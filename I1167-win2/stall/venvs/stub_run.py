import os, runpy, sys, types
sys.path[:0] = [os.path.abspath("python"), os.path.abspath(".")]
stub = types.ModuleType("hpkernel._hpkernel"); stub.Solver = object
sys.modules["hpkernel._hpkernel"] = stub
sys.argv = ["stall_margin.py"] + sys.argv[1:]
runpy.run_path("stall_margin.py", run_name="__main__")
