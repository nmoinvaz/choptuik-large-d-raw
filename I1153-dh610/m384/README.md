# I1153-dh610/m384: the h22 walk at M 384: its M error at W56 (B384), and whether W19's chart offset is truncation

Machine dh610 (i7-12700, 8 P + 4 E cores, 20 threads, 62 GB, Fedora 45), issue
https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Kit written on the coordinator's Mac on 2026-12-17 and tested
there with the kernel faked (`m384_test.sh`). No solve of this folder had run when this README was written.

## The questions

1. **B384: the walk's own M error at its bottom stored point.** W56 is at D 3.00915625 on the kept chart. The forecast
   for Δ(384) − Δ(320) there is about −2e-6.
2. **Is the chart offset at W19 truncation error?** W19 (D 3.0103125) gives Δ on its kept chart and on a fresh chart
   (`I1153-mm5/frontier/h22/W19`, `W19_newchart`). They differ by d320 = Δ(fresh) − Δ(kept) = +4.472497e-9 at M 320,
   as W13 and W16 do. If the offset is truncation error, d384 shrinks; if it belongs to the chart, it stays.
3. **Report only.** The centre-slope spectrum of each case's M 320 source and of its solved state: |F₁| and β/√(D − 3).
   On the walk's states β/√(D − 3) falls steeply toward the bottom (#1273). B384 tells whether that fall at W56 is
   M 320 truncation.

## Cases, in the order they run (`m384_summary.py plan`)

| case | start (M 320 state, sha256 pinned) | M | tag | role |
|---|---|---|---|---|
| B384 | W56/nh30915625h22w_D3.009156_M320.npz (9f89997b…) | 384 | k384bw56 | the walk's M error at its bottom stored point |
| K384 | W19/nh3103125h22w_D3.010312_M320.npz (9f7a0b4f…) | 384 | k384w19 | the kept chart |
| N384 | W19_newchart/nh3103125h22w_D3.010312_M320.npz (07ae0e85…) | 384 | n384w19 | the fresh chart |
| Z384 | K384's source, Δ0 = Δ(W19_newchart, M 320) | 384 | z384w19 | null: same chart, a start 4.47e-9 away in Δ |
| K256, N256 | as K384, N384 | 256 | k256w19, n256w19 | only when the verdict is BETWEEN |

