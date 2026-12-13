# I1274-dh370/D3.03_M320_f: D 3.03 M 320 re-solved on a fresh plan (pilot.py --replan --replan_all), then gamma by RII if it converges

Machine: dh370 (Fedora 45, i7-8700, 12 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (runner t2b, order of t5 2026-12-13 13:53 UTC).
Code: worktree `~/Source/choptuik-1274m` at origin/main 5936ee3b (hp rev 59e8fc15 and later), python `~/Source/venv-1274m`, hpkernel built with the low-memory recipe (`build.log`).
Input: `I1153-dh610/pilot/p5y_D3.0300_M320.npz` sha256 10613f5594030baf467ad109272a7332e0e8e3ffce8f831539e11fcd05f394dd, stored lam at D 3.03 7.01982603124736.
Command: `nice -n 10 python3 hp/i1153/pilot.py p5y_D3.0300_M320.npz <this folder> --replan --replan_all --A 2.5e-3 --tag p5yf --threads 6 --it_max 4 --stall 2 --stall_factor 0.5`.
Start check (mm5's, raw I1274-mm5/D3.03_M320_f/chk/): steps 3226 -> 6344 over all segments, 2103 -> 4922 tilted, state 0 |F| 1.12e-08.
Files: forecast.md (written before the run), calls.md (per call table), pilot logs and jsonl, p5yf states.
