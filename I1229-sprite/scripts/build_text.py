"""build_text.py: the proposed text edits for Track C (#1229) applied to a copy of the tracked files, and their unified diff.
usage: build_text.py OUTDIR   (OUTDIR/a = main's files, OUTDIR/b = edited; OUTDIR/proposed_text.diff)
Every replacement states how many times it must occur: a wrong count stops the script."""
import difflib
import os
import shutil
import sys

SRC = os.path.expanduser("~/w1229")
OUT = os.path.abspath(sys.argv[1])
FILES = ["README.md", "notes/LARGE_D_WALL.md", "notes/QUADRATIC_FORMULA.md", "check_numbers.py", "data/float64_audit.csv"]
for f in FILES:
    for side in "ab":
        p = os.path.join(OUT, side, f)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        shutil.copy(os.path.join(SRC, f), p)
txt = {f: open(os.path.join(OUT, "b", f), encoding="utf-8", newline="").read() for f in FILES}


def rep(f, old, new, n):
    c = txt[f].count(old)
    assert c == n, f"{f}: {old!r} occurs {c} times, expected {n}"
    txt[f] = txt[f].replace(old, new)


# README.md:574-576 and its copy in notes/LARGE_D_WALL.md "Proposed README text" (1535-1537)
SER_OLD = ("1.684955205950\n  ± 8.54×10⁻¹¹ at D = 250, 1.678171015415 ± 1.35×10⁻¹⁰ at 300 and 1.669658064105 ± 2.58×10⁻¹⁰ at 400. Its limit,\n"
           "  1.6438937453 ± 2.26×10⁻⁹, lies inside")
SER_NEW = ("1.684955205947\n  ± 8.70×10⁻¹¹ at D = 250, 1.678171015413 ± 1.45×10⁻¹⁰ at 300 and 1.669658064102 ± 2.86×10⁻¹⁰ at 400. Its limit,\n"
           "  1.6438937452 ± 2.66×10⁻⁹, lies inside")
rep("README.md", SER_OLD, SER_NEW, 1)
rep("notes/LARGE_D_WALL.md", SER_OLD, SER_NEW, 1)
# notes/LARGE_D_WALL.md:617-618 and the table 625-628
rep("notes/LARGE_D_WALL.md", "(χ²/dof 0.14–3.4)", "(χ²/dof 0.06–3.3)", 1)
rep("notes/LARGE_D_WALL.md", "2.7σ (rms 0.44σ, at most 9.6×10⁻¹¹)", "0.72σ (rms 0.10σ, at most 2.9×10⁻¹¹)", 1)
for old, new in (("| 250 | 1.684955205950 | 8.54×10⁻¹¹ |", "| 250 | 1.684955205947 | 8.70×10⁻¹¹ |"),
                 ("| 300 | 1.678171015415 | 1.35×10⁻¹⁰ |", "| 300 | 1.678171015413 | 1.45×10⁻¹⁰ |"),
                 ("| 400 | 1.669658064105 | 2.58×10⁻¹⁰ |", "| 400 | 1.669658064102 | 2.86×10⁻¹⁰ |"),
                 ("| ∞ | 1.6438937453 | 2.26×10⁻⁹ |", "| ∞ | 1.6438937452 | 2.66×10⁻⁹ |")):
    rep("notes/LARGE_D_WALL.md", old, new, 1)
# the "Why they moved" bullet: a sibling for this change
rep("notes/LARGE_D_WALL.md",
    "    the fit. That moved the values from #801's by at most 2×10⁻¹², well inside E, and the central fit's residuals with\n    them.\n",
    "    the fit. That moved the values from #801's by at most 2×10⁻¹², well inside E, and the central fit's residuals with\n    them.\n"
    "  - **Why they moved again.** The twelve chain_fit rows at D 239.03–245.64 are fitted at their own D, not at D rounded to\n"
    "    6 decimals (#1229). That moved Δ(250), Δ(300), Δ(400) and the limit by −2.7×10⁻¹², −1.8×10⁻¹², −3.3×10⁻¹² and\n"
    "    −4.8×10⁻¹¹, 0.01–0.03 E, and E up by 2–18%.\n", 1)
# notes/QUADRATIC_FORMULA.md:260
rep("notes/QUADRATIC_FORMULA.md", "| 1.6438937453 ± 2.26×10⁻⁹ | series fits |", "| 1.6438937452 ± 2.66×10⁻⁹ | series fits |", 1)
# check_numbers.py: proposed_readme and series_rows
f = "check_numbers.py"
rep(f, '''t_ser = [(W, "1.684955205950\\n  ± 8.54×10⁻¹¹ at D = 250, 1.678171015415 ± 1.35×10⁻¹⁰ at 300 and 1.669658064105 ± 2.58×10⁻¹⁰ at 400.")]''',
    '''t_ser = [(W, "1.684955205947\\n  ± 8.70×10⁻¹¹ at D = 250, 1.678171015413 ± 1.45×10⁻¹⁰ at 300 and 1.669658064102 ± 2.86×10⁻¹⁰ at 400.")]''', 1)
