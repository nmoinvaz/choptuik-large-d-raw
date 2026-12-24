# I361-box-second-macm3: the second program's certificate for every D from 2002 to infinity

Machine: macbook-air-m3 (Apple M3, 24 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

Code and note: `solver/inner_conv/nk_box_second.py` and `proof/A_all_box_second.md` on branch `wip/i361-box-second` of
choptuik-large-d. The final records were made at commit ee5150736 (program sha256 5c0f4c56...).

| path | what it holds |
|---|---|
| `centre.json.gz`, `centre.log` | the center of the four intervals (sha256 of the unpacked file 0165032f...) |
| `centre_rerun.log` | a second run of `centre`, exit 0, which gave the same file |
| `box/` | the final records and logs: four intervals, the cover, the probe and every control |
| `run_all.sh`, `run_all.log` | the driver of `box/` and its exit codes (the log also holds the two earlier sets) |
| `omega_grid.py`, `omega_grid.log` | float check of this center's omega against section 7's on 2004 values of e |
| `check_numbers.log` | `check_numbers.py --selftest` on the branch |
| `REPORT.md`, `forecast.md`, `start_utc.txt` | the report, the forecasts with their scores, the start time |
| `earlier/` | superseded record sets, pilots and centers, including the runs behind "What did not close" |

`REPORT.md` was written before this folder; its line that the records are not in this repository no longer holds.
