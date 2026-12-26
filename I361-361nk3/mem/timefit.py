"""timefit.py LOG: the one-thread times of memrun.py's log at its block, scaled to block (101, 103, 102): forming DF with rows x columns x n,
a pass of the residual and the float64 inverse with n^3, the window sums not at all.  LOG's verify must have run alone."""
import re, sys
from memfit_sizes import sizes

text = open(sys.argv[1], encoding="utf-8").read()
blk = tuple(int(x) for x in re.search(r"--blk=(\d+),(\d+),(\d+)", text).groups()); n, rc = sizes(blk); N, RC = sizes((101, 103, 102))
rows = [(m, float(s)) for m, s in re.findall(r"^  dd: (.*?) \((\d+) s, peak", text, re.M)]
cut = next(i for i, (m, _) in enumerate(rows) if i and m == "DF formed")
inv, ver = dict(rows[:cut]), rows[cut:]
at = lambda start: next(s for m, s in ver if m.startswith(start))
forming = at("DF formed"); residual = at("largest column") - at("refined inverse read"); windows = at("farj_Y") - at("block bounded")
lu = inv["float64 inverse"] - inv["DF formed"]
F, R, L = forming * RC * N / (rc * n), residual * (N / n) ** 3, lu * (N / n) ** 3
print(f"at n {n}: forming DF {forming:.0f} s, a residual pass {residual:.0f} s, float64 inverse {lu:.0f} s, window sums {windows:.0f} s")
print(f"at n {N}, one thread: forming DF {F:.0f} s, a residual pass {R:.0f} s, float64 inverse {L:.0f} s")
print(f"inverse (DF, inverse, 4 passes, 2 solves and 2 products taken as 2 inverses): {(F + 3 * L + 4 * R) / 3600:.1f} h")
print(f"verify (DF, a pass, window sums): {(F + R + windows) / 3600:.1f} h")