rep(f, '''t_lim = [(W, "1.6438937453 ± 2.26×10⁻⁹, lies inside the Δ∞ above.")]''', '''t_lim = [(W, "1.6438937452 ± 2.66×10⁻⁹, lies inside the Δ∞ above.")]''', 1)
for old, new in (('val(ser["250.0"]), 1.684955205950, 1e-12', 'val(ser["250.0"]), 1.684955205947, 1e-12'),
                 ('float(ser["250.0"]["E"]), 8.54e-11, 0.01e-11', 'float(ser["250.0"]["E"]), 8.70e-11, 0.01e-11'),
                 ('val(ser["300.0"]), 1.678171015415, 1e-12', 'val(ser["300.0"]), 1.678171015413, 1e-12'),
                 ('float(ser["300.0"]["E"]), 1.35e-10, 0.01e-10', 'float(ser["300.0"]["E"]), 1.45e-10, 0.01e-10'),
                 ('val(ser["400.0"]), 1.669658064105, 1e-12', 'val(ser["400.0"]), 1.669658064102, 1e-12'),
                 ('float(ser["400.0"]["E"]), 2.58e-10, 0.01e-10', 'float(ser["400.0"]["E"]), 2.86e-10, 0.01e-10'),
                 ('val(lim), 1.6438937453, 1e-10', 'val(lim), 1.6438937452, 1e-10'),
                 ('float(lim["E"]), 2.26e-9, 0.01e-9', 'float(lim["E"]), 2.66e-9, 0.01e-9'),
                 ('((250.0, "1.684955205950", "8.54×10⁻¹¹", 1e-12), (300.0, "1.678171015415", "1.35×10⁻¹⁰", 1e-12),',
                  '((250.0, "1.684955205947", "8.70×10⁻¹¹", 1e-12), (300.0, "1.678171015413", "1.45×10⁻¹⁰", 1e-12),'),
                 ('(400.0, "1.669658064105", "2.58×10⁻¹⁰", 1e-12)):', '(400.0, "1.669658064102", "2.86×10⁻¹⁰", 1e-12)):')):
    rep(f, old, new, 1)
# data/float64_audit.csv: the `quoted` cell, repr(float(q)) (solver/proof/float64_audit_table.py:396), of the 14 rows
mant = lambda e: float(e.split("×10")[0])      # noqa: E731
series_E = lambda m, ex: float(m) * 10.0 ** ex  # noqa: E731 (check_numbers.series_rows)
rows = txt["data/float64_audit.csv"].split("\n")
upd = {("proposed_readme", "the series at D 250"): 1.684955205947, ("proposed_readme", "its E at D 250"): 8.70e-11,
       ("proposed_readme", "the series at D 300"): 1.678171015413, ("proposed_readme", "its E at D 300"): 1.45e-10,
       ("proposed_readme", "the series at D 400"): 1.669658064102, ("proposed_readme", "its E at D 400"): 2.86e-10,
       ("proposed_readme", "the series' limit"): 1.6438937452, ("proposed_readme", "the limit's E"): 2.66e-9,
       ("series_rows", "the series' Delta at D 250"): 1.684955205947, ("series_rows", "the series' E at D 250"): series_E("8.70", -11),
       ("series_rows", "the series' Delta at D 300"): 1.678171015413, ("series_rows", "the series' E at D 300"): series_E("1.45", -10),
       ("series_rows", "the series' Delta at D 400"): 1.669658064102, ("series_rows", "the series' E at D 400"): series_E("2.86", -10)}
done = set()
for i, line in enumerate(rows):
    head = line.split(",", 3)
    if len(head) < 4:
        continue
    key = (head[0], head[1].strip('"'))
    if key in upd and key not in done:
        old_q = head[2]
        rows[i] = ",".join([head[0], head[1], repr(upd[key]), head[3]])
        done.add(key)
assert done == set(upd), set(upd) - done
txt["data/float64_audit.csv"] = "\n".join(rows)
for f in FILES:
    open(os.path.join(OUT, "b", f), "w", encoding="utf-8", newline="").write(txt[f])
out = []
for f in FILES:
    a = open(os.path.join(OUT, "a", f), encoding="utf-8", newline="").read().splitlines(keepends=True)
    b = open(os.path.join(OUT, "b", f), encoding="utf-8", newline="").read().splitlines(keepends=True)
    d = list(difflib.unified_diff(a, b, f"a/{f}", f"b/{f}", n=1))
    out += [x if len(x) < 400 else x[:400] + " ...\n" for x in d]
open(os.path.join(OUT, "proposed_text.diff"), "w", encoding="utf-8").writelines(out)
print("".join(out)[:12000])
