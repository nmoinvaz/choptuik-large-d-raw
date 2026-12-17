# Written before the runs (2026-12-17 06:15 UTC). From solver/proof/ of choptuik-large-d, branch wip/i414-c8;
# RAW = this raw-data worktree; P5 = ray.json's "x" of I38-macm3/lemma6b1_runs_M5_cert; CERT3 = mutations_M.py's CERT.
# Each line: the command, then the verdict it must give.
python3 lemma6b1_cover_M.py check --M=5 --h=1e-18 --x=$P5 --runsdir=$RAW/I38-macm3/lemma6b1_runs_M5_cert --json=$RAW/I414-mac/check_M5.json
#   PASS, exit 0; C8 line: bands of rows 0-17 from b_0 = 419.40 to a_17 = 19.86, A1 = {25 <= |u| <= 402} covered
python3 lemma6b1_cover_M.py check --M=5 --h=1e-18 --x=$P5 --runsdir=$RAW/I38-macm3/lemma6b1_runs_M5_cert --mutate=droprow:0 --json=$RAW/I414-mac/check_M5_droprow0.json
#   FAIL, exit 3; among the failures C8's "the outermost band ends at b_1 = 392.76, not past 402"
python3 lemma6b1_cover_M.py check --M=5 --h=1e-18 --x=$P5 --runsdir=$RAW/I38-macm3/lemma6b1_runs_M5_cert --drop=9,5
#   FAIL, exit 3, the three failures of I415-mac/check_after_refactor_drop.log (no C8 failure)
python3 lemma6b1_cover_M.py check --M=5 --h=1e-18 --x=$P5 --runsdir=$RAW/I38-macm3/lemma6b1_runs_M5_cert --mutate=g0
#   FAIL at G0, exit 3, as I415-mac/check_after_refactor_g0.log
python3 lemma6b1_cover_M.py check --M=5 --h=1e-18 --x=$P5 --runsdir=$RAW/I38-macm3/lemma6b1_runs_M5_cert --mutate=nosuch
#   refused (unknown mutation), exit 1
python3 lemma6b1_cover_M.py check $CERT3                 # M = 3: PASS, exit 0, A1 = {25 <= |u| <= 260}
python3 lemma6b1_cover_M.py check $CERT3 --drop=5,6      # M = 3: FAIL, exit 3, the same three failures as before
python3 lemma6b1_cover_M.py check $CERT3 --mutate=droprow:0   # M = 3: FAIL, exit 3, C8 at b_1 = 249.76 < 260
python3 lemma6b1_cover.py check                          # M = 1: PASS, exit 0
python3 lemma6b1_cover.py check --drop=5,6               # M = 1: FAIL, exit 3, the same three failures as before
python3 c8_old_bound.py ...                               # control: the droprow:0 run with C8's bound at the old 260
#   (a1_outer patched to u_out): C8 does not fire at M = 5 (only the gluing at tile (1, 0)), so C8's failure above comes
#   from g0
python3 lemma6b1_cover_M.py recheck --M=5 --h=1e-18 --x=$P5 --runsdir=$RAW/I38-macm3/lemma6b1_runs_M5_cert --inputs=$RAW/I39-mac/disc_inputs --procs=1 --json=$RAW/I414-mac/recheck_M5.json
#   RECHECK: PASS, exit 0, 366 of 366 discs, then the check with the C8 line as above
