"""starts on the shared nodes: OUT.npz field.npz[:N] Delta, or OUT.npz --rec=S1,S2,S3,S4 [--extra=E] Delta
(z_n = z4 + a d(S4) + b d(S3), with a, b fitted on d(S4) = a d(S3) + b d(S2) and, with --extra, carried on by E times their change)"""
import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import numpy as np
from octo_corrector import load_o, save_o


def read(path):
    z, m = load_o(path)
    return sum(np.asarray(q) for q in z[::-1]), m


def on(path, nodes):
    z, m = read(path)
    drop = len(m["nodes"]) - len(nodes)
    return np.concatenate([z[:64], z[64 + 96 * drop:]])


opt = dict(a[2:].split("=", 1) for a in sys.argv[2:] if a.startswith("--"))
pos = [a for a in sys.argv[2:] if not a.startswith("--")]
out, Delta = sys.argv[1], float(pos[-1])
paths = opt["rec"].split(",") if "rec" in opt else pos[:1]
nodes = min((read(p)[1]["nodes"] for p in paths), key=len)
if "rec" in opt and len(paths) == 5:
    Z = [on(p, nodes) for p in paths]
    d = [b - a for a, b in zip(Z, Z[1:])]
    c = np.linalg.lstsq(np.column_stack([d[2][:-1], d[1][:-1], d[0][:-1]]), d[3][:-1], rcond=None)[0]
    z = Z[-1] + c[0] * d[3] + c[1] * d[2] + c[2] * d[1]
    print("third", c)
elif "rec" in opt:
    Z = [on(p, nodes) for p in paths]
    d = [b - a for a, b in zip(Z, Z[1:])]
    fit = lambda k: np.linalg.lstsq(np.column_stack([d[k - 1][:-1], d[k - 2][:-1]]), d[k][:-1], rcond=None)[0]
    c = fit(2)
    z = Z[-1] + c[0] * d[2] + c[1] * d[1]
else:
    z = on(paths[0], nodes)
z = z.copy()
was = z[-1]
z[-1] = Delta
m = dict(read(paths[-1])[1], nodes=nodes, hmob=4.0, ks=500)
save_o(out, [z] + [np.zeros_like(z)] * 7, m)
print(f"{out}: nodes {nodes}, Delta {Delta:.9f} (the fields' own {was:.9f})" + (f", recurrence {np.round(c, 4)}" if "rec" in opt else ""))
