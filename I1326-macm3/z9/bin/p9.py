import json, sys, mpmath as mp
mp.mp.dps = 80
z = json.load(open(sys.argv[1]))['history'][-1]['p_out']
x = [mp.mpf(s) for s in z]
F5, F7 = (x[5] - 1j * x[4]) / 2, (x[7] - 1j * x[6]) / 2
F9 = F7 * F7 / F5
print(z[0], z[1], ",".join(z + [mp.nstr(-2 * F9.imag, 17), mp.nstr(2 * F9.real, 17)]))
