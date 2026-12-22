"""scratch: the real growth rate by first_order_hier.find_lam (sch_lam's real basis, its own Newton). usage: findlam.py M xi1 lam0 x_csv"""
import sys
sys.path.insert(0, '/home/sprite/w1326g/solver/inner_pert')
import first_order_hier as H
M, xi1, lam0 = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
x = [float(v) for v in sys.argv[4].split(',')]
print("LAM", repr(H.find_lam(x, M, xi1, lam0)))
