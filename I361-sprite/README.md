# I361-sprite: the tuned increments split into explicit, interior and outside parts (P6_route3.md section 10.8)

Machine: Fly sprite (x86-64 Linux, python-flint 0.9.0, mpmath 1.3.0), 2026-12-22 04:22 to 05:00 UTC. The folder `review/` was made on the
coordinator's Mac at 05:05 UTC. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

Numerical evidence. No bound and no certificate.

| file | what it holds |
|---|---|
| `split_K*_J*.log` | `route3_split.py K J --fit=phys`: the parts, their windows and constants; `_demix`, `_flip_*` are its controls |
| `dump_K*_J*.json` | the parts at every j (`--dump`), read by `--mechanism` |
| `mech_K11_J1600.log` | `--mechanism`: the 1/j coefficients and the late families |
| `planted*.log` | the planted truth and its four mutations |
| `forecast.md` | the forecast written before the K = 11 runs |
| `review/latefam2.py`, `latefam2_J400.log` | a second code for the late families: the serial expansion, gamma-function Kummer terms and an exact fit. Run it from this folder with the main repository cloned beside the raw one |
| `review/latefam.py` | the first version, without the fit: at mu = 5 the older tuning's own-family rest hides family 1 |

`partner/` holds the 1/j identity (notes/P6_route3.md section 10.9): the logs of `route3_partner.py` on the dumps above, its mutations, the report, and the coordinator's own exact check of the identity (`partner_id.py`, nu = 3 to 41).

`rest/` holds hypothesis (B) for every tuned order (notes/P6_route3.md section 10.10): the logs of `route3_rest.py` (`rest_K11_J800.json` is the K = 11, J = 800 run
against the exact recursion), its mutations (`rest_K7_J200_*.log`, `rest_*_tau2.log`, ...), the last reruns (`final_*.log`) and the forecast written before the runs.

`open/` holds the two parts of (H2') that no bound covered (notes/P6_route3.md section 10.12): the tables of the K = 13, J = 800 and K = 17, J = 300 expansions with
75-digit strings (`tables_*.json`, written by `route3_open.py --dump`), the logs of `route3_open.py` on them with every mutation, the forecast written before the runs, and in
`review/` the coordinator's reruns on the Mac.
- `abs/`: #361, the tuned constants in absolute values (route3_abs.py, notes/P6_route3.md 10.13): logs, exit codes and the forecast, run on the sprite. `abs/review/`: every command and control again on arm64 macOS, and `lem.py`, the two lemmas' inequalities on their own. Tables: `open/`.

`signed/` (2026-12-22, notes/P6_route3.md 10.14): `F.json`, `F17.json` (dumps of `route3_open.py --dump`, K = 13 and 17), the logs of `route3_signed.py` (`runall_final.log` holds every mode and control), `forecast.md`, `REPORT.md`. `review/`: a second implementation of the majorant, written from the note's formulas, at L0 = 25 and 40.

`super/` (2026-12-22, notes/P6_route3.md 10.15): `forecast.md`, `REPORT.md`, the logs of `route3_super.py` (referee, tables, template, tail factors, late level, controls) and `F17.json`, the K = 17 dump it reads.

`lemmaz/` (2026-12-23, notes/P6_route3.md 10.16): the logs of `route3_super.py --lemmaz`, `--template`, `--linshare` and `--rho`, the controls and `forecast.md`. `lemmaz_rerun/`: the same commands and controls run again on a sprite from the merged code, and `route3_lemmaz_check.py`, a second evaluation of the constants; `summary.txt` lists each run's exit code and the code wanted.
