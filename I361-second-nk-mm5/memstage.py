"""memstage.py W CENTRE J,M,N: numpy bytes held and the peak inside each stage of the double-double block"""
import sys, tracemalloc, functools
sys.path.insert(0, sys.argv[1])
import nk_second as ns

def wrap(cls, name):
    f = getattr(cls, name)
    @functools.wraps(f)
    def g(*a, **k):
        cur0 = tracemalloc.get_traced_memory()[0]; tracemalloc.reset_peak()
        out = f(*a, **k)
        cur, pk = tracemalloc.get_traced_memory()
        print(f"mem {name:14s} held before {cur0/1e9:6.2f}  peak {pk/1e9:6.2f}  held after {cur/1e9:6.2f} GB  maxrss {ns.peak_GB():.2f}", flush=True)
        return out
    setattr(cls, name, g)

tracemalloc.start()
for n in ("tables", "assemble", "residual_all", "final", "check"): wrap(ns.BlockDD, n)
for n in ("window", "block_part"): wrap(ns.Bounds, n)
blk = tuple(int(x) for x in sys.argv[3].split(","))
ns.block_only(sys.argv[2], blk, (5.0, 4.0, 16.0), 130, 1000)
