"""#1326: the forecast of one walk point, and its score (t5's stop rule, 17:24 UTC 12-23).

    walk_fc.py forecast HP IN.json P D STATES    deg 4 and 6 guesses beside P/guess.npz (deg 5); Delta(deg 5) and the spread
    walk_fc.py score HP P STATE                  exit 3 when the solved Delta misses the forecast by over 10 spreads
"""
import json
import subprocess
import sys
import time

from mpmath import mp

mp.dps = 80
what, hp = sys.argv[1], sys.argv[2]
sys.path.insert(0, hp)
from octo_corrector import load_o  # noqa: E402


def delta(path):
    z = load_o(path)[0]
    return mp.fsum(mp.mpf(float(z[q][-1])) for q in range(8))


if what == "forecast":
    infile, p, D, states = sys.argv[3:7]
    vals = {5: delta(f"{p}/guess.npz")}
    for deg in (4, 6):
        subprocess.run([sys.executable, f"{hp}/second_walk.py", infile, f"{p}/guess_deg{deg}.npz", f"--D={D}",
                        f"--states={states}", f"--deg={deg}", "--plain=1"], check=True, stdout=subprocess.DEVNULL)
        vals[deg] = delta(f"{p}/guess_deg{deg}.npz")
    spread = max(vals.values()) - min(vals.values())
    rec = dict(D=D, delta={str(d): mp.nstr(v, 30) for d, v in sorted(vals.items())}, spread=mp.nstr(spread, 3),
               utc=time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()))
    with open(f"{p}/forecast.json", "w") as fh:
        json.dump(rec, fh)
    print(f"D {D}: forecast Delta {mp.nstr(vals[5], 15)} +- {mp.nstr(spread, 2)} (deg 4 to 6 spread) {rec['utc']}")
else:
    p, state = sys.argv[3:5]
    with open(f"{p}/forecast.json") as fh:
        rec = json.load(fh)
    miss = abs(delta(state) - mp.mpf(rec["delta"]["5"]))
    spread = mp.mpf(rec["spread"])
    bad = miss > 10 * spread
    print(f"D {rec['D']}: solved Delta {mp.nstr(delta(state), 15)}, miss {mp.nstr(miss, 2)}, spread "
          f"{mp.nstr(spread, 2)}, {'OVER 10 spreads' if bad else 'within 10 spreads'}")
    sys.exit(3 if bad else 0)
