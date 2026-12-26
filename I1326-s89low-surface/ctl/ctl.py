"""ctl.py THREADS: solution 8 at D 46 (M 57, J 340, a 0.02957) from the D 50 state, against 1.997465128174 to 1e-9"""
import os, sys, time
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, "src"))
import ladder_n as L
import series_low as S

out = os.path.join(here, "ctl"); os.makedirs(out + "/states", exist_ok=True); os.makedirs(out + "/bin", exist_ok=True)
with open(out + "/threads", "w") as f: f.write(sys.argv[1])
src = L.read(os.path.join(here, "seeds", "s8_D50_M57_J340_a0.02957.txt"))
import shutil
for f in os.listdir(os.path.join(here, "bin")): shutil.copy(os.path.join(here, "bin", f), out + "/bin/")
path, rec = S.solve(out, 8, "46", 57, 340, 0.02957, (src[3], src[4], src[5]))
print(rec)
if path is None: sys.exit("FAIL: no solve")
ok = abs(rec["Delta"] - 1.997465128174) < 1e-9
print(("PASS" if ok else "FAIL"), f"Delta {rec['Delta']:.12f}, off by {rec['Delta'] - 1.997465128174:+.1e}, {rec['seconds']} s on {sys.argv[1]} threads, peak {rec['maxrss_MB']} MB")
sys.exit(0 if ok else 1)
