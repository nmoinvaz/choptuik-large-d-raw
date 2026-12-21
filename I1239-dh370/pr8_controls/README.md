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

All during the build, none during the runs listed so far:

- compiles 16:47:14-16:47:16, then `armsd.service` (Nice=10) 16:47:16-16:48:36
- compiles 16:50:27-16:50:29, then `armsdl.service` (Nice=10) 16:50:29-16:52:14
