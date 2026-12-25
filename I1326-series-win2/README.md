# I1326-series-win2: solutions 6 and 7 of the ladder by the convergent center series

Machine: win2 (desktop-pc)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Runs of `solver/inner_conv/` (branch wip/i1326-series678) on solutions 6 and 7 near D 46 to infinity. Numerical evidence.

- `states/`: series states (.npz: M, J, a, e, x). `states6/`, `states7/`: the (M, J) ladders. `walk6/`, `walk7/`: walks in D.
- `rows/`: the ladder rows (`raw6.csv`, `raw7*.csv`), center rows of the full solves (`full6.json`, `full7.json`).
- `scripts/`: helpers of this task, run from `solver/inner_conv/`. `run/`, `logs/`: the command files and their output.
- `forecast.md`: each long run's forecast, written before it, and its score.

The first start of solution 7 (D 66), from the full solve `I1326-ladder/states/7_D66.npz`, with `full7.json` made by
`center_from_state.py`, `S` = `scripts/`:

    S/fs.py  7_D66.npz 0.030 17:80 --L=3 --W=1000,1000,100,100,10,10 --out=fs7_D66_a030.npz
    S/lm.py  7_D66.npz fs7_D66_a030.npz 17:80 --row=full7.json@crow/7_D66 --W=10:20,3:10,1:10 --out=lm_7_D66_a030.npz
    S/polish.py lm_7_D66_a030.npz 17:110 --it=30 --out=p030_D66
