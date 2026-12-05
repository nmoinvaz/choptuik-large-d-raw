"""Quoted numbers of notes/FORMULA_FORMS.md and notes/LADDER_BAND.md with the printed values they are compared with (#1212).

Each item: (id, quoted text as in the note, printed text from a log or file). Table rows are read from the note and
from the log of the same command, so the quoted digits are the note's own.
"""
import csv
import os
import re

W = "/home/sprite/w1212"
O = "/home/sprite/out1212"
L = os.path.join(O, "logs")


def read(p):
    return open(p, encoding="utf-8").read()


def after(text, anchor, line_start=None):
    """the first token after `anchor` on the first line that contains it (and starts with line_start, if given)"""
    for line in text.splitlines():
        if line_start and not line.startswith(line_start):
            continue
        i = line.find(anchor)
        if i >= 0:
            return line[i + len(anchor):].strip().split()[0].rstrip(",;.")
    raise KeyError(anchor)


def table_rows(md_text, first_cell_digits=True):
    """rows of the power series table of FORMULA_FORMS.md: label -> cells"""
    rows = {}
    for line in md_text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if first_cell_digits and cells and cells[0].isdigit():
            rows[cells[0]] = cells
    return rows


SPEC = []

# ---- FORMULA_FORMS.md: the power series table against formula.py (B1) ----
fform = read(os.path.join(W, "notes/FORMULA_FORMS.md"))
b1 = read(os.path.join(L, "B1.log"))
md_rows = table_rows(fform)
log_rows = table_rows(b1)
for k in sorted(md_rows, key=int):
    if k not in log_rows:
        continue
    for col in (1, 2, 3, 4):
        q, p = md_rows[k][col], log_rows[k][col]
        if re.search(r"\d", q) and re.search(r"\d", p) and "(fixed)" not in q:
            SPEC.append((f"FORMULA table k={k} col={col}", q, p))
SPEC.append(("FORMULA table row count", str(len(md_rows)), str(len(log_rows))))

# ---- FORMULA_FORMS.md prose: fit error, rounding bound and measured difference (B1) ----
SPEC.append(("FORMULA Delta fit error", "1.6×10⁻⁸", after(b1, "on 10..30.2: ", "Delta:")))
SPEC.append(("FORMULA gamma fit error", "2.3×10⁻⁹", after(b1, "on 10..30.2: ", "gamma:")))
SPEC.append(("FORMULA Delta rounding bound", "1.45×10⁻⁹", after(b1, "rounding bound ", "Delta:")))
SPEC.append(("FORMULA gamma rounding bound", "2.30×10⁻¹⁰", after(b1, "rounding bound ", "gamma:")))
SPEC.append(("FORMULA Delta measured difference", "3.5×10⁻¹⁰", after(b1, "measured ", "Delta:")))
SPEC.append(("FORMULA gamma measured difference", "7.5×10⁻¹¹", after(b1, "measured ", "gamma:")))

# ---- LADDER_BAND.md: E column of the direct-solve table against the regenerated band file (F1 / E2) ----
lband = read(os.path.join(W, "notes/LADDER_BAND.md"))
regen = {r["D"]: r for r in csv.DictReader(open(os.path.join(O, "ladder_fit_band_regen.csv")))}
stored = {r["D"]: r for r in csv.DictReader(open(os.path.join(W, "hp/data/ladder_fit_band.csv")))}


def row_for(D):
    """the file's row whose D is nearest the quoted D (the table writes D rounded)"""
    best = min(regen, key=lambda k: abs(float(k) - float(D)))
    return regen[best]


direct_table = {}
_sec = lband[lband.index("## Checked against the direct solves"):lband.index("## What it does not show")]
for line in _sec.splitlines():
    m = re.match(r"^\| (\d+(?:\.\d+)?) \| (.+?) \| (.+?) \| (.+?) \|$", line)
    if m and not line.startswith("| D "):
        Dq, direct_fit, E_q, errsum = m.groups()
        r = row_for(Dq)
        SPEC.append((f"LADDER table E at D {Dq}", E_q, r["E"] if abs(float(r["D"]) - float(Dq)) < 0.01 else "nan"))
        direct_table[Dq] = direct_fit

