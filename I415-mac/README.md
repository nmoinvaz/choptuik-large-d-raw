# I415-mac: lemma 6b1(5)'s 366 disc verdicts rechecked from stored inputs, and a row run that stores its inputs

Machine: mac (Apple M5 MacBook Air, macOS 27.0.1), /Users/nathan/venv-314 (Python 3.14.7, python-flint 0.9.0 with
FLINT 3.6.0, mpmath 1.3.0, numpy 2.5.4). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/415. Code:
solver/proof/lemma6b1_cover_M.py on branch proof/i415-disc-inputs (backup wip/i415-disc-inputs). At most 2 processes,
nice 10.

`recheck` runs lemma D (lemma6b1_disc_M.certify) again at every disc from the stored inputs alone, with no Lohner
step and no QR, checks the inputs' links (centre, w ball over X, disc 0's box against the ray's stored set), then runs
the covering check C1-C8 with these verdicts in place of the stored rows' ok flags. The runs are
I38-macm3/lemma6b1_runs_M5_cert/ (ray.json, row_JJ.json), and the inputs I39-mac/disc_inputs/row_JJ.json
(review_39/dump_inputs.py's record of every certify call, the inputs the stored rows do not keep).

Files are listed below as they are written.

- recheck_M5.{cmd,log,json,time}: the clean recheck of all 18 rows (366 discs), 2 processes. Exit 0, "RECHECK: PASS":
  366 of 366 discs pass from the stored inputs, box radii equal to the stored rows' on 274 (every disc of rows 3-17;
  rows 0-2: 4, 3 and 7), largest |Lam - stored|/stored 4.5e-12, max Lam 0.3321; then the covering check over these
  verdicts: "LEMMA 6b_1 CHECK: PASS", 366 tiles glued, 1188 polar rectangles, 957 links. 984 s of user CPU, 15.3 min
  wall at load about 150.
- recheck_M5_sign.{cmd,log,json,time}: the sign mutation (V_u = +V/2 in the defect) over all 366 discs. Exit 0
  (caught): "0 of 366 discs certified from the stored inputs (must be 0)"; the defect's low coefficients are not 0 in
  any disc (low_ok false), and the covering check over these verdicts fails with 366 C1 failures. 990 s of user CPU.
- mut_inputs.cmd (the five commands and their expected verdicts, written before the runs), mut_{drop,centre,w,box0,lam}.log
  and mut_inputs_exits.txt: one stored input broken each, every run exit 3 as expected. drop:9,5: no inputs.
  centre:0,10 (disc 11's centre ball): the centre is not in the ball. w:17,3 (the w ball's midpoint): W0 (p^_1 +- h) is
  not in it. box0:0 (disc 0's box at its midpoints): the ray's set is not in it, while Lam still matches (box radius
  2.4e-18 there). lam:17,3 (stored Lam x 1.01): Lam is not the stored one.
- m3_no_inputs.log: recheck on the M = 3 covering of the main repository (rows without inputs): "no stored inputs",
  exit 3.
- check_after_refactor{,_drop,_g0}.log: the plain check on the stored M = 5 runs after its code moved into full_check:
  PASS (exit 0); --drop=9,5 fails with the three failures of I38-macm3 (exit 3); --mutate=g0 fails at G0 (exit 3).
- pilot_row17/: row 17 run again with the changed row_run, which writes row_17_inputs.json before row_17.json, in a
  directory holding only a link to I38-macm3's ray.json (row.cmd, row.log, row.time; 1118 s of user CPU, 30 min wall at
  load about 150). All 10 discs certify, 1838 Lohner steps as stored. recheck.cmd: recheck_own.{log,json}, from its own
  files: PASS, Lam equal to the run's bit for bit on 8 discs, within 3.6e-12 on discs 7 and 8; recheck_vs_I38.{log,json},
  its inputs against I38-macm3's stored row 17: PASS, largest box radius equal on 3 of 10 (its QR is la's flint mode,
  not numpy's), Lam within 8.9e-10 of the stored. exact_rad.py and exact_rad.log: with the exact stored radii (no
  widening on reload), discs 3, 7 and 8 give the run's Lam bit for bit (exit 0), so the widening of at most 2^-29 of
  each radius is the whole difference in recheck_own.
