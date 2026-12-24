# I361-box-lower-macm3: the second certificate of the echoing solution carried from e = 1/2000 to e = 9/2500

Machine: macm3 (MacBook Air M3, 24 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

Program: `solver/inner_conv/nk_box_second.py` of choptuik-large-d, sha256 7c2be77483b3166c..., branch
`wip/i361-box-lower`. The range [0, 1/2000] uses `centre.json.gz` of folder I361-box-second-macm3 (commit 843bd052c054).

| files | what |
|---|---|
| `centre_r1`, `centre_r2b`, `centre_r3b` `.json.gz` | centers of the three certified ranges |
| `box_r0`, `box_r1`, `box_r2b`, `box_r3b` | the 32 interval records |
| `cover` | the cover and its gap, join and radius mutations |
| `logs` | every run, with its command, exit code and `/usr/bin/time` |
| `forecast.md` | forecasts and scores |
| `drive.sh`, `queue*.sh`, `stage*.sh`, `probes*.sh`, `parts.txt` | what started the runs, and the `--parts` string |
| `diag` | node residuals, Lemma 1 on the disc, `contraction.py` and its logs (q of Lemma 1) |
| `centre_r2`, `box_r2` | range 2 with a center of degree 11, which did not close |
| `centre_r3` | range 3 as first tried, up to e = 1/250, where the top intervals did not close |
| `centre_p1000`, `centre_p300`, `probe_*` | the first probes at e = 1/1000 and 1/300 |
| `old_program` | ranges 0 to 2 before the review's edits to the program (sha256 6ef418...) |
| `box_top_J60` | one J = 60 interval at e = 1/250 |
| `recheck` | the cover of the four stored records on [0, 1/2000], with their own program, run at the start |
