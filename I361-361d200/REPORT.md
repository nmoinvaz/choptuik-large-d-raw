# REPORT: the second program from D 240.1 down to D 200 (#361)

## Verdict

**D = 200 is reached.**  `nk_box_second_wide.py` closes [21/5000, 1/198] in three intervals.  With the 49 earlier ones,
its `cover` finds one unbroken range [0, 1/198], so every real D >= 200.  Delta(1/198) = 1.695088752462 +- 5.0e-13 (the
radius of a rigorous enclosure).

Status word: *certified* (computer-assisted, trusted code of section 11 plus Lemma 10).  Not reviewed, not repeated on
a second machine.

| interval (e) | D | J | Z | Y0 | Z2 |
|---|---|---|---|---|---|
| [21/5000, 3329/742500] | 225.04 to 240.10 | 72 | 0.9152 | 2.31e-14 | 3.01e10 |
| [3329/742500, 7079/1485000] | 211.78 to 225.04 | 76 | 0.9036 | 3.85e-14 | 3.52e10 |
| [7079/1485000, 1/198] | 200 to 211.78 | 80 | 0.8973 | 5.77e-14 | 4.12e10 |

## Commits (branch wip/i361-second-d200, base 46bf9feb4, tip before this report 12a89e8e9)

e453cbd3f, 372185560, 6e7504e54, 70d95b9ea, 60d7d52e2, 5c835460e, 3a891b8a8, bc67ac825, 4052d0d09, 6677a8966,
f068c01ab, 830399ba4, d1c2269ce, e83898358, 497435c9c, fa054d193, d8e14bada, 2c6cc9b7a, 46b648d33, 12a89e8e9.

origin/main moved to fd0e2bcbd during the task.  Its changes do not touch the files of this branch that I compared
(`solver/inner_conv/nk_box_second*.py`, `proof/A_all_box_second.md`).  SOFTWARE.md was regenerated on the branch.

Raw output: folder `I361-361d200` of choptuik-large-d-raw, pushed at 9799398ce.

## How D = 200 was reached

1. **Lemma 1 (step 1).**  Its contraction constant was 0.91 (J 60) and 1.23 (J 72) at e = 0.0046, against a measured
   0.028.  The multiplier of E's equation carried the growth with J: bounded by 2.34 and 3.16, measured 0.993.
2. **Lemma 10 (new).**  On a disc about m with radius R <= m the multiplier is at most 1.  The constant no longer grows
   with J, so the block can grow and the intervals can be wide.
3. **The inverse's degree.**  On the wide intervals A_B of degree 3 fails (Z = 1.126 at (22, 1), J 74).  Degree 7
   passes.
4. Degree 10 for the center over an interval, and near columns formed in groups, for memory.

`nk_box_second.py` is unchanged.

## Commands, exit codes and decisive lines

The commands are in section 16 of `proof/A_all_box_second.md`.  The exact lines run are `laneA.txt` and `laneB2.txt` in
the raw folder.  They went through `scripts/gate.py`, which computes an interval's defect products in one job and loads
them in another, and holds a lock over the heavy phases.  The bare commands of the note were not run again.

| run | exit | decisive line |
|---|---|---|
| center over [21/5000, 1/198] | 0 | 12 nodes, 9257 s |
| interval 0 of 3 | 0 | Z = 0.9152, closes, 4538 s |
| interval 1 of 3 | 0 | Z = 0.9036, closes, 4376 s |
| interval 2 of 3 | 0 | Z = 0.8973, closes, 7338 s with waiting |
| cover, 52 intervals | 0 | [0, 1/198] is covered by 52 intervals that close and join |
| table, `--check` | 0 | matches the records, 3 rows |
| delta | 0 | 268 of 268 stored rows lie in the enclosures |
| `nk_box_compare.py` nk_box1 to 4 | 0 | 19, 7, 17 and 225 rows, 0 outside |
| old interval, section 14 (cut 17, k 0) | 0 | Z 0.7439 (was 0.7442), closes |
| old interval, section 15 (top) | 0 | Z 0.9657 (was 0.9663), closes |
| old interval, section 14 (cut 7, k 6), probe 12 | 0 | Z 0.7256 (was 0.7250), 0 above |
| `e0centre` | 1 | Lemma 1 does not close |
| `drope` | 1 (see below) | Y0 = 81, does NOT close |
| `ainv` | 1 (see below) | Z = 1.7e4 |
| probe `noinverse` | 1 | 12 columns, 5 above their bound |
| `disc` (R > m) | 1 | Lemma 10 needs ... R <= m |
| `--rdisc=1/100000` | 1 | the disc must hold more than the interval |
| `Wide.second` with omega 1.9 | 1 | the Cauchy radius is not below omega |
| cover `gap`, `join`, `radius`, `code` | 1 | not covered |
| table `stale`, `gap`, `value` | 1 | |
| delta `shift` | 1 | 0 of 268 |
| compare nk_box4 `shift` | 1 | 225 of 225 outside |
| Lemma 1 table `--mutate=low` | 1 | 4 measured values above their bounds |
| Lemma 1 disc `--mutate=left` | 1 | 5 of 6 discs above 1 |
| first wide interval, degree 3 | 1 | Z = 1.126, does not close |

