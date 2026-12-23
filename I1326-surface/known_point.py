"""known_point.py OURS.log THEIRS.log [--mutate=start]: the held solve's Delta on this machine against win2's, from the
`converged; Delta ...` line of each jump.log, to 1e-15 (win2's own first-order bound at D 1291 is 5e-16). Exit 1 if not.
--mutate=start reads OURS at its `start:` line (the seed's Delta) instead, which must fail."""
import re
import sys

import mpmath as mp

mp.mp.dps = 60
files = [a for a in sys.argv[1:] if not a.startswith("--")]
mutate = "--mutate=start" in sys.argv


def delta(path, start=False):
    pat = r"^  start: .*Delta (\S+)" if start else r"^  converged; Delta ([0-9.]+)"
    m = re.search(pat, open(path, encoding="utf-8").read(), re.M)
    if not m:
        sys.exit(f"{path}: no line matching {pat}")
    return mp.mpf(m.group(1))


a, b = delta(files[0], mutate), delta(files[1])
ok = abs(a - b) <= mp.mpf("1e-15")
print(f"ours   {mp.nstr(a, 40)}\nwin2   {mp.nstr(b, 40)}\nours - win2 {mp.nstr(a - b, 4)}  bar 1e-15: "
      f"{'PASS' if ok else 'FAIL'}{' (--mutate=start)' if mutate else ''}")
sys.exit(0 if ok else 1)
