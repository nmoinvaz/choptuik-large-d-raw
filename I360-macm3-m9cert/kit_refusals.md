# What refuses M = 9 (read from the scripts at a0321d20; nothing changed)

`solver/proof/m7_c2_kit.sh`:

1. File names are fixed: `data/A_M2_chart_M7*.json`, `data/A_M2_fd_M7*.json`, `data/M7_zero_mp_check*.json`,
   `data/M7_zero_mp.json`, `A_M2_box_M7_*`, `A_M2_6a_M7.json`, the glob `M7_`.
2. Every call passes `7`: `certify_M2.py chart|box 7`, `certify_M2_fd.py run|combine|widths|corner 7`,
   `m7_zero_mp.py check` with no `--M=9`.
3. Loops run `for k in 0 1 2 3 4 5 6 7`; M = 9 needs 0 to 9 (40 finite-difference points).
4. `delta()` has steps for k = 0..7 only.
5. `H`, `W`, `HF`, `WF` are M = 7 widths (three inner widths; M = 9 needs four).
6. The pilot's finite-difference point is `72`.
7. Expected strings name M = 7 (`hier control M = 7: ...`); the fd combine check says `512 D2 entries` and
   `18 Gamma` (M = 9 has 1000 D2 entries).
8. `CAP_BOX` defaults to 6h, shorter than an M = 9 box run; it can be set from the environment.

The scripts the kit calls:

9. `certify_M2.py krawczyk --hier` needs `CM.HIER[9]`, `CM.HIER_SE[9]` and `CM.MP_ZERO[9]`; only M = 7 has them.
   There is no `data/M9_zero_mp.json`.
10. `fixed_point_M.start_data_M` sets 320 bits itself. At M = 9 and the zero, step (i)'s structural check fails at
    320 bits and passes at 384 and 448. `CERTIFY_M_PREC` does not reach it. The pilots patch it in memory
    (`prec384.py`); a certificate needs a change in the file, whose SHA-256 prefix every certificate run records.
11. `certify_M.py startcheck 9` fails at the default 256 bits and passes with `CERTIFY_M_PREC=384`.
12. `CERTIFY_M_RHO` / `CERTIFY_M_XI1` default to 0.2 / 0.3, which M = 9 cannot use.
13. `FPM.ZEROS` has M = 1, 3, 5 only, and `certify_M.fpm_zeros()` is never called (as A(7)'s review found), so the
    lemma 6 scripts that read `FPM.ZEROS[M]` have no centre for M = 9.
14. `certify_M2_fd.py widths` without `--box` searches inner widths on the decades 1e-10..1e-40 only. The M = 9 widths
    guessed for the pilots go down to 1e-46, so the rule cannot return them; `--box=h,w3,w5,w7,w9` tests a given box.

Not refusals, as far as read (not run at M = 9): the finite-difference points use the placeholder start, so item 10
does not reach them; `certify_M2.py controls | d2check | export6a`, `certify_M_recheck.py`, `review_M2_d2mid.py` and
`review_360/corner_d2.py` show no M limit to a grep.

Settings with no environment variable:

15. `certify_M2.CAUCHY` = "1e-3" and `certify_M.R0[9]` = "0.049". Neither needs changing at h = 1e-24. If V0's radius
    turns out too large, r0 = 0.045 lowers the start data's floor from 2.47e-34 to 1.70e-48 (`eta_r0.py`; step (i)'s
    fixed point is verified there). A larger c raises the floor: c = 1e-2 gave V0 200 times larger.
