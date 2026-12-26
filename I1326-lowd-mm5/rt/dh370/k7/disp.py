"""disp.py EXE A.rts B.rts OFFSET OUT.rts: the point on the line through A and B whose period is A's plus OFFSET"""
import re, subprocess, sys
from rt_shoot import read, write
exe, a, b, off, out = sys.argv[1:]
per = lambda f: float(re.search(r"max\|F\| \S+; Delta (\S+)", subprocess.run([exe, "resid", f, "--kc=256", "--ks=240"], capture_output=True, text=True).stdout)[1])
(h, A), (_, B) = read(a), read(b); da, db = per(a), per(b); c = float(off) / (db - da)
write(out, h["D"], h["M"], h["nodes"], [p + c * (q - p) if i == 0 else p for i, (p, q) in enumerate(zip(A, B))] if len(A) == len(B) == 1 else [sum(A) + c * (sum(B) - sum(A))])
print(f"{a} {da:.12f}, {b} {db:.12f}, weight {c:+.4f}, moved by at most {abs(c) * abs(sum(B) - sum(A)).max():.1e}; {out} {per(out):.12f}")
