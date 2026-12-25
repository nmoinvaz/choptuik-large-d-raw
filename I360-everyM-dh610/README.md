# I360-everyM-dh610: raw output of the Theorem A(M) at M = 9 and every closed M task

Machine: dh610-fedora (Fedora, x86-64). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/360

Branch `wip/i360-every-m` of choptuik-large-d (base e59cdb719). Python: venv-1294.

- `cut1/`: first program (`nk_point.py --cut`) output at M = 9; logs in `logs/cut1*`.
- `cut2/`, `cut2_J100/`, `cut2_J130/`, `cut2_J130b/`, `cut2_pol/`, `cut2_S160/`, `cut2_best/`: second program centres and
  verify JSONs on the 2^-128 grid at several block sizes.
- `fine/`: centres M = 1 to 9 on the 2^-160 grid, block 130, window 200, with `centre_M*_verify.json`.
- `angle/`: the diffs for the wrong branch-point angle (not applied).
- `logs/`: every run's log, including the controls (`ctl1_*`, `ctl2_*`).
- `forecast.md`: forecasts and scores. `polish_more.py`, `regrid.py`: scratch scripts replaced by `every_m_fine.py`.

Not pushed until the coordinator accepts the work.
