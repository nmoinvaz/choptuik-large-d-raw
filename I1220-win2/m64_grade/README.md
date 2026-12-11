# I1220-win2/m64_grade: the grader of the M 64 rerun of the six B3 failures (I1220-win2/m64)

Run on the Mac (t5), 2026-12-11, https://github.com/nmoinvaz/choptuik-large-d/issues/1220, with mpmath at 60 digits:
`python grade_m64.py I1220-win2/m64/D<D> I1220-win2/D<D>_chain hp/data/delta_all.csv <D>` for D 166.0, 167.0, 170.0,
171.0, 172.0 and 176.0, against delta_all.csv of main 059bcf023. Every D passed R1 to R5 (exit 0); `--mutate=m32` and
`--mutate=shift` exited 1 at every D.
