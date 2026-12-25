# I1326-series-win2: solutions 6, 7 and 8 of the ladder by the convergent center series

Machine: win2 (desktop-pc)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Runs of `solver/inner_conv/` (branch wip/i1326-series678) on solutions 6, 7 and 8 from D 46 to infinity. Numerical evidence.

- `states/`: series states (.npz: M, J, a, e = 1/(D-2), x). `states6/`, `states7/`: the (M, J) ladders. `walk6*/`, `walk7*/`: walks in D.
- `states/table/`: the states of `data/conv_weak2.csv` and of the a tests: `python3 weak2.py table data/conv_weak2.csv states/table`.
- `states/table74/`: an earlier copy of part of `states/table/`; use `states/table/`.
- `states/plant/`: the planted states of `python3 weak2.py check states/plant`.
- Other states of solution 8 at D 74: `w8_J150.npz`, `w8_25.npz` (J 130), `rootB_17.npz` (the root at Delta 1.65193 that is not a
  solution), `rootB_21.npz` (the same start at M 21, which is solution 8), `w8a_17_root.npz`, `w8a_21.npz` (a 0.025, J 130, not solutions).
- `rows/`: the ladder rows (`raw6.csv`, `raw7*.csv`), center rows of the full solves (`full6.json`, `full7.json`).
- `scripts/`: helpers of this task, run from `solver/inner_conv/`. `run/`, `logs/`: the command files and their output.
- `forecast.md`: each long run's forecast, written before it, and its score.

The first start of solution 7 (D 66), from the full solve `I1326-ladder/states/7_D66.npz`, with `full7.json` made by
`center_from_state.py`, `S` = `scripts/`:

    S/fs.py  7_D66.npz 0.030 17:80 --L=3 --W=1000,1000,100,100,10,10 --out=fs7_D66_a030.npz
    S/lm.py  7_D66.npz fs7_D66_a030.npz 17:80 --row=full7.json@crow/7_D66 --W=10:20,3:10,1:10 --out=lm_7_D66_a030.npz
    S/polish.py lm_7_D66_a030.npz 17:110 --it=30 --out=p030_D66

The first start of solution 8 (D 74, a 0.030), from solutions 3 to 7 (`bl74_3.npz` to `bl74_7.npz`, M 17, J 110):

    S/lmrow.py --law=1/(n+1) --n=8 --W=10:8,0.1:8,0.01:8,0.001:8 --out=lr8b.npz 3=bl74_3.npz 4=bl74_4.npz 5=bl74_5.npz 6=bl74_6.npz 7=bl74_7.npz
    S/lmfree.py lr8b.npz 17:130 --out=lf8_17_130.npz
    S/lmfree.py lf8_17_130.npz 17:130 --it=80 --out=a8_17_130.npz
    S/ls.py a8_17_130.npz --out=ls8b_D74.npz      (ls.py is the first form of weak2.py solve)

The second start, from solutions 5, 6 and 7:

    S/lmrow.py --law=1/(n+1) --n=8 --W=10:4,0.1:3 --held-only --out=lr8s.npz 5=bl74_5.npz 6=bl74_6.npz 7=bl74_7.npz
    python3 weak2.py solve lr8s.npz --out=rootB_17.npz
    python3 weak2.py solve rootB_17.npz --lift=21:130 --delta=0.5 --out=rootB_21.npz