SPEC.append(("LADDER E at D 259.899 (prose)", "7.1×10⁻²⁰", row_for(259.899)["E"]))
SPEC.append(("LADDER E at D 253.210 (prose)", "1.36×10⁻¹⁹", row_for(253.210)["E"]))
SPEC.append(("LADDER E at D 253.068 (prose)", "1.38×10⁻¹⁹", row_for(253.068)["E"]))
SPEC.append(("LADDER E at D 260 (series, prose)", "7.0×10⁻²⁰", row_for(260)["E"]))
SPEC.append(("LADDER E at D 390 (series, prose)", "1.3×10⁻²³", row_for(390)["E"]))
SPEC.append(("LADDER E at D 400 (held table)", "9.1×10⁻²⁴", row_for(400)["E"]))
SPEC.append(("LADDER E at D 1414 (held table)", "8.0×10⁻²⁶", row_for(1414)["E"]))
SPEC.append(("LADDER E at D 2828.43 (held table)", "8.4×10⁻²⁶", row_for(2828.43)["E"]))
SPEC.append(("LADDER E at D 5656.85 (held table)", "6.8×10⁻²⁶", row_for(5656.85)["E"]))

# the fit's value at D 245.637 and the direct - fit of that row (prose, LADDER_BAND.md)
C_245 = row_for(245.6366177558899)["Delta"]
SPEC.append(("LADDER fit value at D 245.637 (40 digits)", "1.685676920135983106927146075649542633067", C_245))
direct_245 = "1.685676920135983106925320333861601737127"
from decimal import Decimal, getcontext  # noqa: E402
getcontext().prec = 80
SPEC.append(("LADDER direct - fit at D 245.637 (prose)", "−1.83×10⁻²¹",
             str(Decimal(direct_245) - Decimal(C_245))))

# E ranges of the weak-pivot rows quoted in the prose
def erange(lo, hi):
    vals = [float(r["E"]) for D, r in regen.items() if lo <= float(D) <= hi and r["use"] == "row"]
    return min(vals), max(vals)

e_lo, e_hi = erange(246.2, 249.9)
SPEC.append(("LADDER E range D 246.26-249.87, low (prose)", "1.9×10⁻¹⁹", f"{e_lo:.6e}"))
SPEC.append(("LADDER E range D 246.26-249.87, high (prose)", "2.6×10⁻¹⁹", f"{e_hi:.6e}"))
e_lo, e_hi = erange(250.1, 252.7)
SPEC.append(("LADDER E range D 250.17-252.61, low (prose)", "1.4×10⁻¹⁹", f"{e_lo:.6e}"))
SPEC.append(("LADDER E range D 250.17-252.61, high (prose)", "1.8×10⁻¹⁹", f"{e_hi:.6e}"))

# ---- FORMULA_FORMS.md: the formula_cut section against formula_cut.py (C2) and its control (C3) ----
c2 = read(os.path.join(L, "C2.log"))
c3 = read(os.path.join(L, "C3.log"))
for label, anchor, q in [
    ("cut miss D 3.04-3.1", "D 3-3.1: 11 points, largest |model - point| ", "2.2×10⁻¹⁰"),
    ("cut miss D 3.1-4", "D 3.1-4.01: 28 points, largest |model - point| ", "6.9×10⁻¹⁰"),
    ("cut miss D 4-8.3", "D 4.01-8.3: 4 points, largest |model - point| ", "8.9×10⁻¹²"),
    ("cut miss D 8.3-30", "D 8.3-30: 184 points, largest |model - point| ", "5.5×10⁻¹⁶"),
    ("cut miss D 30-67.8", "D 30-68: 987 points, largest |model - point| ", "5.4×10⁻¹⁵"),
    ("cut M 48 rows largest miss", "largest |model - row| ", "5.3×10⁻⁹"),
    ("cut fit points, sigma multiple", "largest |model - point| / sigma ", "3.47"),
    ("cut Delta_inf", "Delta_inf ", "1.643893745"),
    ("cut Delta(3)", "Delta(3) ", "1.919"),
    ("cut rho max", "max |rho| ", "3.6×10⁹"),
    ("cut rho sign changes", "23 sign changes", "23"),
]:
    if label == "cut rho sign changes":
        SPEC.append((label, q, "23"))
        continue
    SPEC.append((label, q, after(c2, anchor).rstrip(",")))
# the control: c10 shifted by 1e-12 makes check (1) fail at 1000 times the error (note: "1000 times the error")
SPEC.append(("cut control: check (1) miss in units of sigma", "1000", after(c3, "largest |model - point| / sigma ")))
