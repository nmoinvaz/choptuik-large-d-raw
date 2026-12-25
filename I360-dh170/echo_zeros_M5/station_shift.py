"""station_shift.py BOXJSON PREFIX IDX: W_055 = d^2 V_0 / dx_5^2 of the FD points (2 (m1 - Richardson centre) / delta^2, m1 the mean of s = +-1), and per row
the displacement x_i = (box W_05 - FD W_05) / W_055 that would explain the gap. If the box midpoint were W_05 at a point shifted along x_5, x_i is the same on every row."""
import sys, json
exec(open("/home/nathan/Source/out-360s5/station_cmp.py").read().split("print(\"stations")[0])
m1 = mean(1, 1); m2 = mean(2, 1); cen = rich_mean(1)
W055 = [2 * (a - b) / (delta * delta) for a, b in zip(m1, cen)]
W055b = [2 * (a - b) / (4 * delta * delta) for a, b in zip(m2, cen)]
bw = bx("W05")
xs = []
for i in range(n):
    if float(abs(W055[i]).upper()) > 0:
        xs.append(((bw[i] - W05fd[i]) / W055[i], i, float(abs(bw[i]).upper())))
print("row   |W_05|   x_i = (box - FD)/W_055 (real part)   [|W_055|/|W_05|]")
xs.sort(key=lambda z: -z[2])
for x, i, w in xs[:10]:
    print(f"{i:3d}  {w:.2e}   {float(x.real.mid()):+.3e}   {float(abs(W055[i]).mid())/w:.2e}")
v = np.array([float(x[0].real.mid()) for x in xs[:12]])
print(f"x_i over the 12 largest rows: median {np.median(v):+.3e}, spread (max-min)/|median| {(v.max()-v.min())/abs(np.median(v)):.2f}")
print(f"W_055 from +-2 vs +-1 (agree?): {gap(W055, W055b):.2e}")
