# I361-box-lower2-macm3: the second certificate of the echoing solution carried below D 279.8

Machine: macm3 (MacBook Air M3, 24 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

Program: `solver/inner_conv/nk_box_second.py` of choptuik-large-d at sha256 7c2be77483b3166c..., the one that made the
records of I361-box-lower-macm3 (branch `wip/i361-box-lower2`; a copy is in `old_program`).

| files | what |
|---|---|
| `centre_r3.json.gz` | center of the range [21/6250, 1/250] |
| `centre_r4.json.gz` | center of the range [1/250, 41/10000] |
| `centre_r5.json.gz` | center of the range [41/10000, 21/5000] |
| `box_r4` | interval records above e = 9/2500: intervals 6 to 15 of 16 on [21/6250, 1/250] |
| `box_r5` | interval records above e = 1/250, and the controls on the upper one |
| `box_r6` | interval records above e = 41/10000 |
| `cover` | the joins of all ranges, and the three mutations of the join check |
| `logs` | every run, with its command, exit code and `/usr/bin/time`; `disc_J*` are the disc steps alone |
| `forecast.md` | forecasts and scores |
| `queue.sh`, `after.sh`, `queue2.sh`, `final.sh`, `drive.sh` | what started the runs and the final checks |
| `backup*.sh` | what copied the outputs here |
| `diag` | forecast model, node residuals, `disc_only.py` and `scan_lemma.sh` (where Lemma 1 stops) |
| `old_program` | the program |

The other ranges of `cover` are in I361-box-lower-macm3. The note is section 15 of proof/A_all_box_second.md.
