"""section2.py: the controls and commands of the note's section (run once)."""
p = "C:/Users/nathan/Source/choptuik-361s4modes/proof/A_all_modes_second.md"
s = open(p, "rb").read().decode("utf-8"); crlf = "\r\n" in s; s = s.replace("\r\n", "\n")


def sub(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)


sub("""`stable`, `ddcount`, `ddmode` and `ddstable`.

Table""", """`stable`, `ddcount`, `ddmode`, `ddstable` and `walk`. For the large blocks: `mode_hlu.py check` passes and exits 1 with
`--mutate=fill` and `pivot`; `mode_dd.py walk --lu=block` passes and exits 1 with `--mutate=coarse`; `mode_dd.py banded`
(the residual that skips the zero blocks) passes and exits 1 with `--mutate=short`. `center_ladder.py` on the third
solution with `--J=90 --Mc=61 --Jb=60 --Mb=25 --tol=1e-8 --its=2 --off=1e-6` passes and exits 1 with `--mutate=jac`; its
`sign` and `omega` mutations exit 1.

Table""")

sub("""`modes_by_solution.svg`. Commands, from the root (DIR is `I361-modes345-surface/` and DIR_DD is
`I361-modesdd-surface/` of the raw-data repository; `--prec=dd` needs `requirements-dd.txt`; the (80, 45) run takes
90 minutes and 3.2 GB on one thread; the diagnostics of the fifth are in `DIR_DD/scripts/`):
""", """`modes_by_solution.svg`. Commands, from the root (DIR is `I361-modes345-surface/`, DIR_DD is `I361-modesdd-surface/`
and DIR_45 is `I361-361s4modes/` of the raw-data repository; `--prec=dd` needs `requirements-dd.txt`; on one thread the
third's (80, 45) run takes 90 minutes and 3.2 GB, a walk of a block with J near 100 takes 45 to 60 minutes and 3.6 GB,
and `center_l4part.json` is a step kept by the fourth center's own run):
""")

sub("""    python3 solver/inner_conv/nk_point.py DIR_DD/center/start4.json inf 80 41 --Jc=130 --Mc=121 --rho=1/60 --goal=1e-20 --centre=1 --fresh=1 --its=10 --save=s4.json
""", """    python3 solver/inner_conv/nk_point.py DIR_DD/center/start4.json inf 80 41 --Jc=130 --Mc=121 --rho=1/60 --goal=1e-20 --centre=1 --fresh=1 --its=10 --save=s4.json
    python3 solver/inner_conv/center_ladder.py DIR_45/center/l4_part12.json.part l4.json --rho=1/60
    python3 solver/inner_conv/center_ladder.py DIR_45/states/n5_M81_J130.txt l5.json --rho=1/70 --keep=81 --tol=1e-16 --its=5
""")

sub("""    python3 solver/inner_conv/mode_dd.py walk
    python3 solver/inner_conv/modes_all_csv.py DIR DIR_DD""", """    python3 solver/inner_conv/mode_probe.py DIR_DD/center/s4.json 60 31 0.7
    python3 solver/inner_conv/det_noise.py DIR_45/center/l4.json 96 31 --z=2+5j,0.57+4.935j,-0.1+2j --tj=0.85
    python3 solver/inner_conv/mode_second.py DIR_45/center/l4.json spectrum --prec=dd --lu=block --J=96 --M=31 --tj=0.7 --no_walk --starts=DIR_DD/res/s4_J60_M31/spectrum_J60_M31_dd.json --inner=2 --max_lu=8 --step_tol=1e-18 --out=DIR_45/res/s4_J96_M31
    python3 solver/inner_conv/mode_second.py DIR_45/center/l4.json spectrum --prec=dd --lu=block --J=100 --M=35 --tj=0.7 --no_walk --also=2.139273+1.126087j,2.720351+2.227643j,3.290424+3.345052j,0.499+1.608j --shifts=0.55+0.8j,0.55+2.4j,0.55+4j --inner=2 --max_lu=8 --step_tol=1e-18 --out=DIR_45/res/s4_J100_M35
    python3 solver/inner_conv/mode_second.py DIR_45/center/l4.json spectrum --prec=dd --lu=block --walk_only --line=1.2 --J=96 --M=31 --tj=0.7 --tj_count=0.85 --out=DIR_45/res/s4_J96_M31
    python3 solver/inner_conv/mode_second.py DIR_45/center/l5.json spectrum --prec=dd --lu=block --J=116 --M=31 --tj=0.7 --no_walk --also=2.12+1.11j,2.69+2.19j,3.25+3.29j,3.8+4.4j --shifts=0.55+0.8j --inner=2 --max_lu=8 --step_tol=1e-18 --out=DIR_45/res/s5_J116_M31
    python3 solver/inner_conv/mode_second.py DIR_45/center/l5.json spectrum --prec=dd --lu=block --walk_only --line=1.5 --J=116 --M=31 --tj=0.7 --tj_count=0.85 --out=DIR_45/res/s5_J116_M31
    python3 solver/inner_conv/mode_dd.py walk
    python3 solver/inner_conv/modes_all_csv.py DIR DIR_DD DIR_45""")
sub("and `center_l4part.json` is a step kept by the fourth center's own run", "and `l4_part12.json.part` is a step kept by the fourth center's own run")
open(p, "wb").write((s.replace("\n", "\r\n") if crlf else s).encode("utf-8"))
print("done")
