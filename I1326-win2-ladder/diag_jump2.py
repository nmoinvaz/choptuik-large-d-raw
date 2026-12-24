"""where the Newton step of the march lives: by block, by harmonic and along the time shift. argv: seed.npz dD kf ks"""
import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import numpy as np, mpmath as mp
from multidouble import DDLu
from ladder_reduce import C, move
from ladder_8up_march import load_o, delta, own_tail, setup, Full
mp.mp.dps = 70
path, dD, kf, ks = sys.argv[1], mp.mpf(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
paths = path.split(",")
z8, meta = load_o(paths[-1])
if len(paths) == 2:
    from ladder_8up_march import predict
    a8, am = load_o(paths[0])
    z8 = predict([(mp.mpf(am["D_str"]), [np.asarray(p) for p in a8[:4]]), (mp.mpf(meta["D_str"]), [np.asarray(p) for p in z8[:4]])],
                 mp.mpf(meta["D_str"]) + dD)
D = mp.nstr(mp.mpf(meta["D_str"]) + dD, 12)
M, K = int(meta["M"]), len(meta["nodes"])
z, q = own_tail([C(np.array(p)) for p in z8[:4]], M, kf, 23)
c = setup(dict(meta, D=float(D), D_str=D), D, kf, ks, 2, z[0])
c.tie_tail({n: v for n, v in q.items() if n > kf})
full, s = Full(c), (np.zeros(0), np.zeros(0))
f = full.F(z, s)
for it in range(int(sys.argv[5])):
    d = DDLu(*full.border(z)).solve(C(-np.asarray(f[0])), C(-np.asarray(f[1])))
    z = move(z, np.asarray(d[0]), np.asarray(d[1]))
    f = full.F(z, s)
J = full.border(z)
dz = np.asarray(DDLu(*J).solve(C(-np.asarray(f[0])), C(-np.asarray(f[1])))[0])
w = full.w
names = ["p1", "c0"] + [f"{v}({x:g})" for x in meta["nodes"] for v in ("p", "m", "c")] + ["m_h"]
odd = [True, False] + [True, True, False] * K + [True]
th = np.pi * np.arange(M) / M


def coef(v, is_odd):
    n = np.arange(1 if is_odd else 0, M, 2)
    a = np.array([(2 if k else 1) / M * np.sum(v * np.exp(1j * k * th)) for k in n])
    return n, a


def ddt(v, is_odd):
    n, a = coef(v, is_odd)
    return sum(np.real(-1j * k * x.conjugate() * np.exp(1j * k * th) if False else 0 * th) for k, x in zip(n, a)) + \
        sum(k * (-x.real * np.sin(k * th) + x.imag * np.cos(k * th)) for k, x in zip(n, a))


shift = np.zeros(len(dz))
print(f"D {D}, kf {kf}, ks {ks}: |F| {np.abs(np.asarray(f[0])).max():.1e}, largest weighted step {np.abs(w * dz).max():.2e}, "
      f"Delta's step {dz[-1]:.2e}")
rows = []
for i, (name, o) in enumerate(zip(names, odd)):
    v, x = (w * dz)[i * M:(i + 1) * M], z[0][i * M:(i + 1) * M]
    shift[i * M:(i + 1) * M] = ddt(np.asarray(x), o)
    n, a = coef(v, o)
    low, high = np.linalg.norm(a[n <= kf]), np.linalg.norm(a[n > kf])
    top = n[np.argmax(np.abs(a))]
    rows.append((np.linalg.norm(v), name, high / max(np.hypot(low, high), 1e-300), top))
tot = np.linalg.norm(w * dz)
print("blocks by size (share of the step's norm, its part above harmonic kf, its largest harmonic):")
for size, name, hi, top in sorted(rows, reverse=True)[:6]:
    print(f"  {name:8s} {size / tot:.3f}  above kf {hi:.3f}  largest n = {top}")
print(f"gain: largest weighted step / |F| = {np.abs(w * dz).max() / np.abs(np.asarray(f[0])).max():.1e}")
power = {}
for i, o in enumerate(odd):
    n, a = coef((w * dz)[i * M:(i + 1) * M], o)
    for k, x in zip(n, a):
        power[int(k)] = power.get(int(k), 0.0) + abs(x) ** 2 * (0.5 if k else 1.0)
total = sum(power.values())
print("share of the step's square by harmonic, all blocks: " + " ".join(f"{k}:{v / total:.2f}" for k, v in sorted(power.items(), key=lambda kv: -kv[1])[:6]))
group = {}
for i, name in enumerate(names):
    g = name.split("(")[0]
    group[g] = group.get(g, 0.0) + float(np.linalg.norm((w * dz)[i * M:(i + 1) * M])) ** 2
tg = sum(group.values())
print("and by field: " + " ".join(f"{k}:{v / tg:.2f}" for k, v in sorted(group.items(), key=lambda kv: -kv[1])))
ws = w * shift
print(f"cosine of the step with the time shift: {abs(np.dot(w * dz, ws)) / tot / np.linalg.norm(ws):.3f}")
Jt = np.asarray(J[0]) @ shift
r = np.argsort(-np.abs(Jt))[:3]
print(f"|J shift| max {np.abs(Jt).max():.2e} against |shift| max {np.abs(shift).max():.2e}; rows " + " ".join(f"{int(i)}:{Jt[i]:.1e}" for i in r))
