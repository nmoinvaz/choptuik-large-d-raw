# I1331-rates-dh610: rtshoot modes of solution 2 at D 20.043653 and D 16.2684, and the logs of the run

Machine dh610-fedora. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1331 (part a). Branch `wip/i1331-s2-rates`.

- `states/`: RT states made from the stored series states of solution 2 by `series_to_rt.py` (M 24 to 64 at D 20.043653,
  M 32 at D 16.2684 and 18.058). Their Δ match `hp/delta_nodes.py 2 D` to 1e-10.
- `logs/`: every `rtshoot modes` log (ellipses `a_*`, refinements `r_*`, zero-finder `rates*`, the control `ctl_d12`,
  the stopped box `box_m32a.log`, which printed no result).
- `bey/`: Beyn column and vector files of the ellipses (`v_*`, `vl_*` lifted, `r_*` refined).
- `scripts/`: the shell scripts and `forecast.md`. `ser/`: the walk scripts and the M 25 J 160 series state at D 20.043653.
- The rows are in `solver/rt/data/rt_modes.csv` of the code repository, branch `wip/i1331-s2-rates`.
