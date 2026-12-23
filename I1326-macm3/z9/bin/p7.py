import json, sys, mpmath as mp
mp.mp.dps = 80
z = json.load(open(sys.argv[1]))['zero']
x = [mp.mpf(s) for s in z]
F3, F5 = (x[3] - 1j * x[2]) / 2, (x[5] - 1j * x[4]) / 2
F7 = F5 * F5 / F3
print(z[0], z[1], ",".join(z + [mp.nstr(-2 * F7.imag, 17), mp.nstr(2 * F7.real, 17)]))