**The start.** Each start is `hp/i1153/resample_tilted.py` of the M 320 state.
- Every field block, and the chart's h and h′ (as two even blocks on the half grid), go through `resample_z`'s exact
  path (#1179). It keeps the hi words, drops the lo words, and returns the trigonometric interpolant rounded once. Gate R3
  checks it within ½ ulp of mpmath's truth.
- Δ is kept bit for bit in double-double. The plan, nodes, valley, design and the rest of the meta are kept unchanged.
- The chart at M 384 is the same function as at M 320, to rounding. Gate R2 checks that the band above the design's
  harmonic 80 is below 1e-12 of max|h|.
- The spectrum confirms it on real data: W56's M 384 start reads |F₁| 273.5652980592913 and β/√e 0.164124, the same as
  its M 320 source and as the row of `hp/data/f1_beta_lowD.csv` (branch wip/i1273-walk22). In the stub test's
  real-input case, the resample alone moved |F₁| by at most 6e-14 and β/√e by at most 1.1e-16 on all six cases. So any
  change dh610 reports is the solve's.

## Bars, set by the Δ precision each question needs

A failed bar or control stops the driver. It writes `m384_stop.txt`, prints `M384 no REASON` and exits 1.

- **B0, the start.** Gates R1–R4 pass and the npz is the one the gate record names (sha256). Both resample controls
  (`--method numpy`, `--mutate parity`) exit 1 with R3 failed.
- **B1, the solve.** The pilot.py record must exist; a solve killed at the time cap leaves none and fails. Its stop must
  be lawful under AGENTS.md:
  - tol;
  - pilot.py's floor below 1e-20 ("floor");
  - the floor rule ("floor_cut": a call cutting max|F| by under 10x with max|dz| ≤ 1e-12);
  - or, where cuts under 10x come with max|dz| above 1e-12 (Newton's regime, which AGENTS.md says goes on to its cap),
    the step cap ("it_max") or pilot.py's stall rule ("stall").

  Then two bars: max|F| ≤ 1e-10, and the last taken step's |dΔ| ≤ 1e-9 for B384 and ≤ 5e-11 for every other case.
  `M384_B1_STRICT=1` accepts tol, floor and floor_cut only. stop_lam, the gate and errors always fail.
- **Where |dΔ| comes from.** pilot.py's jsonl records `dDelta` on Newton rows; the kit divides it by the row's
  line-search factor `lam`, to get the full step. Chord rows record only the last chord's max|dz|
  (`pilot.py chord_after`), which bounds its |dΔ| and is used in its place.
- **Why the lawful stops include it_max and stall.** None of the earlier 22-node M 384 runs with `--junk` ended by the
  floor rule (records under `I1153-dh610/nh/h22`):

  | record | end | \|F\| | last \|dΔ\| | last max\|dz\| |
  |---|---|---|---|---|
  | D3.0150/cj30150h22 | stall | 2.75e-11 | 1.08e-12 | 4.74e-5 |
  | D3.01475f/cj301475fh22 | it_max | 2.68e-11 | 7.31e-12 | 2.27e-3 |
  | D3.0145f/cj30145fh22 | SIGTERM after state 5 | 2.45e-11 | 3.23e-12 | 1.21e-2 |

  All three sit inside both bars, and none could have ended by the floor rule.
- **B2, the plan.** The own-plan |F| is ≤ 10x the record's final |F|, and the stored-plan |F| is within 10x of the
  record's (`pc384.sh`: `rii.py --check_only`, the walk's `check_stored.py` and `own_gate.py`). One `--replan` solve of
  the valley segment is allowed (`replan/`); then the check runs again.
- **B3, the chart.** The solved state's h and h′ are bit for bit the start's. Its plan is the start's, apart from the
  valley segment after a replan. Nodes and M are the start's.
- **Null.** |Δ(Z384) − Δ(K384)| ≤ 2e-10. The value is d384's measured precision and goes into `verdict.txt`.
- **Verdict at W19.** d(M) = Δ(N, M) − Δ(K, M):
  - TRUNCATION: |d384| ≤ 0.5 |d320|, and each chart's |Δ(384) − Δ(320)| ≥ |d320|.
  - CHART: |d384 − d320| ≤ 0.1 |d320|.
  - BETWEEN: anything else. M 256 then runs on both charts, with r1 = d320/d256 and r2 = d384/d320:
    - TRUNCATION if 0 < r1 ≤ 0.9 and 0 < r2 ≤ 0.9;
    - CHART if d256 and d384 are both within 10% of d320;
    - UNRESOLVED otherwise.

    Aitken's extrapolate of d(M) is printed as information.
- **Controls** (`m384_summary.py controls`, after B384 and after each verdict). On every passing case:
  - |dΔ| × 100 must fail B1, own-plan |F| × 100 must fail B2, and one ulp of h must fail B3. Where × 100 cannot fail
    (the value is more than 100x inside its bar), the control puts it at 100x the bar and says so.
  - With Z384: a planted Δ(Z384) = Δ(K384) + 3e-10 must fail the null.
  - With K384 and N384: Δ(N384) planted at Δ(K384) + r·d320 must give CHART for r = 1 and BETWEEN for r = 0.75. For
    r = 0 it must give TRUNCATION when both M changes are at least |d320|, else BETWEEN.

## The `--junk` setting (EXTRA, the same for every case)

`EXTRA="--junk 24 --junk_edge 8 --junk_sigma_floor 1e-12"` (with `--junk_delta_max` at its default 1e-9). The earlier
22-node M 384 runs at D 3.015–3.0145 differ, so this is the setting of the one that reached the lowest |F|:
`I1153-dh610/nh/h22/D3.0145f` (`run_h22_s3i_from475f.sh`, |F| 2.446e-11 at state 5).

| record | --junk setting | end |
|---|---|---|
| D3.0150/cj30150h22 | 24, edge 8, no sigma floor | 2.75e-11, stall |
| D3.01475f/cj301475fh22 | 24, edge 8, sigma floor 1e-12 | 2.68e-11, it_max |
| D3.0145/cj30145h22 | 24 | stop_lam at 2.0e-3 |

`--junk_sigma_floor` needs `driver.junk_subspace(sigma_floor=)`, which the drivers of venv-main (b9064340b), venv-1153
(448c64b8) and venv-1274 (0aa61ad79) lack. D3.0145f ran main 3841a12a's pilot.py with the overlay
`~/Source/scratch1153/overlay_floor`: main's driver.py, byte-equal to 2c5abb04f's, over venv-1153's kernel.

## Kernels: PY_RS, PY, OVERLAY

- **PY_RS** runs the resample and the kit's own scripts, isolated (`-I`). It needs `resample_z`'s exact path:
  venv-main (b9064340b) has it, venv-1153 does not.
- **PY** runs pilot.py and rii.py, with OVERLAY first on PYTHONPATH.
- **The API check** runs before any solve. `api_check.py` scans the worktree's pilot.py and rii.py, the modules they
  import and the driver in use. It refuses a PY (with its overlay) that lacks a Solver method, a driver name or a driver
  keyword they call. Three methods are named as unreachable: rii.py `--check_only` returns before `mode_lu`, `mode_jvp`
  and `mode_lu_solve`. Static results on the Mac (`--rev`):

  | build | API check |
  |---|---|
  | the worktree's HEAD | yes |
  | 448c64b8 (venv-1153's kernel) with 2c5abb04f's driver (the overlay) | yes |
  | 448c64b8 alone, b9064340b alone | no: `junk_subspace(sigma_floor=)` |

- **The smoke call** follows: pilot.py `--it_max 0` on B384's start (imports, chart, residual, about a minute). A failure
  stops the run before any Newton call.
- **The timing pilot decides which PY is faster** (`timing_pilot.sh`, step_timing_check.py's block Newton call at its
  M 80 state). The +57% once quoted for venv-main is not an A/B: `nh/D3.0109375f/ab/README.md` compares venv-main's
  calls (2956 s, 2950 s) with an expected 1882 s on venv-1153.

## Forecasts (not bars)

| quantity | B384 | K384, N384 | from |
|---|---|---|---|
| start max\|F\| | about 4e-3 | about 3e-3 | rn384 starts 3.6e-4 (D 3.022) and 1.7e-4 (D 3.026), doubling per 0.004 in D |
| Δ(384) − Δ(320) | −1.9e-6 to −2.3e-6 | −1.3e-6 to −1.6e-6 | −3.97e-9 (3.028), −2.73e-8 (3.022), doubling per 0.002 |
| calls | 4–8 | 4–8 | the junk-24 runs above: 4, 6 and 5+ calls from 2e-8, 1.7e-6 and 1.1e-3 |
| end \|F\| | about 2.7e-11 | about 2.7e-11 | the junk-24 runs above |

## Cost on dh610 (estimates, 10 threads, one job at a time)

One call takes 0.85 s per plan step: the D3.0150 and D3.01475f junk-24 runs on venv-1153 with the overlay, 4 calls in
12737 s over 3733 steps and 6 calls in 19606 s over 3860 steps. D3.0145f had one call of 3.6 h among calls of about
1 h.

| order | case | plan steps | one call (h) | case, 4–8 calls (h) | case at 20 threads (h) |
|---|---|---|---|---|---|
| 1 | B384 | 6099 | 1.44 | 5.8–11.5 | ≥ 6.8–13.5 |
| 2 | K384 | 5691 | 1.34 | 5.4–10.8 | ≥ 6.3–12.6 |
| 3 | N384 | 5328 | 1.26 | 5.0–10.1 | ≥ 5.9–11.8 |
| 4 | Z384 | 5691 | 1.34 | 5.4–10.8 | ≥ 6.3–12.6 |
| 5, 6 | K256, N256 | 5691, 5328 | 0.35, 0.33 | 1.4–2.8, 1.3–2.6 | |

- **M 256** per step is 0.22 s, from 0.85 s × (256/384)^3.3. The exponent comes from the M 320 and M 384 step costs.
- **Point checks and the spectrum** add minutes; the smoke call about one.
- **Totals in series:**

  | run | hours |
  |---|---|
  | B384 | 5.8–11.5 |
  | to the verdict (B384, K384, N384) | 16.2–32.4 |
  | with Z384 | 21.6–43.2 |
  | M 256, when BETWEEN | +2.7–5.4 |

- **Twenty threads and parallel runs do not pay on dh610.** 16 threads took +17% time against 10 (the coordinator's
  notes), and two 10-thread jobs side by side about +200% each.
- **Memory is not the limit.** The junk runs peaked at 3.4–3.5 GB.
- **Caps.** `CAP_H` (16 h) caps each M 384 solve, enough for 8 calls of B384; `CAP_H_LO` (5 h) caps each M 256 solve. A
  capped solve stops the driver and keeps its checkpoint, and a rerun resumes from it.

## Commands on dh610

Start after the two γ jobs end; this run must be the only heavy job. Check with
`pgrep -fl 'pilot.py|rii.py|gamma'` and `free -g` (the driver wants 8 GB available).

1. **Code.** Use a worktree of the branch: main b9e24d62 plus `hp/i1153/resample_tilted.py`.

   ```
   cd ~/Source/choptuik-large-d && git fetch origin wip/i1153-m384
   git worktree add --detach ~/Source/choptuik-m384 FETCH_HEAD
   ```

2. **Raw.** Make a sparse clone of its own, with this folder in it.

   ```
   cd ~/Source && git clone --filter=blob:none --no-checkout git@github.com:nmoinvaz/choptuik-large-d-raw raw-m384
   cd raw-m384 && git sparse-checkout set --no-cone /RAW_DATA_REPO /make_index.py /INDEX.md /.gitattributes README.md \
     /I1153-mm5/frontier/h22/W19/ /I1153-mm5/frontier/h22/W19_newchart/ /I1153-mm5/frontier/h22/W56/ \
     /I1153-mm5/frontier/h22/planchk/check_stored.py /I1153-mm5/frontier/h22/planchk/own_gate.py /I1153-dh610/m384/
   git checkout main
   ```

3. **Timing pilot.** Time the candidate kernels on the idle machine, a few minutes each. Add
   `vm384=~/Source/venv-m384/bin/python` after a fresh build (low-memory recipe: `VIRTUAL_ENV=~/Source/venv-m384
   CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 nice -n 10 bash build.sh` in the worktree's
   `hp/`, after `uv venv --python 3.14 ~/Source/venv-m384` and the requirements).

   ```
   cd ~/Source/raw-m384/I1153-dh610/m384
   bash timing_pilot.sh ~/Source/choptuik-m384/hp timing \
     v1153=$HOME/Source/venv-1153/bin/python3:$HOME/Source/scratch1153/overlay_floor vmain=$HOME/Source/venv-main/bin/python
   ```

   Take the fastest candidate that passes the API check. venv-main alone fails it, so it needs an overlay or is not used.
4. **Stub test, about 10 min.** Nothing outside a temp folder is written.

   ```
   WT=~/Source/choptuik-m384 REAL=~/Source/raw-m384/I1153-mm5/frontier/h22 nice -n 10 bash m384_test.sh \
     ~/Source/venv-main/bin/python | tail -3
   ```

   It must end `m384_test: every case judged as expected`.
5. **Dry run, then the run.** Shown with venv-1153 and its overlay for the solves, and venv-main for the resample.

   ```
   export RAW=~/Source/raw-m384 HPW=~/Source/choptuik-m384/hp PY=~/Source/venv-1153/bin/python3 \
     OVERLAY=~/Source/scratch1153/overlay_floor PY_RS=~/Source/venv-main/bin/python \
     EXTRA="--junk 24 --junk_edge 8 --junk_sigma_floor 1e-12"
   DRY=1 bash m384.sh | tail -2
   systemd-run --user --unit=m384 --same-dir --setenv=RAW=$RAW --setenv=HPW=$HPW --setenv=PY=$PY \
     --setenv=OVERLAY=$OVERLAY --setenv=PY_RS=$PY_RS --setenv=EXTRA="$EXTRA" bash -c 'bash m384.sh > m384.out 2>&1'
   ```

   The dry run must end `M384 dry` with `api_check: ... API yes` in `m384.log`. The run ends `M384 yes VERDICT ...` or
   `M384 no REASON`.
6. **Posts.** Read `m384.log` at each predicted call end (about 1.3–1.4 h per call). Push from a separate worktree of
   the raw clone with the files copied in, never from the live folder, as AGENTS.md says.

## Files

- `m384.sh` is the driver. It logs to `m384.log` and writes:
  - `summary.txt`, one line per case: bars, Δ(M) − Δ(320), the spectrum;
  - `verdict.txt`, the verdicts, the null and the controls;
  - `api_check.txt`, `kernel.txt` and `smoke/`;
  - `m384_stop.txt` on a stop.
- Each case has its own folder `<CASE>/`:
  - `start/` holds the start npz and its gate record, and the controls' `ctl_*_fail.json` and `.out`.
  - The pilot.py record, state, jsonl and log, and `run.out`.
  - `planchk/` holds the point check.
  - `spectrum.jsonl` and `spectrum.out`.
  - `replan/` appears only after a replan.
- `pc384.sh` is the point check, `api_check.py` the API check and `timing_pilot.sh` the timing pilot.
- `m384_summary.py` holds the bars, verdict and controls, and has its own selftest.
- `m384_test.sh` is the stub test.
