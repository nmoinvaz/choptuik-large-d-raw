"""lm.py FULL.npz Z0.npz M:J [--W=W:iterations,...] [--x=1.02] [--out=]: field_start.py's data-weighted least squares by Levenberg-Marquardt, from the conv_v state Z0"""
import json, sys, time, types
import numpy as np
def load_o(path):
    d = np.load(path); return [np.asarray(d[k]) for k in ("zh", "zl", "z2", "z3", "z4", "z5", "z6", "z7") if k in d], json.loads(str(d["meta"]))
sys.modules["octo_corrector"] = types.SimpleNamespace(load_o=load_o)
from field_start import fields
from conv_v import ConvV, newton
a_ = [q for q in sys.argv[1:] if not q.startswith("--")]; kw = dict(q[2:].split("=", 1) for q in sys.argv[1:] if q.startswith("--"))
n, w, x, u, th, y, s, Delta = fields(a_[0]); keep = x < float(kw.get("x", 1.02)); u, th, y, s = (q[keep].ravel() for q in (u, th, y, s))
b = np.load(a_[1]); A = float(b["a"]); M, J = (int(p) for p in a_[2].split(":")); v = u / (u + A); fy, fs = y / np.sqrt(u), s / u; t0 = time.time()
q = ConvV(M, J, A, 1 / n); old = ConvV(int(b["M"]), int(b["J"]), A, float(b["e"])); z = q.lift(old, b["x"]); K = (M + 1) // 2
size = (J + 1, K); no = np.zeros(size, complex); N = len(q.pack(no, no, 0.0)); V = v[:, None] ** np.arange(J + 1)
at = np.arange(1, (J + 1) * K + 1).reshape(size) + 0j; data = np.concatenate([fy, fs]); wt = np.concatenate([np.full(len(v), 1 / abs(fy).max()), np.full(len(v), 1 / abs(fs).max())])
for turn in range(4):                                                       # field_start.py's fit of the data's phase, Y_(0,1) = -i times its size
    E = np.exp(1j * np.outer(th, 2 * np.arange(K) + 1)); G = (V[:, :, None] * E[:, None, :]).reshape(len(v), -1); B = np.zeros((2 * len(v), N))
    for part, (P, Z, off) in enumerate(((at, no, 0), (no, at, len(v)))):
        for f, c in ((1, 2 * G.real), (1j, -2 * G.imag)):
            pos = np.rint(q.pack(P * f, Z * f, 0.0)).astype(int)[:N]; hit = np.nonzero(pos)[0]; B[off:off + len(v), hit] = c[:, pos[hit] - 1]
    B = B * wt[:, None]; d = data * wt
    low = np.zeros((J + 1, K)); low[:int(kw.get("L", 4)) + 1] = 1; use = np.nonzero(q.pack(low * (1 + 1j), low * (1 + 1j), 0.0))[0]; y0 = np.zeros(N); y0[use] = np.linalg.lstsq(B[:, use], d, rcond=1e-12)[0]
    f1 = y0[0] + 1j * y0[1]; turned = np.angle(f1 / abs(f1) * 1j); th = th + turned
print(f"phase fit: last turn {turned:.1e} rad, the fit misses by {abs(B @ y0 - d).max():.1e}", flush=True)
row = np.zeros((1, N)); row[0, -1] = 100.0; B = np.concatenate([B, row]); d = np.append(d, 100.0 * w)          # omega of the full solve
if "row" in kw:                                                           # the full solve's center row, its first --nrow harmonics, weight --rw
    f = json.load(open(kw["row"].rsplit("@", 1)[0]))[kw["row"].rsplit("@", 1)[1]]["coef"][0]; rw = float(kw.get("rw", 10))
    for i in range(int(kw.get("nrow", 5))):
        for part in range(2):
            row = np.zeros((1, N)); row[0, 2 * i + part] = rw; B = np.concatenate([B, row]); d = np.append(d, rw * float(f[i][part]))
print(f"nodes {keep.sum()} up to v {v.max():.2f}; Z0 misses the data by {abs(B @ z - d).max():.1e}, |R| {np.linalg.norm(q.res(z)):.1e}", flush=True)
mu = 1e-3
for W, its in ((float(p), int(k)) for p, k in (c.split(":") for c in kw.get("W", "10:30,1:30,0.1:20").split(","))):
    R, Jm = q.res(z, True); F = np.linalg.norm(np.concatenate([R, W * (B @ z - d)]))
    for it in range(its):
        H = np.concatenate([Jm, W * B]); r = np.concatenate([R, W * (B @ z - d)]); D = np.linalg.norm(H, axis=0); D = np.maximum(D, 1e-8 * D.max())
        while True:
            Qh, Rh = np.linalg.qr(np.concatenate([H / D, mu * np.eye(len(z))])); dz = np.linalg.solve(Rh, -(Qh[:len(r)].T @ r)) / D
            G = np.linalg.norm(np.concatenate([q.res(z + dz), W * (B @ (z + dz) - d)]))
            if G < F or mu > 1e6: break
            mu *= 4
        if G >= F: break
        z = z + dz; small = G > 0.999 * F; F = G; mu = max(mu / 3, 1e-9); R, Jm = q.res(z, True); Y = q.unpack(z)[0][0, q.o[q.p]]
        print(f"   weight {W:g} it {it}: |R| {np.linalg.norm(R):.1e}, data missed by {abs(B @ z - d).max():.1e}, mu {mu:.1g}, Delta {2 * np.pi / z[-1]:.8f}, A {abs(Y[0]):.5f}, h3 {abs(Y[1] / Y[0]):.4f}  {time.time() - t0:.0f} s", flush=True)
        if "out" in kw: np.savez(kw["out"], M=M, J=J, a=A, e=1 / n, x=z)
        if np.linalg.norm(R) < 1e-9: break
z, r, st = newton(q, z, it=25); h = q.report(z); Y = q.unpack(z)[0][0, q.o[q.p]]
print(f"M {M} J {J} a {A:.4f}: |R| {r:.1e}, step {st:.0e}, Delta {h['Delta']:.10f}  A {h['A']:.7f}  h3 {abs(Y[1] / Y[0]):.4f}  minus the full solve {h['Delta'] - Delta:+.1e}  radius {h['radius']:.3f} tails {h['tail_j']:.0e} {h['tail_mu']:.0e}  {time.time() - t0:.0f} s", flush=True)
if "out" in kw: np.savez(kw["out"], M=M, J=J, a=A, e=1 / n, x=z)
