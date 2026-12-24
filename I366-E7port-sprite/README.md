# I366-E7port-sprite: chain E7 run once from the repository (b1_ustar_chain.sh --ball=tight --cells=panel), with its controls

Machine: Fly sprite (x86-64 Linux, 8 cores, AMD EPYC), python-flint 0.9.0, FLINT 3.6.0, Python 3.14. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/366

- `chain/`: the run of the committed code (records, logs, `done.txt`, `lemmaS.json` the run's own lemma S file).
- `chain_run1/`: the first run, before the fixes of the report (j1_h2 dropped `--ball`; no log audit). Kept as evidence: its `j1_h2.json` and
  `jscan.json` were made with the default ball, which is why they differ from the stored E7 records.
- `h8_L62.5.json`: B8's (H8) record at L0 62.5, a copy of `I366-E4-sprite/E7/h8.json`.

Command, from solver/proof of the branch wip/i366-e7-port:
`PYTHON=$HOME/venv/bin/python bash b1_ustar_chain.sh --ball=tight --cells=panel OUT 0.01359556 0.1166 0.00888 62.5 h8_L62.5.json 0.139 1,1000,10,20 1e-8`
