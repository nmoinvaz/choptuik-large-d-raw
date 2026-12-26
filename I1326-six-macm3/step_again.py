"""step_again.py [--mutate] NAME...: one more Newton step of each stored state states/NAME with bin/ladder_newton_e, and how far omega and Delta moved.
Run from out-1326six; exit 1 when a solve fails or Delta moved by more than 1e-10.  --mutate adds 1e-9 to each stored omega before the comparison."""
import math, os, re, subprocess, sys
from decimal import Decimal, getcontext
getcontext().prec = 90
threads = os.environ.get("THREADS", "2")
args = [a for a in sys.argv[1:] if a != "--mutate"]
bad, worst = 0, 0.0
for name in args:
    D, M, J = re.match(r"s6_D([0-9.]+|inf)_M(\d+)_J(\d+)_", name).groups()
    src, dst = f"states/{name}", f"logs/step_again.tmp"
    n = "0" if D == "inf" else str(Decimal(D) - 2)
    r = subprocess.run(["nice", "-n", "12", "bin/ladder_newton_e", src, dst, n, "0", threads, "20"], capture_output=True, text=True)
    R = re.findall(r"solved to \|R\| (\S+)", r.stdout)
    if r.returncode:
        print(f"D {D} M {M} J {J}: exit {r.returncode} FAILS"); bad += 1; continue
    w0, w1 = (Decimal(open(p).read(4000).split()[3]) for p in (src, dst))
    if "--mutate" in sys.argv: w0 += Decimal("1e-9")
    dD = 2 * math.pi * float((w0 - w1) / (w0 * w1))
    steps = len(re.findall(r"^it ", r.stdout, re.M))
    print(f"D {D} M {M} J {J}: {steps} steps, |R| {R[-1]}, omega moved {float(w1 - w0):+.2e}, Delta moved {dD:+.2e}" + ("  FAILS" if abs(dD) > 1e-10 else ""))
    bad += abs(dD) > 1e-10; worst = max(worst, abs(dD)); os.remove(dst)
print(f"{len(args)} states, largest |Delta moved| {worst:.2e}, {bad} fail")
sys.exit(1 if bad else 0)
