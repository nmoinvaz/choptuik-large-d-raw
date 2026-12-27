"""sign changes, dips and poles of a rtshoot --scan log: python3 scan_an2.py LOG STATE [--out=FILE]
the poles are rt_shoot_poles.py's real ones in the scan's range; a sign change within one step of a pole is flagged"""
import re, subprocess, sys
log, state = sys.argv[1], sys.argv[2]
txt = open(log).read()
rows = [(float(m[1]), float(m[2]), m[3]) for m in re.finditer(r"scan (\S+) ln\|det\| (\S+) sign ([+-])", txt)]
head = re.search(r"modes: D (\S+) M (\d+) mu (\S+) Delta (\S+)", txt)
D, delta = head[1], float(head[4])
k = delta / (4 * 3.141592653589793)
lo, hi = rows[0][0], rows[-1][0]
out = subprocess.run(["/home/nathan/Source/venv-1326n/bin/python", "/home/nathan/Source/choptuik-1331rates/solver/rt/rt_shoot_poles.py", state,
                      f"--box={lo},{hi},-0.001,0.001"], capture_output=True, text=True).stdout
poles = []
for m in re.finditer(r"(omega_\d) order (\d+): rate (\S+)(?: \+ i/2)?", out):
    if "i/2" in m[0]:
        continue
    if lo <= float(m[3]) <= hi:
        poles.append((float(m[3]), m[1], int(m[2])))
step = (hi - lo) / (len(rows) - 1)
print(f"D {D} M {head[2]} Delta {delta}; {len(rows)} values, rate {lo:.5f}..{hi:.5f} (lambda {lo/k:.3f}..{hi/k:.3f}), step {step:.5f}")
print("real poles in range (rate, lambda):", ", ".join(f"{p[1]} k={p[2]} {p[0]:.5f} ({p[0]/k:.4f})" for p in poles) or "none")
for (r0, l0, s0), (r1, l1, s1) in zip(rows, rows[1:]):
    if s0 != s1:
        near = [p for p in poles if r0 - 1e-9 <= p[0] <= r1 + 1e-9]
        print(f"sign change rate {r0:.5f}..{r1:.5f} (lambda {r0/k:.3f}..{r1/k:.3f})" + (f"  CONTAINS POLE {near}" if near else ""))
ls = [x[1] for x in rows]
for i in range(1, len(rows) - 1):
    if ls[i] < ls[i-1] and ls[i] < ls[i+1]:
        print(f"local min of ln|det| at rate {rows[i][0]:.5f} (lambda {rows[i][0]/k:.3f}): {ls[i]:.2f}, neighbors {ls[i-1]:.2f} {ls[i+1]:.2f}")