`drope` and `ainv` ran while my wrapper still dropped the program's return value, so their logs say exit 0.  The exit 1
above comes from the bare program run again on the stored record (`mut_drope_exit.log`, `mut_ainv_exit.log`), which
returns the verdict without recomputing.

## Not done

- No independent review of Lemma 10 or of the changed program.
- No probe and no mutation on a new interval: they ran on the third old interval (J 60).  A probe at J 80 did not fit
  before the cap.
- No second machine.
- The first two old intervals were repeated with earlier states of `nk_box_second_wide.py` (before the options
  `--kdeg` and `--pa`, both at their defaults there).  `cover` uses the old records themselves.
- README and the papers are not edited.

## Faults in this run

- **Memory limit.**  My jobs exceeded 6 GB in all twice: 7.5 GB from about 23:56 to 00:00 UTC, and up to about 9 GB
  from about 01:15 to 01:55 UTC.  In the second case a job waiting for my lock kept 4 GB, and my first attempt to release
  it trimmed the working job instead.  No result depends on it.  After that a waiting job released its own pages.
- The first wide interval (88 min) was run with the degree-3 inverse and could not close.  The top one was stopped for
  the same reason.
- I stopped several of my own jobs by process id, after checking the parent chain to my lane runners.  `process-arriba
  kill` leaves WMI-launched jobs alone.  I also paused one with `process-arriba pause`.
- I printed the keys of data/nk_box1..4.json, including the first program's J, M and Z, while looking at
  `nk_box_compare.py`'s input.  My J came from my own pilot before that.  I did not read nk_box.py, nk_point.py,
  nk_cert.py or section 7 of proof/A_all.md beyond its statement.

## Wrong or out of date in the notes

- Section 15 says e = 1/198 is out of reach for any J.  That holds for its program only.  Section 16 supersedes it.
- `--parts=CENTRE:DIR:CUT` (table, cover, delta) splits on every colon, so Windows paths with a drive letter fail.  Use
  relative paths.
- Numbers on the degree of the inverse, the center's degree and Lemma 1 at rho' rest on scripts and logs of the raw
  folder (`patest.py`, `lowdiag.py`, `lowdiag10.py`, `preview.py`), not on tracked scripts.  `preview.py` was edited
  after the run the note cites.

## Proposed findings row

certified, not reviewed (#361): the second program now covers every real D >= 200; Delta(D=200) = 1.695088752462 +-
5.0e-13.  It needed Lemma 10 (the E multiplier is at most 1 on a disc in Re e >= 0) and an inverse of degree 7 in e.

## Proposed issue comment

The second program reaches D = 200.  `nk_box_second_wide.py` closes [21/5000, 1/198] in three intervals, and with the
49 earlier ones it covers every real e in [0, 1/198] as one family.  Delta(200) = 1.695088752462 +- 5.0e-13.

Two changes were needed.  Lemma 10: on a disc about m with radius R <= m, the multiplier of E's equation is at most 1,
so Lemma 1's constant no longer grows with the block.  The approximate inverse has degree 7 in e, since degree 3 fails on
the wider intervals.

Status: certified, not yet reviewed.  Details in proof/A_all_box_second.md, section 16, on wip/i361-second-d200.
