#!/usr/bin/env python3
"""check_p4.py OUT --quote=SPREAD [--mutate=quote]: BIAS.md's planted check against the "P4 (#313):" line of a
`track_c.py planted` output. Each of the six fits' (planted - unplanted) difference must return the planted bias to its
printed digits (one unit of the last printed digit of each of the two numbers), and the series' spread must equal SPREAD at the quoted
two digits. Exit 0 when both hold. --mutate=quote shifts SPREAD by one unit of its last digit: must exit 1."""
import re
import sys

pos = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
q = float(opt["quote"]) + (1e-11 if opt.get("mutate") == "quote" else 0)
line = next(l for l in open(pos[0]) if l.startswith("P4 (#313)"))
num = r"[-+]?\d\.\d+e[-+]\d+"


def unit(t):
    m, e = t.split("e")
    return 10 ** (int(e) - len(m.split(".")[1]))


pls = re.findall(num, line.split("planted chain minus the low-D series: ")[1].split("; without")[0])
uns = re.findall(num, line.split("without the bias ")[1].split("; planted bias")[0])
pl, un = [float(v) for v in pls], [float(v) for v in uns]
bias = float(re.search(r"planted bias (" + num + ")", line).group(1))
spread = float(re.search(r"spread (" + num + ")", line).group(1))
ok = len(pl) == len(un) == 6
for a, b, sa, sb in zip(pl, un, pls, uns):
    good = abs((a - b) - bias) <= unit(sa) + unit(sb)
    ok &= good
    print(f"planted - unplanted {a - b:+.2e}  bias {bias:+.2e}  {'OK' if good else 'FAIL'}")
good = float(f"{spread:.1e}") == q
ok &= good
print(f"spread quoted {q:.1e} printed {spread:.2e} {'OK' if good else 'FAIL'}")
print("verdict:", "holds" if ok else "FAIL")
sys.exit(0 if ok else 1)
