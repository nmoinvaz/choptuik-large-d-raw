# I361-box4-review-sprite: independent review of the certificate for D = 200 to 299.6

Machine: choptuik-sprite2 (x86 Linux). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

Output of solver/inner_conv/review_box4.py and review_box4_fields.py on the raw folder I361-box4-win2. The note is
proof/A_all_box4_review.md in the main repository.

- `runcheap.log`, `runslow.log`, with their scripts: every command with its exit code and decisive lines.
- `wide_cache.jsonl`, `wide*.log`: the high-harmonic and high-power bounds at 33 points.
- `center*.log`: the residual at the center polynomial. `curv.log`: second differences against C.
- `margin2*.log`: the rise of the contraction constant. `margin0.log`: the author's margin run on node 0, stopped after 18
  minutes with no result (`margin_one.py`).
- `forecast.md`: the forecasts, written before the runs and scored. `REPORT.md`: the reviewer's report.
