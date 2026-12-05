"""Assemble REPORT.md from tables/*.md and results/*.json (numbers in the prose were read from those files; the tables are inserted verbatim)."""
import json
import re

T = "/home/sprite/out1196/tables/"


def tab(name, keep=None, col=0):
    lines = open(T + name).read().strip().split("\n")
    head, body = lines[:2], lines[2:]
    if keep is not None:
        body = [l for l in body if keep(l.split("|")[col + 1].strip())]
    return "\n".join(head + body)


A1 = tab("A1_radii.md")
A2 = tab("A2_limits.md")
B = tab("B_ladder.md", keep=lambda d: d in ("3.0450", "3.0400"))
Bst = open(T + "B_stats.txt").read().strip()
C = open(T + "C_mdep_f64.md").read().strip()
Dx = tab("D_exact.md")
D2 = tab("D2_coeff_agreement.md", keep=lambda s: s.startswith(("D3.045_", "D3.7_M256", "D3.1_")))
E = tab("E_ctheta.md", keep=lambda d: d in ("3.045", "3.04", "3.1"))
P = tab("../tables_plan_vs_R.md") if False else open("/home/sprite/out1196/tables_plan_vs_R.md").read().strip()

R = open("/home/sprite/out1196/scripts/report_template.md").read()
for k, v in dict(A1=A1, A2=A2, B=B, BSTATS=Bst, C=C, DX=Dx, D2=D2, E=E, PLAN=P).items():
    R = R.replace("@@%s@@" % k, v)
open("/home/sprite/out1196/REPORT.md", "w").write(R)
left = re.findall(r"@@[A-Z0-9]+@@", R)
print("REPORT.md written,", len(R.split("\n")), "lines; unreplaced:", left)
