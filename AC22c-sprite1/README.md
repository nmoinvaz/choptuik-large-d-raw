# AC22c-sprite1: Brownian α_max 1/D coefficients exact to a₁₄ by a perturbation hierarchy; the dyadic rule fails at a₇

Machine: a Fly sprite (sprite 1, Linux x86-64, python-flint 0.9.0, mpmath, sympy, Python 3.14), 2026-12-11 18:40–21:10 UTC; checks rerun on an M5 MacBook Air (arm64 macOS) the same day.
Code: choptuik-large-d `solver/harmony/brownian/` (`series_reexpand.py`, `large_d_symbolic.py`, `large_d_hierarchy.py`, `large_d_pslq.py`, `identify_rational.py`, `check_series_realD.py`; `sweep_cnode.py` and `dyadic_check.py` changed). The table is `solver/harmony/brownian/data/alpha_max_rational.csv`; notes/HARMONY.md, section "Brownian α_max(D)", states the result.

What it holds:
- a₁ = 1/2, a₂ = 11/16, a₃ = −1/4 exactly (sympy); a₄ = −3889/1024 from two PSLQ constants in ℚ[ln 2] (conditional); a₁ to a₁₄ from the hierarchy in ball arithmetic, identified as rationals with smooth denominators (an identification, not a proof).
- The rule aₖ·2^(2k+3) ∈ ℤ holds for k ≤ 6 and fails at k = 7: a₇ = −52266163/2¹⁸. From a₈ = −73421111141/(2²²·5) on the denominators carry 5, 7 and 11.
- Three routes agree on a₇: the hierarchy, a 65-node 256-bit circle about u = 0.05 (a₇ = −199.3795890808105305 ± 9.9e-15, an estimate), and the real-D values of `AC22-sprite1` alone (`mac_rerun/indep_a7.log`).

Folders:
- `cc/`: complex-D nodes. `c050_r040_M128_final.jsonl` is the 65-node circle (c = 0.05, r = 0.04, M = 128, 256 bits); `g_*.jsonl` and `c070*` are the second circle (c = 0.07, r = 0.06), 62 of 65 nodes; seeds and chains as run.
- `hier/`: hierarchy runs (`hierB2.csv` and `hierC2.csv`, on two contours, feed the rationals; `hierA2.csv` shares C2's contour).
- `an/`: re-expanded series (`series_step4.csv` is the real circle) and the planted and mutated cases.
- `final/`: every analysis log with its command line and exit code. `sym/`: sympy scratch. `work/`: launchers and helpers. `logs/`: node runs; three chains ended by `timeout 1200` during a 27-minute stall of the machine and were restarted.
- `mac_rerun/`: the Mac's rerun (`summary.txt`): the symbolic derivation and its mutations, the hierarchy (bit for bit equal to `hierA2.csv`), the identification (byte for byte equal to the stored table), the real-D check and its mutation, PSLQ, the circle's re-expansion, the dyadic check and its mutation, planted cases; `indep_a7.py`, a review check that takes a₇ from the real-D values alone. One line of the summary is a failed identification by design, explained there. Paths are shortened to CHECKOUT, MAC_OUT, SPRITE_OUT, RAW and VENV.
