# I1275-mac: kappa-model Hopf points at D 8, 12, 15, 20, 30 and 40, for the Hopf period against Delta/2

Machine: Apple M5 Mac. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1275

- run.sh: the commands (choptuik-large-d `solver/harmony/dss_explosions/hopf_D.py` and `hopf_kappa.py`, at 6b9818d77's
  content; `<repo>` and `<scratch>` stand for the checkout and the run folder).
- k0_D10_40.jsonl: the kappa = 0 CSS and its oscillatory mode followed in D from 10 to 40 (step 0.5).
- k0_D8.jsonl: the D 8 line of harmony-mac/dss_explosions/osc_D_k0.jsonl, copied as the D 8 start.
- hopf_k_D<D>.jsonl: kappa continued from 0 at fixed D until Re lambda changes sign, then secant; the last line is the
  Hopf point (kappa_c, omega, lam85 = lambda at R = 0.85 x_h). The .err files are empty; progress.txt has the times.
- D 20 and 40 repeat I377-mac/crit.jsonl: kappa_c 0.1065515774 against 0.1065515774, and 0.1103183910 against
  0.1103183901.
- The table and graph are main's `solver/harmony/dss_explosions/hopf_vs_delta.py` (reads this folder, harmony-mac and
  I377-mac) and `plot_hopf_vs_delta.py`.
