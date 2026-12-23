import sys, os
P = "/home/sprite/w366r/solver/proof/"
src = open(P + "b8m_lcj.py").read()
assert 'USTAR = arb("0.0081")' in src
src = src.replace('USTAR = arb("0.0081")', 'USTAR = arb("0.00850084")')
sys.argv = ["b8m_lcj.py"] + sys.argv[1:]
sys.path.insert(0, P); os.chdir(P)
exec(compile(src, P + "b8m_lcj.py", "exec"), {"__file__": P + "b8m_lcj.py", "__name__": "__main__"})
