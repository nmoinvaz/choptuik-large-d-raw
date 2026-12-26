# Task leanhyp: derive the assumptions of `box_certificate` from numbers (Lean 4, #1329, choptuik-large-d)

You run headless on a Fly sprite for t5, the coordinator. `gh` is not available; the issue's text is in issue.md beside this file. You have no credentials and push nothing: t5 copies your branch to GitHub. You wrote none of the statements below.

**Why.** lean/DSS/NKBindBox.lean proves `box_certificate`: from a finite list of numbers (`BoxNumbers.Check`) and about twenty named statements, for every real e of a box there is exactly one smooth solution near the stored center. Some of the named statements are plain ball arithmetic at finitely many points: they stay. Others speak about ALL e of the box, or all points of an ellipse or a ball, and the program gets them from numbers at the nodes by estimates that Lean does not have yet. You prove those estimates, so that what is left are values at finitely many points. Another agent works on the solutions without an echo, another on the node series, and an agent on macmini-m5-pro writes lean/DSS/NKBoxNumbers.lean with lean/tools/gen_nk_box_numbers.py and changes solver/inner_conv/nk_box_numbers.py: leave all of that alone.

## Your part

Your worktree is based on merge/lean-bind-2. Read ~/outleanbind/REPORT.md first (hypotheses, findings, "Next"), then lean/review/leanbind_table.md whole, lean/DSS/NKBindBox.lean, NKBindNums.lean, NKBindCol.lean, NKBindNorm.lean, then proof/FORMAL.md rows 76 to 78 and 82 to 90, sections 3 and 7 of proof/A_all.md, solver/inner_conv/nk_box.py whole and nk_point.py lines 160 to 365.

In this order (the first four matter most):

