# I1231-mm5h: residual drift of the tilted pilot states across hp revisions (#1231 order from t5)

Machine: mm5 (Mac mini M5 Pro, NEON). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231

`inputs/` holds dh610's tilted pilot states (from raw I1153-dh610/pilot and I1231-mm5e): D 3.04315 M 384 (solved at hp
rev d9a62394, recorded |F| 1.49e-28) and D 3.0430 M 320 (solved at 9b0e817b, recorded 1.08e-27).
`tools/build_site.sh WORKTREE SITE` builds hp's release kernel of a worktree into its own site folder (PYTHONPATH=SITE).
`tools/eval_F.py HPDIR STATE OUT.json` reads |F| of a state with pilot.start_state and pilot.Chart on its stored plan.
`desk/` holds the build logs and the evaluations (`desk/eval/*.json`).

## Result (2026-12-11)
No kernel drift. Builds: d9a62394 (multidouble 6.4.0, multishoot 5.1.0) and c1f95a4f (6.8.0, 5.3.2); 2 of the cap of 6.
Each state's |F| is the same bit for bit on both builds and on main 8e42ee38 (`desk/eval/*.json`), and with 1, 2, 4, 8 and
10 threads. The residual sits in one block, the tilted segment (0.01, 0.02): 9.05e-17 against at most 7.8e-30 in every
other block, and the phase row is the recorded F. A designed-chart state (h and h' in its meta, dh610's nh3130r) reproduces
its recorded 1.8225398619967e-27 bit for bit on these kernels; moving its h and h' by +-1 ulp takes the tilted block from
2.6e-30 to 2.6e-16 (`tools/h_perturb.py`). The x-chart pilot states rebuild h and h' with numpy's exp, cos and FFT at
read time (`pilot.tilt_chart`), and numpy, scipy and an exact 50-digit h give 9.05e-17, 9.24e-17 and 1.24e-16 on the 3.04315
state (`tools/h_variants.py`). `tools/where_F.py` lists the blocks.
