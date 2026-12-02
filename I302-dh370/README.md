# I302-dh370: the certified M = 5 box rerun with arb upper bounds for hw and nu in certify_M2.py start_data2

Machine: dh370 (Fedora Linux, i7-8700). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/302

Runner t5r, python-flint 0.9.0, FLINT 3.6.0, from a copy of solver/proof of the worktree choptuik-oldtasks (branch
wip/old-tasks, base main 8d1ab79c) with the #302 edit of start_data2 applied.
Box: `certify_M2.py box 5 --chart=data/A_M2_chart_M5.json --h=1e-10 --w=1e-18,1e-19`, then `krawczyk --shrink --hier`.

Result (2026-12-02 22:39 UTC): the box run exited 0 (2118, 863, 101 steps, 5008 s, start data 152 s at nice 10 beside other
jobs). `krawczyk --box=<this box> --shrink --hier` (krawczyk_shrink_hier.log) exit 0: K(X) in int X, relative margins
+0.996 +0.998 +0.889 +0.889 +0.912 +0.911, the quoted ones; the smallest passing box theta = 1.045e-4; the six zero
intervals equal A_M2.md section 6.4's digit for digit; hier.py's checks (a) and (b) hold. The start info's hull_halfwidth
(1.0000000046778146e-10), nu (1.0) and the second-derivative bound of eta (9.962354361275165e-19) equal the stored box's;
eta and its derivative differ from it in the 12th digit (8.014066986954972e-96 against 8.014066986951313e-96), a rounding
difference between this machine and the stored box's.
