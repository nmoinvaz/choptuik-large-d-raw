# I1231-dh610: low-D lifts D 3.425, D 3.2, D 3.15 (M 384 -> 512), D 3.5 and D 3.475 on dh610

Machine: dh610 (i7-12700, 20 threads, 62 GB, Fedora). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231
Order: t5, 2026-12-11 ~20:00 UTC (the 12 threads beside i1153kfstep): macm3's recipe of the D 3.4 M 320 lift (I1231-macm3h).
Code: ~/Source/choptuik-1153-nh/hp (wip/i1153-nh-hold, 50a92af3, has the lift options and fix 191bf1139), venv ~/Source/venv-1153.
Inputs: copied unchanged, cmp against git show origin/main (sha256 prefix): lift1231_D3.4250_M256.npz (I1231-macm3, 8ea74eb4...),
lift1231_D3.2000_M320.npz (I1231-dh170c/d3.2, d00f74e7...).
Layout: inputs/ states, out/ jsonl rows and run logs, logs/ unit logs, desk/ forecasts and results, states/ the lifted states.
D 3.15 M 384 -> 512 (lift1231v, order t5 2026-12-11 ~21:55 UTC): input lift1231_D3.1500_M384.npz (I1231-dh170, cmp equal). Solve 21:55 to 04:25 UTC, unit stopped at 04:52 UTC
in the timed step after it (t5's order), so no rc file. Result: desk/result_D3.15_M512.md.
D 3.5 and D 3.475 (M 256 -> 320, tags lift1231w and lift1231x): unit i1231q, started 04:52 UTC after i1231v was stopped; inputs lift1231_D3.5000_M256.npz and lift1231_D3.4750_M256.npz.
D 3.5 and D 3.475 (M 256 -> 320, tags lift1231w and lift1231x): both rc 0; results desk/result_D3.5_M320.md and desk/result_D3.475_M320.md; states in states/.
