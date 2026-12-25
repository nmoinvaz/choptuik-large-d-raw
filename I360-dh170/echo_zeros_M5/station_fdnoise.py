"""station_fdnoise.py BOXJSON PREFIX IDX: the FD side's own consistency at a station: W_05 from the central difference of s = +-1 (delta), of s = +-2 (2 delta), and the Richardson combination,
as gaps to each other and to the box midpoint (all / max|W_05|)."""
import sys, json
exec(open("/home/nathan/Source/out-360s5/station_cmp.py").read().split("print(\"stations")[0].replace("box = json.load(open(sys.argv[1])); pre = sys.argv[2]; si = int(sys.argv[3])", "box = json.load(open(sys.argv[1])); pre = sys.argv[2]; si = int(sys.argv[3])"))
c1 = [(P[1][1][i] - P[-1][1][i]) / (2 * delta) for i in range(n)]
c2 = [(P[2][1][i] - P[-2][1][i]) / (4 * delta) for i in range(n)]
bw = bx("W05")
print(f"central +-1 vs central +-2: {gap(c1, c2):.2e}   (delta^2 term + noise)")
print(f"Richardson vs central +-1:  {gap(W05fd, c1):.2e}")
print(f"box vs central +-1 {gap(bw, c1):.2e}, box vs central +-2 {gap(bw, c2):.2e}, box vs Richardson {gap(bw, W05fd):.2e}")
v0 = max(float(abs(x).upper()) for x in bx("V0")); w0 = max(float(abs(x).upper()) for x in bw)
print(f"max|V_0| {v0:.2e}, max|W_05| {w0:.2e}, delta |W_05| / |V_0| {1e-22*w0/v0:.2e}")
