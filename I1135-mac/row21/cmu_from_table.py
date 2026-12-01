"""C_mu = sum S w + Cr P from notes/P6_route3.md §10.2's rounded table, exactly, against the stated C_mu."""
from fractions import Fraction as F
W, P = F("4.729e-4"), F("1.63996e5")
for name, terms, cr, pm, stated, lean_cr in (
        ("nu-2", [(F("0.56383"), 1), (F("0.92291"), W)], F("27.885"), 1, F("28.4492"), F("22.609")),
        ("nu", [(F("1.1028"), 1), (F("1.0454"), W), (F("0.95300"), W)], F("55.770"), 1, F("56.8735"), F("45.217")),
        ("nu+2", [(F("1.1776"), P), (F("2.6324"), W)], F("27.885"), P, F("4.76611e6"), F("22.609"))):
    s = sum(a * b for a, b in terms)
    note, lean = s + cr * pm, s + lean_cr * pm
    print(f"{name}: table+Cr_note {float(note):.8g} vs stated {float(stated):.8g} ({'above' if note > stated else 'ok'}); "
          f"table+Cr_lean {float(lean):.6g}")
print("Cr ratio", float(F("22.609") / F("27.885")), float(F("45.217") / F("55.770")))
