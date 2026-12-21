# I1239-dh370/pr8_controls: octo_corrector planted and wall checks and controls on main b97a4b18

Machine: dh370-fedora (i7-8700, 6 cores / 12 threads, Fedora 45).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1239 (task m511 from t5).

Purpose: PR 8 (main 92d83c0b) moved `newton_od` onto multisolver's ladder. The planted (a) and wall (b) checks of
`hp/octo_corrector.py` (notes/OCTO_DOUBLE.md 5.3) and their controls had not run on main's native build since.

## Build

- Code: worktree `~/Source/i1239-ctl`, detached at origin/main `b97a4b18e07a52046de29cffa12d272705baeffc`
  (main had moved on from 92d83c0b; it contains it).
- Venv `~/Source/venv-i1239ctl` (Python 3.14, `requirements.txt`), `hp/build.sh` (release, `-C target-cpu=native`,
  ISA `hpkernel avx2`, multidouble avx2; crates multidouble 10.4.0, multishoot 10.2.0, multisolver 0.9.2).
- multidouble Python package installed at commit `40c4a553280afedf3249f054368c90ba1490926a`, the commit `hp/pyproject.toml` names.
- Build 2026-12-21 16:31 to 17:09 UTC.

## Runs

From `~/Source/i1239-ctl/hp`, `RAW=~/Source/choptuik-large-d-raw`, `--threads 3`, `nice -n 10`, one at a time, each a systemd
user unit `i1239-<name>` started in order by `run.sh` (which stops at the first unexpected exit code).

| name | command (after `python3 octo_corrector.py`) | expected exit |
|---|---|---|
| a_planted | `planted $RAW $RAW/T129-win2/chain/anm_pin3_D180.5246.npz --out <dir>/a` | 0 |
| b_planted_mutate10 | the same with `--mutate 10` | 1 |
| c_planted_offsetqd | the same with `--qd 0 --mutate_offset qd --Delta_ref <a's qd Delta>` | 1 |
| d_wall | `wall $RAW $RAW/T129-win2/chain2/pred_pin3_D194.2746.npz --out <dir>/d` | 0 |
| e1_wall_offsetqd | d with `--mutate_offset qd` | 1 |
| e2_wall_mutate10 | d with `--mutate 10` | 1 |

