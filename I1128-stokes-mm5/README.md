# I1128-stokes-mm5: the fast mode's Stokes derivative in multiprecision, and the weak block's rows against it

Machine: mm5 (macmini-m5-pro). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1128
Code: solver/factored_s/stokes_mp.py; the write-up is section 18 of notes/FACTORED_FORM_S.md. The blocks it reads are in
I1128-weak-mm5/.
- stokes_m3.json, stokes_m5.json (and *_second.json): the rows of D_k at xi1 0.2, 0.25 and 0.3, at the first and the
  second zero.
- compare_*.json, planted_*.json and their logs: the comparison with the join's blocks, the planted form, and the
  controls (lambda, second).
- mut_*.stdout: the controls of `rows` and `double`.
- repro/: every command run a second time; the JSON files are byte for byte the first ones.
- pilot/: the pilots before the script was fixed.
- forecast.md: the forecasts and their scores.
