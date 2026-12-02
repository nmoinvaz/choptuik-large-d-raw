"""alpha = 2 arccot(D - 1) (PRD 112, L021505) at the #1150 dimensions, its change under D + 0.1, and its large-D
form 2/(D - 1). Usage: python3 formula.py"""
import mpmath as mp
mp.mp.dps = 30
al = lambda D: 2 * mp.acot(D - 1)
print("| D | alpha = 2 arccot(D-1) | degrees | alpha(D+0.1) - alpha(D) | 2/(D-1) |")
print("|---|---|---|---|---|")
for D in ("3.04315", "3.5", "4", "5", "10", "20", "40", "85", "250", "1000"):
    d = mp.mpf(D)
    print(f"| {D} | {mp.nstr(al(d), 12)} | {mp.nstr(mp.degrees(al(d)), 6)} | {mp.nstr(al(d + mp.mpf('0.1')) - al(d), 3)} | {mp.nstr(2 / (d - 1), 6)} |")
