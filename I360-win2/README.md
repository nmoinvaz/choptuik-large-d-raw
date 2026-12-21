# I360-win2: Theorem A(7)'s lemmas at M = 7, stage 1 (start radius and lemma S radius)

Machine: win2 (Core Ultra 7 265K, 20 cores, 95 GB, Windows 11; python-flint 0.9.0, FLINT 3.6.0). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/360. Order: t5, run directly over hc, 2026-12-21, from main
bfa5e8d5 in C:/Users/nathan/Source/choptuik-i360. Written before any run; `forecast.md` the same.

Why: the M = 7 point certificate is certified (F731), but Theorem A(7) is numerical evidence until (H1)-(H3) of
proof/A_lemmas_M.md §6 hold at M = 7: lemma FP(7)'s start data, lemma S(7) and 6b0(7), the 6b1(7) covering and lemma
6a(7). The scripts have no M = 7 settings yet (`fixed_point_M.R0_38`, `lemma6b1_cover_M.CONF` and `START_R0`). This
stage measures them, as §2.4 and §3 did for M = 3 and 5, at the certificate's centre p^ (`data/A_M2_chart_M7.json` "p",
passed as --x).

`m7_stage1/` (from solver/proof, venv C:/Users/nathan/Source/venv-i1274, one BLAS thread, 10 processes at a time):
- `usys.log`: `python lemma6_usys_M.py`, the system self-tests.
- `fp_{point,box,cbox}_r<r0>.log`: `python fixed_point_M.py --M=7 --x=P7 --diag --r0=<r0> --arg=3pi/8` at the point,
  over the real box ±1e-6 (`--box=1e-6`) and the complex box (`--cbox=1e-3`), r0 = 0.07, 0.065, 0.06, 0.055, 0.05,
  0.045. The largest r0 where all three hold is R0_38[7].
- `lemmaS_scan_M7.{log,json}`: `python lemma6_sector_M.py --M=7 --x=P7 --scan`, lemma S over (rp, k).
