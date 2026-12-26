# I361-nk3-review-win2: outputs of the independent review of the third solution's certificate (#361)

Machine: win2 (Windows desktop, 20 cores), folder `win2/`; a cloud Linux machine, folder `sprite/`
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

The note is `proof/A_all_third_review.md` of the code repository; the scripts are `solver/inner_conv/third_review.py` and
`third_review_block.py`. The certificate's own output is the folder `I361-nk3-win2`, the center `I361-361nk3/center`.

- `win2/`, 2026-12-26 13:43 to 14:55 UTC: the parts that need the inverse of size 21115 (section 10 of the note).
  `nk3rev.sh` holds the commands, `run.rc` the exit codes. `blk` 60 block columns of the real A against a stated bound;
  `blk21` the same with 2.1 A against the stored block.npz (that of the must-fail control); `ctl_most`, `ctl_A` controls,
  exit 1; `y0` Y0 with the certificate's v; `program`, `columns` 30 single columns against the program's bounds
  (`prog/big_v.npz`).
- `sprite/`: the parts that need no inverse, on the block (20, 21, 20) and the real windows; `fres.npz` the center's
  residual in ball arithmetic (also read on win2, sha256 0ce312b6...); `final/` the last run of each quoted command.
