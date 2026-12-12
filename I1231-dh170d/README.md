# I1231-dh170d: D 3.04335 at M 384 and M 512 on the tilted chart (#1231, order from t5 at 19:32 UTC 10 Dec)

Machine: dh170-fedora (Linux x86-64, i7-7700, 8 threads, 31 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1231

Code: main 0c3698db6 in worktree `~/Source/choptuik-1231d`, venv `~/Source/venv-1231d`, `hp/build.sh` with the low-memory recipe
(LTO off, 16 codegen units), 6 jobs, nice 10. Build log, time and peak memory in desk/.

- `inputs/`: `lowD343_D3.043350_M384.npz` (the plain-chart M 384 state, I343-win2/states, blob a122ed72, copied unchanged and cmp'd
  against `git show`), dh610's records for `floor_cut_check.py`
- `tools/`: `run_stage.sh`, mm5's `build_seed_tilt.py` (I1231-mm5e/tools, blob 703195410), the build script
- `desk/`: predictions (written before each stage), checks, results
- `out/s384/`, `out/s512/`, `states/`: the two solves and the M 512 seed

Plan: (1) floor_cut_check and its controls; (2) tilted M 384 from the plain state, flags of dh610's D 3.04315 M 384 run
(`--tol 1e-28 --accept 1e-20 --floor_ratio 0.1 --tol_step 1e-30 --hmax 0.05 --A 1.45e-3 --kappa 5.5 --floor_cut 10 --floor_dz 1e-12
--it_max 8`), 8 threads; (3) exact resample to M 512 with `build_seed_tilt.py` (selftest and `--mutate=1` first), then
`pilot.py --replan`, mm5's flags. Stop rules: the floor rule with the max|dz| guard, 10 h per stage, 16 GB.

Status 02:06 UTC 11 Dec: stage 1 DONE (floor, |F| 2.43e-29, 3 calls, 6.27 h); stage 2 not run (t5, 22:01 UTC: mm5 takes M 512). State out/s384/pilot_D3.043350_M384.npz, tails out/s384/tails_D3.043350_M384.json, results in desk/pred_stage1_D3.04335_M384.md.

Stage 2 (t5, 02:07 UTC 11 Dec: run M 512 here after all): predictions desk/pred_stage2_D3.04335_M512.md (pushed 64124fc09), seed selftest ok and --mutate=1 exit 1 (desk/seed_selftest.txt), seed states/seed_D3.043350_M512.npz sha256 c11549905d12b7bc8b0fbc723f56fc5ea0c6aac76c6ef5081138e52e832ccdbd, started 02:08:34 UTC (unit i1231d-s512, cap 65000 s = twice the central 32.5 ks), output out/s512/.

Status 06:52 UTC 12 Dec: stage 2 DONE. The first start (seed_D3.043350_M512.npz, the M 384 plan) had a non-finite residual in its outer segments 13-19 and was stopped (out/s512_inf_start_stopped/); `tools/replan_seed.py` replans every segment (control `--mutate=1` exits 1, desk/replan_seed_control.txt) and wrote states/seed2_D3.043350_M512.npz (sha256 aaa017e30516bde0a9b4b9f8d9dfa427e0ddb7700e814ea0b267f28d64951a7b); the run in out/s512/ started from it at 02:18:29 UTC 11 Dec (unit i1231d-s512b), was stopped at the call 2 checkpoint (16:36:52) and resumed 16:36:57 (unit i1231d-s512r, `tools/run_stage_resume.sh`, its own run_resume.log) on t5's order; the floor rule ended it at call 4 (06:48:27 UTC 12 Dec, |F| 8.90e-29, 4 calls, 102.6 ks of wall in all). State out/s512/pilot_D3.043350_M512.npz (sha256 692c6c28c0171f5243da9f4c96a8e4ca6b028678bb0313e5da9702482fe33acc), tails out/s512/tails_D3.043350_M512.json (control fires), results in desk/forecast_call2_D3.04335_M512.md and desk/pred_stage2_D3.04335_M512.md.
