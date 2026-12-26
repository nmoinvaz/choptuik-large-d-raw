"""jtest.py SOL RUN M D:J:a:J0:START ...: one solve each, 3 at a time, 1 thread each.  a "-" keeps the start's; J0 "-" or the power the start is
truncated to before it is re-expanded to a"""
import os
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, "D:/choptuik-1326s10/solver/inner_conv")
import ladder_low as W
import ladder_ten as T

T.low_priority()
sol, run, M, *cases = sys.argv[1:]; M = int(M); os.makedirs(run, exist_ok=True)


def one(case):
    D, J, a, J0, start = case.split(":", 4); J = int(J); s = W.load(start); a = s["a"] if a == "-" else float(a)
    if J0 != "-": s = W.shape(s, M, int(J0), s["a"])
    s = T.solve("D:/choptuik-1326s10-out/bin", run, sol, D, W.shape(s, M, J, a), 1)
    if s: print(f"RESULT D {D} M {M} J {J} a {a:g}: omega {s['wd']:.20f} A {s['A']:.10f} Delta {s['Delta']:.12f} decades {s['decades']:.0f} {s['seconds']:.0f} s", flush=True)


with ThreadPoolExecutor(3) as pool:
    list(pool.map(one, cases))
