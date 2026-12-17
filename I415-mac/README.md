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
