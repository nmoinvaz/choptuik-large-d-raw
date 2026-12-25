"""memline.py W CENTRE J,M,N [n]: the traced peak of each line of BlockDD.assemble, largest first; n cuts the chunk in
the ratio n / 16465"""
import sys, tracemalloc, linecache
sys.path.insert(0, sys.argv[1])
import nk_second as ns

best, last = {}, [None]
def local(frame, event, arg):
    cur, pk = tracemalloc.get_traced_memory()
    if last[0] is not None: best[last[0]] = max(best.get(last[0], (0, 0)), (pk, cur))
    last[0] = frame.f_lineno if event == "line" else None; tracemalloc.reset_peak()
    return local
def glob(frame, event, arg):
    return local if frame.f_code is ns.BlockDD.assemble.__code__ else None

cen = ns.load_centre(sys.argv[2]); ns.RHO = (1, 48)
if len(sys.argv) > 4: ns.DD_BLOCK = round(ns.DD_BLOCK * int(sys.argv[4]) / 16465)
blk = tuple(int(x) for x in sys.argv[3].split(","))
tracemalloc.start()
D = ns.BlockDD.__new__(ns.BlockDD)
yf, cf, wf = cen.floats(); b = type("B", (), {})(); b.cen = cen; b.e = cen.exact(0.25)
b.B = ns.Block(ns.Float(cen.rho_num / cen.rho_den, wf), yf, cf, *blk, 5.0)
D.b, D.mut, D.C = b, None, ns.Coords(b.B); D.tables()
base = tracemalloc.get_traced_memory()[0]
sys.settrace(glob); D.assemble(cen.wi); sys.settrace(None)
n = D.C.n
for ln, (pk, cur) in sorted(best.items(), key=lambda t: -t[1][0])[:14]:
    print(f"peak {(pk - base) / 8 / n**2:6.2f}  held {(cur - base) / 8 / n**2:6.2f} n^2 doubles  line {ln}: {linecache.getline(ns.__file__, ln).strip()[:90]}")
