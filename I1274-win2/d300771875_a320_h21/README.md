# I1274-win2/d300771875_a320_h21: gamma at D 3.00771875 on #1302's re-noded W102 seed at M' 320 (stretched grid), 21 nodes

Machine: win2 (Core Ultra 7 265K, 20 cores, 95 GB, Windows 11), alone after D 100000's k* rerun ended. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (with #1302). Order: t5 (nathans-macbook-air-m5-3/t5), run
directly over hc, 2026-12-21. Written before any check line; `forecast.md` the same. It is the M' 320 partner of macm3's
M' 256 reading `../../I1274-macm3/d300771875_a256_h21/`: their difference is the row's err (gamma dM).

## Input

`I1302-dh610/stage4/seed/w102s4_D3.007719_M320.npz` at raw 3b4b1c56f (stage 4's seed: W102 re-noded to the tilted
segment [0.0025, 0.02], F763), copied by `git show` into `C:/Users/nathan/Source/i1274-win2-work/states/w102s4_a320.npz`.
sha256 6da38561c74a1ae8a5b62bed2ca1a74477b590c68605226472a50de7e81fde47 (934570 bytes).

## Code and settings

- `hp/i1274/rii.py` from the worktree `C:/Users/nathan/Source/choptuik-i1274` (main 1a0cce9f; rii.py sha256
  ac056b7d..., the same file as main's), venv `C:/Users/nathan/Source/venv-i1274` (hpkernel built from 1a0cce9f for
  W61's run), one BLAS thread, 16 threads, a 36 h timeout.
- `chain.sh`: W61's chain on win2 (`../d3009000_m320_h22/`) with this state, sigma 9.3340, 16 threads, and the map
  and chart guard of dh370's W56 M' 256 run (each check's last `|F|` line must print ` M 320 map [1.94, 0.42]` and
  `chart designed`). `rule.py`: go when stored is at most 1e-14 and control is above 1e-10.
- Main run: `rii.py rii_a320_block <state> --tilt --storage block --plan stored --sigma 9.3340 --threads 16 --tol 1e-15
  --max_it 16 --newton 2 --compare --save d300771875_a320_h21_newton.npz`, output in `run.log`.
- Launch: `run.cmd` under `conhost.exe --headless`, started by WMI (`Invoke-CimMethod Win32_Process`), so the run
  outlives the hc session.

## Stop rules (t5 reads the log and reports)

The chain stops before the main run if the rule or the guard says stop. lambda more than 0.01 from sigma, more than
6 iterations, or a mode residual above 1e-15: report, do not rerun.
