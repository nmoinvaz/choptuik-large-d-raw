# Task: a blind second implementation of H2 at three harmonics (#364)

You run on a Fly sprite for t5, the coordinator of choptuik-large-d. You wrote none of the files named here.

**Where it stands.** Theorem B(3) needs Lemma J1 at M = 3. Its step H2 bounds W = Y^+- - Y_in^+- on (0, u*], u* = 0.00855, for ln n >= 82 (`proof/J1_M3.md` 1 to 3, in double precision with sampled sups). A first certificate exists on the branch `wip/i364-h2path` (not merged when this was written). t5 read its code and found no error, but a claim of this kind needs a second implementation before anything rests on it.

**Blind rule.** Until part 3 is committed do not open the branch `wip/i364-h2path`, the raw folder `I364-h2path-sprite`, or any file named `j1_h2_path_M3*` or `J1_h2_M3_cert.md`, here or on GitHub. You may read `proof/J1_M3.md`, `B_chain.md` 2, 8, 16 and 17, `B5_inner.md`, `B3_scope.md` 13 to 15, `J1_lemma.md`, `J1_flow_M3.md`, `J1_tube_box.md`, `lemma6_sector_M.py`, `j1_h2_M3.py` (the double-precision version) and `b5_numeric.py`.

**Part 1, the derivation.** In `~/out364w/derivation.md`, write the majorant along gamma'(t) (the ray arg z = pi/2 + 0.3 from |z| = 0.002, then rho = t exp(-c theta) to the real target t) from the field itself: each row, its kernel, each forcing term, the eps-part, the b-mode row, the quadratic rest, with the source line of each. Then the bridge on the real axis between targets, in the label frame. Mark every step that the notes prove only at M = 1 and check whether it holds at M = 3: F''s continuity argument (B_chain 17.3), Lemma Pi (17.6), J1_lemma 3's label bound at 4 x 4. **This is the most valuable part: the first certificate assumes all three.** Prove each at M = 3, or name the line that fails.

**Part 2, the constants.** Your own script `solver/proof/j1_h2_second.py`, python-flint. The Jacobian of the field from your own formulas or automatic differentiation in ball arithmetic: do not import `b5_bounds`, `b5_formulas`, `b5_label` or `j1_labelflow_M3_rev`. You may use lemma S's series and tube (`lemma6_sector_M.py --M=3`, tube over the +-1e-9 box: 5781 times the centre's) and must say so. Prove gamma' in lemma S's domain D (r_p = 0.110). Enclose the sups on cells along the path. Prefer another route than cells of constant sups where you can: a Taylor model in the path's parameter, or a validated ODE for the majorant instead of an upper sum.

**Part 3, the closing.** The majorant's solution at the targets 0.0045, 0.006, 0.0072, 0.0081, 0.00855 from B5(1)(3)'s start data with (H8)(ii)'s delta = (1, 200, 10, 20): E_vol and the sum of x_Phi. Then the bridge: H2 closes at ln n = 82 with how many targets at pad 1e-12? Pass: at most 6. Write a forecast of E_vol and of the sum (J1_M3's sampled 12.58 to 18.85 and 1.7e7 to 9.2e9) before the first run. Commit.

**Part 4, the comparison.** Now open the branch and compare number by number in one table: gammas, R_Phi, R_C, T_F, E_vol, x at each target, the bridge's sups, the chain. Every pair of upper bounds may differ; a term that one of the two bounds **below** the other's sampled value, or a row that one lacks, is a finding. Name each one and say which is right.

**Controls.** Each must exit 1: the sign of the fast rate, the Phi <- P entries dropped, cells halved, a path with c = 0.03 to 0.00855 (it leaves D). At M = 1 the same code on u* = 0.0092, c = 0.03 must bound the actual |Z1| of `n0_inner.py`.

Write-up: `proof/J1_h2_M3_second.md`, at most 100 lines, the verdict first. Edit no other note. Status word *certified* only for what both programs enclose.

## How you work (read first)

You run headless on a Fly sprite (x86-64 Linux, 8 cores) for t5, the coordinator of choptuik-large-d. Read AGENTS.md
first and follow it. You have no GitHub credentials and no `gh`: you cannot push or post, and t5 copies your branch to
GitHub and posts for you.

- Your worktree is `~/w364w` on branch `wip/i364-h2second`, made from origin/main. Commit at each step that works and at least every
  10 minutes, and after each commit run `git format-patch 37d7232de..HEAD -o ~/out364w/patches/`. The sprite can restart
  without warning and kill you, so anything not committed can be lost.
- Python: `~/venv/bin/python` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, sympy, numpy). At most 4 processes, all
  under `nice -n 10`. Run anything longer than 2 minutes as `nohup nice -n 10 ... > ~/out364w/<name>.log 2>&1 &` and wait
  on its log. Your shell's background jobs die after 2 hours. `hpkernel` is not installed and must not be built.
- The sprite may have only 8 GB and no swap, and it restarts when memory runs out. Run every sympy command, and any Python run that builds large tables, as
  `( ulimit -v 4500000; nice -n 10 ~/venv/bin/python ... )`, so it fails with a traceback instead. Do not cap Lean. `sympy.simplify` and `solve` on logarithms with
  rational coefficients can fill the memory in a minute; solve linear equations by their coefficients.
- Scripts take output paths as arguments. Never write a path of your own home folder into a script in the repository.
- Edit only the files your task names. Never edit README.md or the papers. If a note or a log says something wrong,
  report it; do not fix it unless the task says to.
- Commit messages: a title of at most 72 characters (count it), with a prefix the repository's history uses (`proof:`,
  `notes:` or the script's name), a body of 1-3 sentences, no attribution lines, and no mention of AI.
- Every number you quote comes from a file a script wrote. Read times from `date -u`. Say what each ± is.
- Every new check must be able to fail: give it a `--mutate=` that makes it fail, run that, and give the exit code.
- Before a run longer than 10 minutes, write its forecast (time and result) in `~/out364w/forecast.md`, then score it.
- Before you finish, run from the root: `wrap_prose.py --since 37d7232de`, `proof_status_lint.py`,
  `check_links.py`, `make_doc_index.py check`, and `check_la_sites.py` in solver/proof. Each must exit 0. A literal |
  inside a table cell must be written \| even in a code span.
- Cap: 6 hours from your start. Write `date -u` to `~/out364w/start.txt` first. At the cap, commit what works, write the
  report and stop.
- Finish by writing `~/out364w/REPORT.md`: the verdict first; then the branch's commits; each command you ran, with its
  exit code and its decisive line; what is not done; anything wrong in the notes; a proposed findings row (at most 400
  characters, with its status word from AGENTS.md); and a proposed issue comment.
- Before your report, run `check_csv_makers.py` (every CSV you add must be named in a tracked script, with the command that writes it) and `make_doc_index.py write`. Say in the script if it needs an 80-bit `np.longdouble`:
  ARM Macs have only 64 bits, so such a script must stop there with a message.