1. **`grow` (nk_point.py:167).** One theorem: from the norms n of the fields at (Y, omega, e) and the moves y1, k, de, the fixed point `d` of `grow` bounds the norms of the fields at every (Y', omega', e') in reach, with the program's formulas for c, W, Z, G, E, P, Y1, Z1, R1. NKWideDelta, NKWideTau2, NKFieldWF and NKBoxLocal already carry a change of the field through c, W, Z, G and P: look there first and reuse it. State the contraction test of `grow` (`step(d) <= d` and the slope test) exactly as the code makes it, and say if the slope test proves what the proof needs.
2. **`hflds`, `hfldsW`, `hF` on the whole box** from the norms at the nodes: each real e of the box lies in the cell of a node, and item 1 carries the norms there (nk_box.py:93 to 98, `near`).
3. **`hcurv`** (the constant C, nk_point.py:360 `curvature`): Cauchy's estimate in s and t of x + s h + t k on two circles of radius (r2 - r)/2, with the bound of X'A G on the ball of radius r2 from item 1. The map is quadratic in Y apart from the exponential, so look for what NKField* and NKConcrete already give on complex lines.
4. **`hC` and `hnum`** (the ellipse, nk_box.py:117 to 125): the ball of the field for complex e from numbers with `cnums_of_numbers`, and the norms of c, W, G, Y1, Z1, R1 there from item 1 with `gH`. Also `|d_omega a_p| <= |a_p|/|omega|` and the same for b_p, so that `Ad` and `bW` follow from A and Z as the program uses them (nk_box.py:124).
5. **`hW`** (`WideAt`, nk_point.py:349 to 355 `beyond`): from the norms in the exponential weights, which item 1 carries over the cell (`Exact`, `change` with sigma and x).
6. **The parity lemma.** `tau_col` asks `hXA` for every f, the program's `Amax` holds for odd harmonics only. The change of G in a column with odd mu has only odd harmonics: prove it and state `tau_col` with `hXA` on odd f, so that `Check.hXA1` (XA >= 1 + e) can go.
7. **`hXAcol` over a cell** from its value at the node (nk_box.py:97: `XA0 * k ...`).
8. At the end `box_certificate_nodes`: `box_certificate` with every statement you removed replaced by the numbers at the nodes, and the table of leanbind_table.md for it, in ~/outleanhyp/rows.md.

`Check` may get new fields in a NEW structure that extends it (`BoxNumbers.CheckNodes`); do not change NKBindNums.lean, other files import it.

Known already, so do not report it as new: the program does cover the ball of radius r about the center, in `curvature` (r2 >= 0.02), not in `sample` (table, finding 6); the program takes the minimum over x' separately for TE, Td, Tw (finding 2), so allow three different x' where that is easy.

If a step of the program does not follow as written, that is the most useful result you can have: write the counterexample or the missing term at once, with the numbers of box 1 or box 2 (solver/inner_conv/data/nk_box_numbers1.json, nk_box_numbers2.json) if they decide whether it matters.

If one item resists for two hours, write down exactly where it stops, do the next one, and come back.

## Setup

1. Lean and Mathlib are on this sprite: ~/wleanhyp/lean/.lake is a link to /tmp/lake1305 (the files of ~/wleanbind and ~/wleanwide are built there: never delete ~/wleanbind, ~/wleanwide or ~/wleanbox). Never delete, clean or commit it. `export PATH=$HOME/.elan/bin:$PATH`. **Never write `import Mathlib`**: on this disk it takes minutes to hours. Import the DSS modules and the single Mathlib modules you use, in the committed files too. Write `date -u` to ~/outleanhyp/start.txt.
2. Read AGENTS.md, proof/FORMAL.md sections 3 and 5 (how a row is stated, what "proved in Lean" means here), and one finished example with its review files: lean/DSS/NKHigh.lean, lean/review/Axioms_leanbind.lean, MustFail_leanbind.lean, make_mustfail_leanbind.py, check_leanbind.py.
3. Mathlib's sources are under lean/.lake/packages/mathlib/Mathlib/. grep there for every name before you use it.

## Rules

- **Memory: 8 GB and no swap.** One Lean process at a time, `LEAN_NUM_THREADS=2`, under `nice -n 10`. Build only your own files (`lake build DSS.YourFile`). **Never run a full `lake build DSS`:** it takes hours here, and CI does it.
- State the theorem first, with `sorry`, and check that it says what the note says, before any proof. A hypothesis that stands for something not proved in Lean gets a name and a sentence in the file's docstring. Do not hide an assumption in a definition.
- If a proof fights you for more than 40 minutes, change the form of the statement or split it. Do not give up on the part: do the next item and come back.
- `warningAsError = true`; no `sorry`, no new axiom, no `native_decide`. `decide +kernel` and `norm_num` are fine.
- Review files as usual, named with your tag: lean/review/Axioms_leanhyp.lean (only propext, Classical.choice, Quot.sound), MustFail_leanhyp.lean (every new theorem broken at least once, each failing at once, the error count in its header; Lean stops at 100 errors, so split into MustFail_leanhyp_2.lean and so on below that), and a check in Python lean/review/check_leanhyp.py by sympy, mpmath or exact fractions that shares only the statement with the Lean and has `--mutate=` options that each exit 1.
- **CI's coverage rule (lean/review/ci_review.py), which earlier agents missed:** EVERY theorem of your files, helpers included, must be printed by lean/review/Axioms_leanhyp.lean and broken by lean/review/MustFail_leanhyp.lean. A break of theorem `x` in `namespace N` is named `wrong_x` and stands in `namespace N` too; a theorem whose name has a dot, or a break with another name, needs a line `target wrong_name full.name` in coverage.txt: write such lines into rows.md. Check it from the start with `python3 ~/covstatic.py ~/wleanhyp YourLib1,YourLib2 leanhyp`, whose four lists must be empty.
- Do NOT edit proof/FORMAL.md, lean/README.md, lean/DSS.lean's order of other lines, lean/review/coverage.txt or any note: other agents would collide. Add only your own import line to lean/DSS.lean. Put the text for FORMAL.md (your rows are 94 to 96), for the README table and for its check list into ~/outleanhyp/rows.md, ready to paste.
- A statement of a note that turns out wrong or unprovable as written is a finding: write it in the report with the reason, at once.
- No claim that anything is new. Titles of commits at most 72 characters, style `lean: prove ...`; no Co-Authored-By. Commit on your branch at each step that builds and at least every 10 minutes.
- If the permission check declines a command, stop that line of work and write it in the report. Do not try the same thing in another form.
- Stop after 9 hours, or when the list is done. End with ~/outleanhyp/REPORT.md, at most 80 lines: what is proved (theorem names and the exact statements), what is a hypothesis, the checks with exit codes, what failed, and what you would do next.
