# I361-box-code-review-sprite: review of the code behind the second solution's box samples

Machine: a Fly sprite (x86 Linux, 8 vCPUs), 2026-12-26 15:39 to 16:52 UTC; `xsym-dh610/`: dh610, 17:02 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

Logs of `solver/inner_conv/box_code_review.py` (branch wip/i361-box-code-review, 814ed305b). `REPORT.md` lists each command, its exit code and the wanted one.
`xsym-dh610/true.log`: `box_code_review.py xsym DIR 90 41` on the matrices the samples read (0 entries differ, exit 0); `control_asym.log`: the same with `--mutate=asym` (exit 1).
