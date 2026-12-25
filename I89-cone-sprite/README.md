# I89-cone-sprite: the cone condition for every real D from 200 up, and the centers of the sharper boxes 1 to 3

Machine: Fly sprite choptuik-sprite2 (x86-64 Linux, python-flint 0.9.0, FLINT 3.6.0); the centers and samples were made on the Mac mini (arm64 macOS).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/89

- `REPORT.md`, `forecast.md`: the run's report and its forecast.
- `run_final2.log`, `nodes_final2.log`, `single_final3.log`, `fit_final2.log`, `planted_*.log`: the runs behind `solver/inner_conv/data/cone_range.csv` and `cone_range_nodes.csv` of the main repository. `ctl_*.log`: the controls, each of which must exit 1.
- `*.sh`: the commands, with the sprite's paths.
- `centers/`: `box1p`, `box2p`, `box3p`, the later runs of the all-harmonics certificate's boxes 1 to 3 (#361): the center as a polynomial in e (`poly.json.xz`) and the samples with the join log (`samples.tar.gz`). `nk_box.py` made them. Box 4 is in `I361-box4-win2`.
