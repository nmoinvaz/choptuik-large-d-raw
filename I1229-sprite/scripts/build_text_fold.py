"""build_text_fold.py OUTDIR: the fold section's numbers (README.md:2080, notes/LARGE_D_WALL.md:666-684, check_numbers.track_c_fold,
data/float64_audit.csv rows of track_c_fold) refreshed to the patched run of track_c_fold.py, on top of build_text.py's b/ files.
Writes OUTDIR/c/ and OUTDIR/fold_text.diff (b -> c). The json file hp/data/track_c_fold.json is replaced by runs/fold_fix_all.json (not diffed)."""
import difflib
import os
import shutil
import sys

OUT = os.path.abspath(sys.argv[1])
FILES = ["README.md", "notes/LARGE_D_WALL.md", "check_numbers.py", "data/float64_audit.csv"]
txt = {}
for f in FILES:
    p = os.path.join(OUT, "c", f)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    shutil.copy(os.path.join(OUT, "b", f), p)
    txt[f] = open(p, encoding="utf-8", newline="").read()


def rep(f, old, new, n):
    c = txt[f].count(old)
    assert c == n, f"{f}: {old!r} occurs {c} times, expected {n}"
    txt[f] = txt[f].replace(old, new)


R, N, C = "README.md", "notes/LARGE_D_WALL.md", "check_numbers.py"
rep(R, "with a coefficient above 2.5–3.3×10⁻¹⁰, and", "with a coefficient above 2.2–2.7×10⁻¹⁰, and", 1)
rep(N, "once |a| exceeds 2.5–3.3×10⁻¹⁰.**", "once |a| exceeds 2.2–2.7×10⁻¹⁰.**", 1)
rep(N, "the bound is 2.8×10⁻¹⁰ (a > 0) and 2.5×10⁻¹⁰ (a < 0). The chain's own a = 0.035 is\n1.3×10⁸ times that,",
    "the bound is 2.3×10⁻¹⁰ (a > 0) and 2.2×10⁻¹⁰ (a < 0). The chain's own a = 0.035 is\n1.5×10⁸ times that,", 1)
rep(N, "to 5×10⁻³⁰.", "to 4×10⁻³⁰.", 1)
rep(N, "Δ(300), Δ(400) and Δ∞ by 1.6–2.5 E. The central fit's largest residual on D 150–245 is then 7.5–9.0σ, against the real\ndata's 2.74σ.",
    "Δ(300), Δ(400) and Δ∞ by 1.2–2.5 E. The central fit's largest residual on D 150–245 is then 6.0–7.1σ, against the real\ndata's 0.72σ.", 1)
rep(N, "0.9–2.3×10⁻¹⁰.", "0.6–1.8×10⁻¹⁰.", 1)
# check_numbers.track_c_fold
rep(C, 't1 = [(N, "once |a| exceeds 2.5–3.3×10⁻¹⁰.")]', 't1 = [(N, "once |a| exceeds 2.2–2.7×10⁻¹⁰.")]', 1)
rep(C, 't2 = [(N, "At the chain\'s fold, D*_p 259.903, the bound is 2.8×10⁻¹⁰ (a > 0) and 2.5×10⁻¹⁰ (a < 0)")]',
    't2 = [(N, "At the chain\'s fold, D*_p 259.903, the bound is 2.3×10⁻¹⁰ (a > 0) and 2.2×10⁻¹⁰ (a < 0)")]', 1)
