# I1135-mac/head: scoping of the head enclosures in Lean (#1135)

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python 3.14.7 from venv-314 with
python-flint 0.9.0 (FLINT 3.6.0).

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135

Code: the scripts here import `solver/proof/route3_cancel.py` and `route3_head.py` of choptuik-large-d at aa33a17c
(branch wip/i1135-lean-paper; both files last changed at 47f485c2), and `plot_scope.py` draws with that commit's
`hp/data_graphs.py`. `run_scope.sh` ran 2026-12-03 02:01–02:02 UTC (`run_scope.log`).

What it decides: how large a part of `HeadEnclOK` (FORMAL.md row 21, `lean/DSS/Route3Head.lean`) Lean can evaluate in
its kernel, and where lemma B7's closed form G takes over.

| file | command (from this folder) | exit |
| --- | --- | --- |
| `prec_probe2.log` | `python3 prec_probe2.py`: relative radius of H_ν(ν) (μ = ν) at 256 and 512 bits with ω exact, and at 512 bits with ω a ball of radius 10⁻²⁰, 10⁻⁴⁰, 10⁻⁶⁰ (nan: the ball contains 0) | 0 |
| `g_split.log` | `python3 g_split.py`: e^{−0.736ν} G_μ(ν) for odd ν = 7..41 and μ = ν − 2, ν, ν + 2 (m, 0, p) against Λ^head = 0.011013, 0.058818, 3.3073; `ok` where it is at most Λ | 0 |
| `microF.log` | `./microF.sh`: kernel user seconds of `decide +kernel` over n = 10, 1010, 5010 fixed-point operations (`MicroF_<op>_<n>.lean`; int: the loop alone, mul: a real ball product, cmul: a complex ball product, 256 fractional bits as in `PilotF.lean`) | 0 |
| `plan_cost.log` | `python3 plan_cost.py`: the recursion's complex multiply-adds for plan A (all odd ν ≤ 99) and plan B (ν up to where G takes over), and their kernel time at microF's cost per op | 0 |
| `head_scope.svg` | `python3 plot_scope.py aa33a17c head_scope.svg`: the two logs above as a graph | 0 |

`PilotF.lean` is the fixed-point ball design the micro files time. The pilots of a floating ball design, which was not
chosen, are not kept: their per-op cost was never logged.
