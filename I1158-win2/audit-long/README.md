# I1158-win2/audit-long: the 34 stored files under solver/proof that dh370's audit skipped as over 30 minutes, rerun at main

Machine win2 (Core Ultra 7 265K, 20 threads, 95 GB, Windows 11), runner t2b. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1158.

## Order (t5, #1158's comment of 2026-12-04 02:22 UTC, win2's row)

Run the 34 audit units skipped as over 30 min at main: below-normal priority, at most 6 at a time, started through WMI. Compare them by
the audit's own tools (`I1158-dh370/audit`: `classify.py`, `audit.tsv`), and add their rows. Raw `I1158-win2/audit-long`. Since #1159,
certificate outputs are bit-identical across platforms, so a difference is a finding, not the platform. Each item comes with a
control that is seen to fire, and a post on #1158. Do not edit README.md or the papers; propose text instead.

## Setup (fixed before the run)

| item | value |
|---|---|
| code under test | origin/main 983dd23b ("Math paper: the lower path's Krawczyk margins from the regenerated box") in `D:\choptuik-i1158w`; the stored files compared with are that checkout's. dh370's audit ran at `wip/i1158-audit` b28418ba; `git diff b28418ba 983dd23b -- solver/proof` is `gslow_svd.py` (new), `lemma6_jump_M.py` (+78 lines) and `lemmas_M_runs/fixed_point_guards.log`, none of them used by the commands below except `lemma6_jump_M.py` in the three 6a pilots |
| interpreter | `C:\Users\nathan\Source\venv-main1157` (Python 3.14.10, numpy 2.5.4, scipy 1.18.1, python-flint 0.9.0, requirements.txt of main) |
| runner | `tools/audit_run_win.py`, a port of `I1158-dh370/audit/audit_run.py` (blob b081f259; the original is kept as `tools/audit_run_dh370_orig.py`, `diff` shows the port's edits): same compare functions; the work copy is `git archive HEAD solver` at `D:\choptuik-i1158-audit-work`; each unit runs in a private tree (copy of `solver/proof` without the unit's declared outputs, junctions to the other `solver/` entries), `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONHASHSEED=0 PYTHONUTF8=1`, one process, cwd `solver/proof`. No symlinks (no privilege on this account), no `nice`/`timeout`: the cap kills the exact bash pid with `taskkill /T /F` (exit 124). Two mask additions for this machine's own Windows path prefix (`WROTE`, `PATHS`) |
| units | `tools/units_w.py`: 14 units that cover exactly the 34 files (checked against `audit.tsv`: the 68 skipped rows minus 19 `*_preP2b`, 13 inputs and pilots, `M5_PROGRESS.txt`, the killed run's log and two pilot logs); the commands are the inventory's and the documents' command forms |
| priority, parallelism | BelowNormal, `--jobs=6`, started by WMI `Win32_Process.Create` (outside the session) |
| memory | `commit_watch.ps1` once a minute to `commit.log` (alert only, `commit_alerts.txt` under 8 GB); the D 100000 tail (t5's) runs beside; if the headroom falls under 8 GB, my units are stopped by exact pid, never the tail |
| caps (s per unit) | M 5 boxes 8 h; mutated boxes with their readers 5 h; rows 12 h; the others 2 to 4 h |

## Controls, written down first

| what | control | seen to fire when |
|---|---|---|
| the port of the runner | six cheap units of dh370's audit rerun through it (`tools/validate_port.sh`, `validation/`): the status and size of each compared file equal dh370's `results/<id>.json` (4 equal, 2 differ with the same sizes) | any status or size differs from dh370's |
| the comparison, through the whole path | three planted units (`tools/units_ctl.py`: a flag changed, so the command is not the stored one): the comparison with the stored file must say `differs` | a planted unit says `equal` |
| the comparison, per output | `tools/control_compare.py`: for every compared file, an identity copy gives the run's status, and for each equal file one number changed in its last digit must make the comparison say `differs` | no mutation of an equal file fires |
| the 34 files | the mutated M = 5 boxes (w0, chart) carry D2's own controls: their `d2check` logs must say the midpoint form fails (exit 1) | the stored logs say it fails; a rerun that passes is a finding |

A deviation from a stored file is a finding to report with its size and place; nothing is loosened.

## Status

Staged 2026-12-04 02:4x UTC. The port check (six units) and the three planted controls ran before the start: see below.
