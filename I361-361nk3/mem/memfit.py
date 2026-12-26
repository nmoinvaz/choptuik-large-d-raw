"""memfit.py LOG...: peak commit of each phase of memrun.py's logs, fitted and carried to block (101, 103, 102), n = 21,115.
Phases whose arrays are n x n: a + b n^2.  The phases that form DF (their other arrays have rows of Y times columns of the
products): a + 16 n^2 (Dh, Dl) + b rows columns.  Verify's forming of DF is read without A and Al, which the harness holds."""
import re, sys
import numpy as np


def sizes(blk):
    J, MB, NB = blk; Y = (J + 1) * len([m for m in range(-MB, MB + 1) if m % 2]); C = (J + 1) * len([m for m in range(-NB, NB + 1) if m % 2 == 0])
    top = MB + 131; e = len([m for m in range(0, top + 1) if m % 2])          # 131: harmonics of the center's c
    return Y + C + 1, Y * (2 * (J + 1) * e)                                  # n, rows of Y times columns of the e set


def phase(tag, part):
    if tag == "DF formed": return f"{part}: forming DF"
    if tag == "float64 inverse": return "inverse: float64 inverse"
    if tag.startswith("step"): return "inverse: residual"
    if tag.startswith("solve") or tag == "before the solve": return "inverse: solve"
    if tag.startswith("end of inverse"): return None
    if tag.startswith("largest column"): return "verify: residual"
    return "verify: after the residual"


data = {}
for path in sys.argv[1:]:
    text = open(path, encoding="utf-8").read()
    blk = tuple(int(x) for x in re.search(r"--blk=(\d+),(\d+),(\d+)", text).groups()); n, rc = sizes(blk); part = "inverse"
    for tag, commit in re.findall(r"^mem \[(.*?)\] phase peak commit ([\d.]+) GB", text, re.M):
        if tag == "end of inverse": part = "verify"; continue
        name = phase(tag, part); g = float(commit)
        if name == "verify: forming DF": g -= 16 * n * n / 1e9
        if name: d = data.setdefault(name, {}); d[n] = (max(g, d.get(n, (0, 0))[0]), rc)
N, RC = sizes((101, 103, 102)); print(f"target n {N}, one matrix {8 * N * N / 1e9:.3f} GB")
for name, d in data.items():
    ns = sorted(d); forming = name.endswith("forming DF")
    x = np.array([d[n][1] if forming else n * n for n in ns], float)
    y = np.array([d[n][0] - (16 * n * n / 1e9 if forming else 0) for n in ns])          # forming: less Dh, Dl
    (b, a), *_ = np.linalg.lstsq(np.stack([x, np.ones_like(x)], 1), y, rcond=None)
    at = a + b * (RC if forming else N * N) + (16 * N * N / 1e9 if forming else 0)
    miss = max(abs(a + b * u - v) for u, v in zip(x, y))
    print(f"{name:28s} " + " ".join(f"n {n}: {d[n][0]:.3f}" for n in ns) + f" | {'per rows x columns' if forming else 'matrices of n^2'} "
          f"{b * 1e9 / 8:.2f}, constant {a:.2f} GB, largest miss {miss:.3f} GB | at n {N}: {at:.1f} GB")
