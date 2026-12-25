"""fwd.py ROWS.json KEY M J rho [--it=N]: conv.py's own start (the formal series in u from the center row) and Newton"""
import json, sys
import numpy as np
import conv
rows = json.load(open(sys.argv[1])); key = sys.argv[2]; M, J, rho = int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]); it = int(sys.argv[6])
o = rows[key]; D = float(o["D"]); w = float(o["omega"]); row = [complex(float(x), float(y)) for x, y in o["coef"][0]][: (M + 1) // 2]
s = conv.Conv(M, J, rho, 1 / (D - 2)); A = abs(row[0]); H = [(-v.imag, v.real) for v in row[1:]]     # forward takes (B, C) with D_(0,mu) = C - i B
x = s.forward(A, w, H); P = np.abs(s.unpack(x)[0][:-1]).max(1); print("forward start: powers used", int((P > 0).sum()), f"|R| {np.linalg.norm(s.res(x)):.1e}", flush=True)
x, r, st = s.newton(x, it=it, show=True); print(conv.line(s, x, r, st), flush=True)
if r < 1e-8: conv.save(f"D:/choptuik-1326ser-out/states/fwd_{key.split('/')[-1]}_{M}_{J}_{rho}.npz", s, x)
