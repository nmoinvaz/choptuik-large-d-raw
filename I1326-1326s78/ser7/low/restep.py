import os, sys, subprocess, numpy as np
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_n as L, ladder_series as S
EXE = "/home/nathan/Source/out-1326s78/bin/FAST"; T = os.environ.get("LADDER_THREADS", "2"); W = "/home/nathan/Source/out-1326s78/ser/restep"; os.makedirs(W, exist_ok=True)
out = f"{W}/restep.csv"
for p in sys.argv[1:]:
    z = np.load(p); e = float(z["e"]); n = "0" if e == 0 else repr(1 / e); tag = p.replace("/", "_")[-60:-4]; new = f"{W}/{tag}.txt"
    r = subprocess.run(["nice", "-n", "12", EXE, p[:-4] + ".txt", new, n, "0", T, "20"], capture_output=True, text=True); last = (r.stdout.strip().splitlines() or [""])[-1]
    if r.returncode: print("RESTEP", p, "exit", r.returncode, last, flush=True); continue
    M0, J0, a0, w0, Y0, Z0 = L.read(p[:-4] + ".txt"); M, J, a, w, Y, Z = L.read(new)
    c0 = S.ConvV(M0, J0, a0, e); c1 = S.ConvV(M, J, a, e)
    d0 = c0.report(c0.pack(L.turn(Y0, np.pi / 2), L.turn(Z0, np.pi / 2), w0))["Delta"]; d1 = c1.report(c1.pack(L.turn(Y, np.pi / 2), L.turn(Z, np.pi / 2), w))["Delta"]
    dw = float(np.abs(np.asarray(w, dtype=complex) - np.asarray(w0, dtype=complex)).max())
    open(out, "a").write(f"{p},{dw:.2e},{abs(d1 - d0):.2e},{last}\n"); print("RESTEP", p.split('/')[-1], f"omega moved {dw:.2e} Delta moved {abs(d1 - d0):.2e}", last, flush=True)
