"""conv_formA.py FORMA.npz OUT.npz [--mutate]: t5's form A state (hp format, dd parts zh, zl) as a form S start (eight parts, the node a's and a_h dropped by
form_s.a_to_s), meta from the M 96 form S state of D 7.4375. Prints its distance to the degree 5 guess of the six nearest M 96 states
(guess_spread's fit): max |z_S - guess| per group. --mutate adds 1e-3 to p1's entry 7 after the conversion: the printed p1 distance must rise by 1e-3."""
import os, sys, json, glob
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326h/hp"))
import numpy as np
from form_s import a_to_s, scale_s, unscale_s, groups_s
from octo_corrector import load_o, save_o
src, out = sys.argv[1], sys.argv[2]
d = np.load(src); meta_a = json.loads(str(d["meta"]))
M, nodes = meta_a["M"], meta_a["nodes"]; K = len(nodes); D = meta_a["D"]
zs_h, zs_l = a_to_s([d["zh"], d["zl"]], M, K)
if "--mutate" in sys.argv:
    zs_h[7] += 1e-3
ref = os.path.expanduser("~/Source/rawpush.1326d/I1326-dh370/scan/full/lift/")
paths = [ref + p for p in ("M96_knone_D7.4375_d5it2/jump_s_D7.4375.npz", "rs96_M96_knone_D7.5_s/jump_s_D7.5000.npz", "rs96_M96_knone_D7.5625_s/jump_s_D7.5625.npz",
                           "rs96_M96_knone_D7.625_s/jump_s_D7.6250.npz", "rs96_M96_knone_D7.6875_s/jump_s_D7.6875.npz", "rs96_M96_knone_D7.75_s/jump_s_D7.7500.npz")]
rows = []
for p in paths:
    z, m = load_o(p); rows.append((m["D"], sum(np.asarray(q) for q in z[:2]), m))
Ds = np.array([r[0] for r in rows]); Y = np.array([scale_s(r[1], r[0], M, K) for r in rows])
t, tt = 1 / (Ds - 2), 1 / (D - 2)
guess = unscale_s(np.array([np.polyval(c, tt) for c in np.polyfit(t, Y, 5).T]), D, M, K)
g4 = unscale_s(np.array([np.polyval(c, tt) for c in np.polyfit(t, Y, 4).T]), D, M, K)
dz = np.abs(zs_h + zs_l - guess)
print(f"D {D}: degree 5 guess from D {Ds[0]} .. {Ds[-1]}; degree 4 differs from it by {np.abs(g4 - guess)[:-1].max():.2e} (unknowns)")
for nm, sl in groups_s(M, K).items():
    print(f"  {nm}: {dz[sl].max():.2e}", end="")
print(f"\n  Delta: form A {zs_h[-1] + zs_l[-1]:.15f}, guess {guess[-1]:.15f}; max over unknowns {dz[:-1].max():.2e}")
meta = json.loads(json.dumps(load_o(paths[0])[1]))
meta.update(D=D, D_str=repr(D), solved=False, source="formA_D7.0039.npz via conv_formA.py", states=[], F=None)
for k in ("segs", "disc", "delta_gain", "delta_bound_first_order"):
    meta.pop(k, None)
z8 = [zs_h, zs_l] + [np.zeros(len(zs_h)) for _ in range(6)]
save_o(out, z8, meta); print("saved", out)
