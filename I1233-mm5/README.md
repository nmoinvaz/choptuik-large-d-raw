# I1233-mm5: Taylor-disc radii of Delta(D) along the real axis, and a series in sqrt(D - 3) for the dip

Machine: mm5 (Mac mini M5 Pro, one process at nice 19). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1233

Code: `hp/taylor_discs.py` on origin/wip/i1233. Interpreter `~/venv-md680/bin/python -B -I` (the multidouble package that `solver/proof/la.py` needs).

`criteria.md` was written and pushed before any fit. Outputs are added below as they are made.

- `dev/`: development seeds 1-3 (settings chosen on them, criteria section 10).
- `plants/`: official plants P1, P2, scan, controls (seeds 11-13), `detlimit.md` (A's radius on P2 against the expected one).
- `real/`: the real A and B fits, `real_summary.md`.
- `dip/`: `dip.json` (the dip plant with controls, the real rows, fixed-n fits, Ecker's formula), `dip_summary.md`
  (`hp/taylor_discs.py dipreport --out dip`).
- `diag/`: diagnostic plants P3 and P4 (criteria section 13; made after seeing the real output; no pass rule),
  `diag_summary.md` (`hp/taylor_discs.py diagreport --out diag`), run as `plants --plants P3_2_1x P3_2_10x P3_0_1x P3_0_10x P4_32 P4_w
  --centers 10 14 20 28 40`.
