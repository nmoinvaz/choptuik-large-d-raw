# I414-mac: lemma 6b1's covering check with C8 up to g0, on the stored M = 1, 3 and 5 coverings

Machine: mac (Apple M5 MacBook Air, macOS 27), /Users/nathan/venv-314 (python-flint 0.9.0 with FLINT 3.6.0). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/414. Code: solver/proof/lemma6b1_cover.py and lemma6b1_cover_M.py
on branch wip/i414-c8: the runs used e6903f84, folded with a print fix into 43cd2e44 (on main 591bee1e; the
branch's later commits change neither file); check_M5 and check_M5_droprow0 give the same output with 43cd2e44. One process at a time, nice 10.

C8 now asserts that the bands of the rows in use run from past u1 = max(u_out, g0) down to below u_in = 25, each
overlapping the next, so the tiles cover A1 = {25 <= |u| <= u1}: u1 = 260 at M = 1 and 3 (g0 = 257), u1 = g0 = 402 at
M = 5. `check --mutate=droprow:J` leaves out every tile of row J. The M = 5 runs are I38-macm3/lemma6b1_runs_M5_cert/,
and its disc inputs I39-mac/disc_inputs/; the M = 3 and M = 1 runs are those of the main repository
(solver/proof/lemma6b1_runs_M3_cert/, lemma6b1_runs/).

Files are listed below as they are written.

- c8_runs.cmd: the commands and the verdict each must give, written before the runs.
- base/: the checks before the change (choptuik-large-d 953ea71b), for comparison: base_check.log (M = 5 stored runs:
  PASS), base_M5_drop.log (--drop=9,5: three failures), base_M5_g0.log (--mutate=g0: fails at G0), base_M3.log and
  base_M3_drop.log (M = 3 certificate box: PASS; --drop=5,6: three failures), base_M1.log and base_M1_drop.log
  (lemma6b1_cover.py check: PASS; --drop=5,6: three failures). Every exit as stated.
- check_M5.{log,json}: the new check on the M = 5 runs. PASS, exit 0. "C8: the bands of rows 0-17 run from b_0 = 419.40
  to a_17 = 19.86, overlapping; A1 = {25 <= |u| <= 402}, u1 = max(u_out 260, g0 402): covered". The JSON's "a1" holds
  u_in, u_out, g0, u1, the rows in use, b, a and C8's verdict.
- check_M5_droprow0.{log,json}: --mutate=droprow:0. FAIL, exit 3, three failures: "rows do not cover 25 <= |u| <= 402:
  the outermost band ends at b_1 = 392.76, not past 402", and tile (1, 0)'s agreement point and connectivity (row 1's
  band does not meet G0).
- check_M5_drop9_5.log, check_M5_g0.log: --drop=9,5 and --mutate=g0. Exit 3 each, every line as in base/ and as in
  I415-mac/check_after_refactor_{drop,g0}.log, apart from the C8 line (C8 covered in the drop run; the g0 run stops
  before C1-C8).
- check_M5_nosuch.log: --mutate=nosuch is refused ("unknown mutation"), exit 1.
- check_M3.log, check_M3_drop5_6.log, check_M3_droprow0.log: M = 3 (CERT of mutations_M.py). PASS (u1 = 260, b_0 = 276.40,
  a_11 = 23.38); --drop=5,6 the three failures of base/; droprow:0 fails at C8 (b_1 = 249.76, not past 260) and at tile
  (1, 0). Exits 0, 3, 3.
- check_M1.log, check_M1_drop5_6.log: lemma6b1_cover.py check (M = 1): PASS (b_0 = 276.40, a_11 = 18.94); --drop=5,6 the
  three failures of base/. Exits 0, 3.
- c8_old_bound.py, c8_old_bound_M5.log: control. droprow:0 at M = 5 with C8's outer radius patched back to u_out = 260:
  C8 holds (b_1 = 392.76 > 260), and the check fails only at tile (1, 0) (two failures). Control exit 0. So C8's failure
  in check_M5_droprow0.log comes from g0. (Its C8 line still prints "u1 = max(u_out 260, g0 402)", the unpatched label.)
- recheck_M5.{cmd,log,json,time}: the full recheck, one process. Exit 0, "RECHECK: PASS": 366 of 366 discs from the
  stored inputs, box radii equal to the stored rows' on 274, largest |Lam - stored|/stored 4.5e-12; the check over these
  verdicts passes with the C8 line of check_M5.log, 366 tiles, 1188 polar rectangles, 957 links. 619 s of user CPU,
  13.2 min wall. Every line equals I415-mac/recheck_M5.log's apart from times and the C8 line.
- mut_{drop,centre,w,box0,lam}.log, mut_inputs_exits.txt: recheck's five input mutations (I415-mac/mut_inputs.cmd).
  Exit 3 each, every line as in I415-mac's logs apart from times.
- mutations_c8.log: mutations_M.py --raw=<this worktree> --only=cover_check_M3,cover_drop_M3,cover_droprow_M3,
  cover_check_M5,cover_droprow_M5: every verdict as expected, exit 0.
- recheck_M5_sign.{cmd,log,json,time}: recheck's sign mutation, one process. Exit 0 (caught): "0 of 366 discs certified
  from the stored inputs (must be 0)"; the check over these verdicts fails with 366 C1 failures and C8 covered. Every
  line equals I415-mac/recheck_M5_sign.log's apart from times and the C8 line. 447 s of user CPU.
- check_M5_droprow9.log, check_M5_droprow17.log: made after the runs above (not in c8_runs.cmd), to fire C8's other two
  parts, with 43cd2e44. droprow:9: "the bands of rows 8 and 10 do not overlap", and tile (10, 0); droprow:17: C8 alone,
  "the innermost band starts at a_16 = 26.52, not below 25". Exit 3 each.
