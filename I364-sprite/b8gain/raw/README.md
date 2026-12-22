# I364-sprite/b8gain: raw logs of b8_gain.py (B8's bootstrap at M = 1, 3, 5)

Machine: Fly sprite (x86-64 Linux, 8 cores). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364 (task: does B8's
bootstrap close at M = 3, and with what kernel gain). Branch `wip/i364-b8gain`; script `solver/proof/b8_gain.py`.

- `bound_M{1,3,5}_{arc,full}[_fine].log`: JSON records of `b8_gain.py bound` (b8m_scan.py on atoms_M), one per ln n.
- `lead_M{1,3,5}.json`: `n0_held.py lead --M=...` (T_Phi, delta_C of (H8)(ii)).
- `run_f1.sh` .. `run_f6.sh` and `run_f*.log`: the commands that wrote `solver/proof/data/b8_gain_*.csv` and their output.
- `forecast.md`: the forecast, written 20:41 UTC (see its note on what was printed before).
