# forecast (written 2026-12-23 15:48, after the unmutated full run started at 15:42)
- full `--all` (unmutated): about 20 min (nu = 553: 1 min, 737: 2.5 min, 1437: 10 to 15 min for the 5e4 pairs at 4 procs); result: exit 0, every check ok.
- `--mutate=slot --all`: stops at `slots`, about 1 min, exit 1.
- `--mutate=rest --all`: stops at `lemmaE`, under 1 min, exit 1; `--direct 553 --mutate=rest`: about 1 min, exit 1.
- `--mutate=gate --all`: stops at `closed`, about 30 s, exit 1.
- final unmutated run started 15:49, forecast 12 to 15 min (ν=1437 pairs dominate), exit 0
- second final run (adds direct_cut; the mutation had not reached the pool workers in the first one) started 16:10: forecast 20 min, exit 0, direct_cut ok with max ln(true/D) = -0.0006 at m = 101, L = 183 (the gate is tight there); mutate=tight and mutate=rest fail direct
