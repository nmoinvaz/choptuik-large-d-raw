# I1231-dh610: low-D lifts D 3.425 M 256 -> 320 and D 3.2 M 320 -> 384 on dh610

Machine: dh610 (i7-12700, 20 threads, 62 GB, Fedora). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231
Order: t5, 2026-12-11 ~20:00 UTC (the 12 threads beside i1153kfstep): macm3's recipe of the D 3.4 M 320 lift (I1231-macm3h).
Code: ~/Source/choptuik-1153-nh/hp (wip/i1153-nh-hold, 50a92af3, has the lift options and fix 191bf1139), venv ~/Source/venv-1153.
Inputs: copied unchanged, cmp against git show origin/main (sha256 prefix): lift1231_D3.4250_M256.npz (I1231-macm3, 8ea74eb4...),
lift1231_D3.2000_M320.npz (I1231-dh170c/d3.2, d00f74e7...).
Layout: inputs/ states, out/ jsonl rows and run logs, logs/ unit logs, desk/ forecasts and results, states/ the lifted states.