Pass rules (fixed before the runs, from the scripts' own judgment):

- (a) octo-double pinned max|F| < 1e-40 and |Delta_od - Delta_qd| <= 1e-30; the script exits 0 on pass.
- (d) octo-double pinned max|F| < 1e-36; exit 0 on pass.
- Controls b, c, e1, e2 must exit 1.
- Stop rule: a check that should pass and fails, or a control that passes, stops the sequence. No rerun with other options.

## Overlap with other sessions on dh370 (UTC, 2026-12-21, from t5's m512-m514)

During the build:

- compiles 16:47:14-16:47:16, then `armsd.service` (Nice=10) 16:47:16-16:48:36
- compiles 16:50:27-16:50:29, then `armsdl.service` (Nice=10) 16:50:29-16:52:14
- one compile at 16:54:25 (about 1 s)
- compiles 16:59:23-16:59:24, then `armone.service` (Nice=10) 16:59:24-17:00:42
- about 1 s of compiles near 17:01

During the hold, after the build (no run of this folder was going):

- idle timing `timwin.service` (pinned to CPU 2) 17:10:27-17:16:04

Overlaps during the runs are listed below at the end.

During the runs (a_planted started 17:16:26):

- compiles 17:20:23-17:20:29, then `armfw.service` (Nice=10) 17:20:29-17:24:27
- compiles 17:52:56, 17:53:02-17:53:16, 17:55:22-17:55:28, 17:56:07-17:56:09; `arman8.service` (Nice=10, one core)
  17:56:09-17:58:53; compiles 18:02:11-18:02:17, 18:02:34-18:02:36, 18:02:50-18:02:54 (all during c_planted_offsetqd, started 17:52:01)
- all Nice=10 on one core (m520): compiles 18:13:00-18:13:07, 18:13:47-18:13:49; `armfs.service` 18:14:33-18:18:25;
  compiles 18:20:21-18:20:24; `armre.service` 18:21:47-18:23:20; compiles 18:24:32-18:24:34; `armpc.service`
  18:24:34-18:26:08; compiles 18:26:49-18:26:51; `armw1re.service` 18:26:51-18:28:27
- Nice=10 user units, counter runs pinned to CPU 5, builds brief (m521): arman8re 18:31:15-18:32:51; armbb 18:43:59-18:45:47;
  armb11 18:49:56-18:51:38; wbbr 18:51:45-18:51:55; armbt 18:57:12-18:58:56; armr9 19:00:38-19:03:27; wbbr2
  19:04:54-19:05:05; armrt 19:05:44-19:07:19; wbbr3 19:08:03-19:08:14; wbbr4 19:11:17-19:11:28; armtl 19:11:39-19:13:13;
  wbbr5+armru 19:17:28-19:19:44
- Nice=10 user units, counts pinned to CPU 5 (m522): wbbr6 19:21:04-19:21:15; wbbr7 19:23:53-19:24:14; wbbr8
  19:25:41-19:25:52; armrv 19:26:10-19:27:44; wbbr9 19:30:39-19:30:50; bsz 19:32:23-19:40:03 (one core, compress +
  counts); armg 19:41:32-19:44:20; wbbr10 19:47:37-19:47:48; wbbr11 19:49:10-19:49:21; armtq 19:49:29-19:51:04; armrgt
  19:51:16-19:52:51; wbbr12 19:54:55-19:55:06; armrgtr 19:55:20-19:56:55; arms 20:00:39-20:04:40; arms4 20:05:30-20:07:06;
  armhd 20:19:46-20:21:21; armhd2 20:22:23-20:23:58

Overlaps from 20:24 UTC on, if any, were not reported to this session.

## Results (all six exit codes as expected; sequence 17:16:26 to 20:34:14 UTC, `seq.log`)

| name | start (UTC) | wall | cpu | peak mem | exit | expected | verdict |
|---|---|---|---|---|---|---|---|
| a_planted | 17:16:26 | 612 s | 29 min 20 s | 263 MB | 0 | 0 | PASS |
| b_planted_mutate10 | 17:26:38 | 1523 s | 1 h 15 min | 218 MB | 1 | 1 | FAIL as required |
| c_planted_offsetqd | 17:52:01 | 4064 s | 3 h 13 min | 262 MB | 1 | 1 | FAIL as required |
| d_wall | 18:59:45 | 294 s | 14 min 0 s | 202 MB | 0 | 0 | PASS |
| e1_wall_offsetqd | 19:04:39 | 1390 s | 1 h 6 min | 261 MB | 1 | 1 | FAIL as required |
| e2_wall_mutate10 | 19:27:49 | 3985 s | 3 h 14 min | 257 MB | 1 | 1 | FAIL as required |

| name | octo-double pinned max\|F\| | rule | other |
|---|---|---|---|
| a_planted | 4.74e-42 (5 steps, converged) | < 1e-40 | Delta_od 1.700531269818162204386381200312382442797, Delta_qd 1.700531269818162204386381200312382348786, \|dDelta\| 9.4e-35 (<= 1e-30) |
| b_planted_mutate10 | 9.70e-38 (8 steps, not converged) | < 1e-40 | \|dDelta\| 4.7e-45 |
| c_planted_offsetqd | 3.37e-12 (3 steps, not converged) | < 1e-40 | \|Delta_od - Delta_ref\| 2.4e-8 |
| d_wall | 1.83e-41 (3 steps, converged) | < 1e-36 | Delta_od 1.696574658697940194493174859459649708447 |
| e1_wall_offsetqd | 5.16e-20 (1 step, not converged) | < 1e-36 | |
| e2_wall_mutate10 | 5.19e-36 (11 steps, not converged) | < 1e-36 | |

Files: `<name>.log` (the script's output), `<name>.exit`, `<name>.unit.log` (systemd's accounting), `a.json`/`a.npz` etc.
(the script's `--out` records), `a_qd_Delta.txt` (a's quad-double Delta used as c's `--Delta_ref`), `seq.log`, `run.sh`.
