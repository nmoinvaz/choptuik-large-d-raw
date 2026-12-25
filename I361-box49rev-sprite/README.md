# I361-box49rev-sprite: the review of section 15 of the second box certificate (e in [9/2500, 21/5000])

Machine: a Fly sprite (x86-64 Linux, 8 cores, 8 GB), 2026-12-25 04:29 to 05:30 UTC. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

The review is proof/A_all_box_49_review.md of branch `wip/i361-box49-review` (its scripts are `solver/inner_conv/nk_box_49_*.py`).
Inputs, read from I361-box-second-macm3, I361-box-lower-macm3, I361-box-lower2-macm3 and I361-box49-dh610 of this repository.

| files | what |
|---|---|
| `logs/summary.txt`, `logs/*.log` | `final.sh`: the quick checks and their controls, each with its exit code (`rc=`) |
| `assembly.json`, `mut_*.log` | `nk_box_49_check.py`: the 49 rows it rebuilt, and the seven planted faults (each exit 1) |
| `sample/` | `nk_box_low_check.py sample` at four values of e (s1 to s4) and the noinv control (s4_noinv) |
| `disc_r5_*.log`, `disc_r5_0_shrink.log` | columns of D Phi at the real points t = +-10 of the two discs of 10 half-widths against M |
| `lem1/` | Lemma 1 on the disc of the last interval at rdisc 1/8000 to 1/4800 (`summary.log`) |
| `z2_last.log`, `z2_last_mutate.log` | central differences of D Phi against Z2 / a† (the mutate run was started with nohup: its exit code was not kept; the script returns 1 on its last line when FAILS is printed) |
| `REPORT.md`, `forecast.md`, `start.txt`, `final.sh` | the report, the forecast and its score, the start time, the script that wrote `logs/` |
