# I1195-d3-sprites: the RT equations at D = 3 itself, their review, and the shape of the layer near the center

Machine: Fly sprites choptuik-sprite2 (d3/) and choptuik-sprite4 (review/, layer/), 8 vCPUs, 8 GB, 2026-12-25.
Issues: https://github.com/nmoinvaz/choptuik-large-d/issues/1195, https://github.com/nmoinvaz/choptuik-large-d/issues/1328

- `d3/`: the walk in eps = sqrt(D - 3) and W = eps omega_1 (`states/`, with walk.csv), the solves at eps = 0 (`eps0/`), at 192 points (`m192/`) and their logs. Table: solver/rt/data/rt_d3.csv. Note: notes/LOW_D_AT_3.md.
- `review/`: the second derivation's logs. Note: notes/LOW_D_AT_3_review.md.
- `layer/`: logs of solver/rt/rt_d3_layer.py, and shapes.pkl; its maps of the fields are left out (mkmaps.py makes them from the states). Note: notes/LOW_D_LAYER.md.
- Each folder has the agent's REPORT.md and forecast.md. The states are files of `rtshoot` (solver/rt/shoot).
