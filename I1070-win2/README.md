# I1070-win2: γ at D 3.15 to 3.4 at M 96 and 160 (hp/lowD_gamma.py)

Machine win2 (Core Ultra 7 265K, 20 threads, 95.5 GB RAM). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1070 (coordinator t5's order of 2026-12-17, comment 7793380731). Written 2026-12-17 03:08 UTC, before the first run.

**Why.** `hp/data/gamma_all.csv` has γ from D 3.0096 to 3.044, then nothing until D 3.5. On 2026-11-21 every M 160 run was refused by the kernel's dense limit (M <= 128, raw I1070-dh170/README.md); the limit is now set by `HP_DENSE_M_MAX`.

**Build.** Checkout D:/choptuik-large-d at main 1d602bff (pulled from 9980cd93, scripts unedited). Python C:/Users/nathan/Source/venv-i1239/Scripts/python.exe; its `_hpkernel.cp314-win_amd64.pyd` has mtime 2026-12-11 12:56:51 -0800 (2026-12-11 20:56:51 UTC), 128132608 bytes. Raw worktree D:/choptuik-raw-i1070 (sparse) at origin/main 3dfd662f4. Runs write to D:/i1070-runs/ (outside git); finished files are copied here.

**Command** (`run1070.ps1`, started by `run_<tag>.cmd` through `conhost.exe --headless cmd.exe /c`), from D:/choptuik-large-d/hp, BelowNormal, `HP_DENSE_M_MAX=160`:
`python -u lowD_gamma.py D:/i1070-runs/<tag>.jsonl <state> --threads=6 --polish=2 --xtol=1e-11 --lam0=<L>`. The wrapper samples the working set and commit every 20 s (`<tag>.memlog`), kills the process above 40 GB working set or at 6 h, and writes `<tag>.exit` (exit code, wall, peak working set, peak commit).

**Inputs** (git blob checked against `git ls-tree origin/main`, meta read from the npz):

| run | D | M | file | blob | lam0 |
|---|---|---|---|---|---|
| 1a | 3.4 | 96 | T39-win/hp/data/lowD_states/lowDvh96_D3.4000_M96.npz | eb5817c60f56 | 3.2871 |
| 1b | 3.4 | 160 | I1231-dh170/inputs/lowDmac_D3.4000_M160.npz | 94f89256d089 | 3.2871 |
| 2 | 3.35 | 160 | I1231-dh170/inputs/lowDhm_D3.3500_M160.npz | 63f04f99d981 | 3.40945 |
| 3 | 3.3 | 160 | I1231-dh170/inputs/lowDhm_x0.00125-0.9_D3.3000_M160.npz | f0492cc9e7d2 | 3.5690 |
| 4 | 3.15 | 160 | I927-mac/inputs/lowDhm_x0.000625-0.9_D3.1500_M160.npz | 2515013d1ed2 | 4.39780 |

All five blobs equal the tree's; meta D and M equal the table's.

**Acceptance** (`../I1070-dh170/accept_1070.py`, unchanged): exactly one sign change in the bracket (`n_signchanges` 1) and F after the polish below 1e-27. Its controls, run first: `--selftest` exit 0 (`selftest_accept.log`), `--selftest --mutate` exit 1 (the F 1e-26 case passes when the bar is loosened to 1e-20, as it must; `selftest_accept_mutate.log`).

**Gate (run 1b alone, first determinant).** Go if the first determinant line prints and the working set stays under 40 GB. Stop and skip every M 160 run if the kernel refuses M 160 or the process passes 40 GB.

**Predictions, registered before the runs:**
- The kernel takes M 160 with `HP_DENSE_M_MAX=160` (about 90%). The dense n x n double-double matrix at n = 10241 is 1.7 GB per part, so a working set of 5 to 9 GB per run (dh170's estimate for n = 11521 was 6.4 GB).
- A sign change in the first bracket at D 3.4 and 3.35 (about 85%), at D 3.3 and 3.15 (about 70%): D 3.15's lam0 comes from the M 128 value, D 3.3's from an interpolation.
- Exactly one sign change given a change (about 90%). F after the polish below 1e-27 (about 65%; dh170 expects 1e-28 order for M 128).
- |γ(160) − γ(96)| at D 3.4 and 3.35 between 1e-10 and 1e-7 (about 70%; #628's M 128 − M 96 was 3.77e-9 at D 3.5); |γ(160) − γ(128)| at D 3.15 between 1e-9 and 1e-6 (about 60%).
- Wall per run: a determinant at M 160 on 6 threads 5 to 15 min; 8 to 14 determinants plus the polish, 1.5 to 4 h; three runs at once slow each other, so up to 6 h (about 70% that every run ends inside the 6 h cap).


## Results (all five runs ended 2026-12-17 03:56 to 05:26 UTC; committed 2026-12-17 05:26 UTC; the clock, not a guess)

Start times (UTC): 1b 03:07, 2 and 4 03:14, 3 03:56, 1a 04:12. Three runs at once from 04:12 to 04:26 and from 03:14 to 03:56 (1b, 2, 4); the ordering was set by the queue (3 after the first end, 1a after the second).
Verdict `accept_1070.py` on each record (`accept_results.txt`): **PASS on all five** (exactly one sign change, F after the polish below 1e-27 by 3 orders).

| D | M | λ | γ = 1/λ | n_signchanges | F after polish | determinants | wall (s) | cpu (s) | peak WS / commit (GB) |
|---|---|---|---|---|---|---|---|---|---|
| 3.4 | 96 | 3.2868049453279924 | 0.30424683442850586 | 1 | 5.77e-30 | 11 | 865 | 4010 | 1.0 / 2.7 |
| 3.4 | 160 | 3.286805166984344 | 0.30424681391063524 | 1 | 4.47e-30 | 12 | 4824 | 22135 | 3.27 / 6.38 |
| 3.35 | 160 | 3.409446177825573 | 0.29330276761775004 | 1 | 8.87e-30 | 7 | 3465 | 15080 | 3.27 / 6.37 |
| 3.3 | 160 | 3.562367525050232 | 0.28071219293576377 | 1 | 4.74e-30 | 18 | 5388 | 29442 | 3.68 / 7.0 |
| 3.15 | 160 | 4.397785945043288 | 0.22738714719098427 | 1 | 1.79e-30 | 7 | 2504 | 14628 | 4.1 / 7.65 |

The root is the sign-bracketed one (`brentq`, xtol 1e-11 in λ, so about 1e-12 in γ); this is a root-finder tolerance, not an enclosure. Per-determinant seconds at M 160: 190 to 480 (three runs at once, 6 threads each).

**Resolution changes (a change of M at the same D, not a bound):**

| D | change | value |
|---|---|---|
| 3.4 | γ(160) − γ(96) | −2.052e-8 |
| 3.35 | γ(160) − γ(96), stored γ(96) = 0.29330274206849105 (dh170) | +2.555e-8 |
| 3.15 | γ(160) − γ(128), stored γ(128) = 0.2273872422 (macm3, 10 digits, so ±5e-11) | −9.50e-8 |
| 3.15 | γ(160) − γ(96), stored γ(96) = 0.22738618769170593 | +9.59e-7 |

The sign of the change is not the same at D 3.4 (negative) and 3.35 (positive). γ(3.15) = 0.227387 is 0.705 of γ(3.5) = 0.3223855827556097. D 3.15 at M 128 → 160 (−9.5e-8) has the opposite sign to M 96 → 128 (+1.05e-6).

**Exit codes: not captured.** The wrapper's `.exit` files read `exit=` with no number (`Start-Process -PassThru` does not give the exit code without holding the handle). Each run is judged by its final record line (one line in each `.jsonl`), empty `.err` (0 bytes), and the acceptance script's exit 0. The `r1b` `.exit` also shows peak 0 (its sampler was attached by hand after the wrapper's own sampler read the launcher stub); the peak is in `r1b_D3.4_M160.peak`. The first 5 minutes of the `r1b` memlog hold stub lines "ws 0 GB". Nothing else failed; no run needed its second `lam0` guess.

**Predictions against the result:**
- Kernel takes M 160 with `HP_DENSE_M_MAX=160`: yes. Working set 3 to 4 GB per run (predicted 5 to 9; peak commit 6.4 to 7.7 GB).
- A sign change in the first bracket: D 3.4, 3.35, 3.15 yes; D 3.3 no (its first bracket ±1e-4, 1e-3 held only +1; found after widening to ±1e-2 with 18 determinants).
- Exactly one sign change: yes, all five. F below 1e-27: yes, all five (1.8e-30 to 8.9e-30; the 1e-28 I predicted was too high).
- |Δγ| of 1e-10 to 1e-7 at D 3.4 and 3.35: yes (2.1e-8, 2.6e-8). D 3.15 |γ(160) − γ(128)| of 1e-9 to 1e-6: yes (9.5e-8).
- Wall: determinants took 190 to 480 s (predicted 300 to 900 s), runs 0.7 to 1.5 h at M 160 (predicted 1.5 to 4 h); all inside the cap.

Files: `<tag>.jsonl` (record), `.log` (stdout), `.err`, `.memlog` (20 s samples), `.peak`, `.exit`; `run1070.ps1`, `memwatch.ps1`, `run_<tag>.cmd`.