rep(C, 'tR = [("README.md", "coefficient above 2.5–3.3×10⁻¹⁰")]', 'tR = [("README.md", "coefficient above 2.2–2.7×10⁻¹⁰")]', 1)
for old, new in (('("smallest bound", min(am), 2.5e-10, 1e-11, t1 + tR)', '("smallest bound", min(am), 2.2e-10, 1e-11, t1 + tR)'),
                 ('("largest bound", max(am), 3.3e-10, 1e-11, t1 + tR)', '("largest bound", max(am), 2.7e-10, 1e-11, t1 + tR)'),
                 ('("bound at 259.903, a > 0", c["+"]["amax"], 2.8e-10, 1e-11, t2)', '("bound at 259.903, a > 0", c["+"]["amax"], 2.3e-10, 1e-11, t2)'),
                 ('("bound at 259.903, a < 0", c["-"]["amax"], 2.5e-10, 1e-11, t2)', '("bound at 259.903, a < 0", c["-"]["amax"], 2.2e-10, 1e-11, t2)'),
                 ('1.3e8, 1e7,', '1.5e8, 1e7,'),
                 ('(N, "1.3×10⁸ times that, and with it none of the 135 fits is accepted")', '(N, "1.5×10⁸ times that, and with it none of the 135 fits is accepted")'),
                 ('max(b["reproduce_diff"].values()), 5e-30, 1e-30,\n             [(N, "reproduces the stored Δ(300), Δ(400) and Δ∞ to 5×10⁻³⁰")])',
                  'max(b["reproduce_diff"].values()), 4e-30, 1e-30,\n             [(N, "reproduces the stored Δ(300), Δ(400) and Δ∞ to 4×10⁻³⁰")])'),
                 ('("shift over E, smallest", min(sh), 1.6, 0.1, [(N, "Δ(300), Δ(400) and Δ∞ by 1.6–2.5 E")])', '("shift over E, smallest", min(sh), 1.2, 0.1, [(N, "Δ(300), Δ(400) and Δ∞ by 1.2–2.5 E")])'),
                 ('("shift over E, largest", max(sh), 2.5, 0.1, [(N, "Δ(300), Δ(400) and Δ∞ by 1.6–2.5 E")])', '("shift over E, largest", max(sh), 2.5, 0.1, [(N, "Δ(300), Δ(400) and Δ∞ by 1.2–2.5 E")])'),
                 ('("residual at 0.9x, smallest", min(rs), 7.5, 0.1, [(N, "is then 7.5–9.0σ, against the real")])', '("residual at 0.9x, smallest", min(rs), 6.0, 0.1, [(N, "is then 6.0–7.1σ, against the real")])'),
                 ('("residual at 0.9x, largest", max(rs), 9.0, 0.1, [(N, "is then 7.5–9.0σ, against the real")])', '("residual at 0.9x, largest", max(rs), 7.1, 0.1, [(N, "is then 6.0–7.1σ, against the real")])'),
                 ('b["baseline"]["resid_max"], 2.74, 0.01, [(N, "data\'s 2.74σ")]', 'b["baseline"]["resid_max"], 0.72, 0.01, [(N, "data\'s 0.72σ")]'),
                 ('("first change of any fit, smallest", min(fa), 0.9e-10, 1e-11, [(N, "0.9–2.3×10⁻¹⁰.")])', '("first change of any fit, smallest", min(fa), 0.6e-10, 1e-11, [(N, "0.6–1.8×10⁻¹⁰.")])'),
                 ('("first change of any fit, largest", max(fa), 2.3e-10, 1e-11, [(N, "0.9–2.3×10⁻¹⁰.")])', '("first change of any fit, largest", max(fa), 1.8e-10, 1e-11, [(N, "0.6–1.8×10⁻¹⁰.")])')):
    rep(C, old, new, 1)
# the audit rows of track_c_fold: `quoted` = repr(float(q))
upd = {"smallest bound": 2.2e-10, "largest bound": 2.7e-10, "bound at 259.903, a > 0": 2.3e-10, "bound at 259.903, a < 0": 2.2e-10,
       "the chain's a over the bound": 1.5e8, "a = 0 reproduces, largest difference": 4e-30, "shift over E, smallest": 1.2,
       "residual at 0.9x, smallest": 6.0, "residual at 0.9x, largest": 7.1, "real residual": 0.72,
       "first change of any fit, smallest": 0.6e-10, "first change of any fit, largest": 1.8e-10}
rows = txt["data/float64_audit.csv"].split("\n")
done = set()
import re
pat = re.compile(r'^([^,]*),("(?:[^"]|"")*"|[^,]*),([^,]*),(.*)$', re.S)           # a label with a comma is quoted
for i, line in enumerate(rows):
    m = pat.match(line)
    if not m or m.group(1) != "track_c_fold":
        continue
    lab = m.group(2).strip('"')
    if lab in upd:
        rows[i] = ",".join([m.group(1), m.group(2), repr(upd[lab]), m.group(4)])
        done.add(lab)
assert done == set(upd), set(upd) - done
txt["data/float64_audit.csv"] = "\n".join(rows)
out = []
for f in FILES:
    open(os.path.join(OUT, "c", f), "w", encoding="utf-8", newline="").write(txt[f])
    a = open(os.path.join(OUT, "b", f), encoding="utf-8", newline="").read().splitlines(keepends=True)
    b = txt[f].splitlines(keepends=True)
    out += [x if len(x) < 400 else x[:400] + " ...\n" for x in difflib.unified_diff(a, b, f"b/{f}", f"c/{f}", n=1)]
open(os.path.join(OUT, "fold_text.diff"), "w", encoding="utf-8").writelines(out)
print(len(out), "diff lines")
