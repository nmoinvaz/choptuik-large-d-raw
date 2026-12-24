# I361-second-rerun-dh370: closing of the second solution at D = infinity with the merged nk_point.py (e7b03a507)

Machine dh370-fedora. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/361

- `cut_main.log`: `nk_point.py` of `wip/i361-convergent` e7b03a507 (code hash 653ff95e8380), the closing command of A_all_second.md section 12, 4 threads. Exit 0.
- `cut_norm.log`: the same with `--mutate=norm`. Exit 1, Z 1.6700, Z + Cr 2.5277, DOES NOT CLOSE.
- `run_cut.sh`: the wrapper both used.
- `diff_vs_m1.txt`: `cut_main.log` against my earlier closing with the merged file of 759800f31 (`m1.log`, code hash 325c3956348c), timing prefixes, code line and `time -v` block left out.
- `times.txt`: wall time and peak memory of both.
