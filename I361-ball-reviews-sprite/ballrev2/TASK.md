# Task: independent review of the closing lemmas of solution 2's mode count (#361, P13 of notes/PROOF_QUEUE.md)

You run on a Fly sprite for t5, the coordinator of choptuik-large-d. The issue text is in ~/outballrev2/issue.md. Your worktree starts from the branch wip/i361-ball-close (a9a93d9aa). You did not write any of it.

**The state.** proof/A_all_modes_cut.md counts the growing modes of the second echoing solution at D = infinity: five multipliers outside the unit circle, two of them gauge. The criterion (**) bounds what the head of 80 powers and 101 harmonics leaves out. A first review (proof/A_all_modes_ball_review.md) found the method right and three faults (F1 to F3). The closing work answers them and replaces the hypotheses H1, H2, H3 by lemmas: Lemma D and Lemma H2x (section 10), Lemma Omega (10.3), Lemma E (section 11), H1 (section 12). t5 runs the final assembly in balls elsewhere; you do not repeat it.

**The question.** Is each new lemma true as stated, is its proof complete, and does the program use it in the units and on the range where it was proved? If yes for all, what is the highest status word (AGENTS.md) the count of five may carry once t5's run closes, and what exactly stays trusted?

**Order of work**
1. **From the statements first.** Read sections 1 to 9 and the *statements* of the lemmas. Before reading a proof, write your own in ~/outballrev2/own.md, or the place where you could not. Then read the given proof and compare.
2. **Lemma D.** The true solution enters only through the plain bound r_t of the certificate, the weights e^(sigma |mu|) sit on the center's own coefficients. Check this for every place where a field of the true solution enters: the head's entries, the coupling head to tail, the tail's Gershgorin d, epsilon_th, the count itself. One product of two unknown differences with a weight on both would break it.
3. **Lemma H2x.** Redo the contraction for the rows >= 110 with the weight 1.25^j with your own code, in ball arithmetic (python-flint): theta, s, the power where r_t and s x^-j cross. The first version has only float64 constants; if your balls confirm theta < 1 and s, say so, since that removes one *conditional*. Your program goes into solver/inner_conv/review_ball_close.py with --mutate= controls.
4. **Lemma Omega and the profile's omega.** Derive the derivative of the monodromy with respect to omega yourself, and check a_Omega's constant and the statement "the head block is convex in u, d moves the other way".
5. **Lemma E.** The recursion for the center's fields beyond the stored window: check the start of the recursion, the bound for each field (Y, c, W, Z, G) and the powers where it hands over.
6. **H1.** The evolution family. Look up the theorems named (Pazy 5.6.1; Kato IV.1.1, V.3.2, IX.1.24; Tanabe, Sobolevskii) on the web and quote each hypothesis with its source; where a numbering cannot be verified, write *(unverified)* and give a proof or a reference you did read. Then check each hypothesis for this operator, above all the Holder continuity in t of the unbounded part and the domain that must not depend on t.
7. **The last open item of the author:** "I did not decide whether the weight on the sequence index, not on the layer, is needed or conservative" (tail_terms' `ga`). Decide it.
8. **The missing link:** "the identification of the eigenvalues of M outside |z| = e^(-0.1 pi/omega) with the growing modes was not re-proved". Prove it or name the lemma of proof/A_all_modes.md that says it, with multiplicity.

**Rules of evidence.** Planted truth first. A control's exit 1 counts only if its output shows the right line and the unmutated run exits 0. Quote file and line for each finding. Separate: wrong; gap; unclear; fine.

**Deliverables:** proof/A_all_modes_cut_review2.md (a verdict table by lemma first), solver/inner_conv/review_ball_close.py, REPORT.md. Do not edit the note or the programs you review. The center is ~/in361b/centre_36_m131.json (read only); the author's outputs are in ~/outballclose (read only).

**Memory.** At most 4 GB in all, 3 processes, no single run over 20 minutes; a Lean agent shares this sprite. Stop at 7 hours.

If the permission check declines a command, stop that line of work and write it in the report. Do not try the same thing in another form.

## How you work (read first)

You run headless on a Fly sprite (x86-64 Linux, 8 cores) for t5, the coordinator of choptuik-large-d. Read AGENTS.md
first and follow it. You have no GitHub credentials and no `gh`: you cannot push or post, and t5 copies your branch to
GitHub and posts for you.

- Your worktree is `~/wballrev2` on branch `wip/i361-ball-review2`, made from commit a9a93d9aa. Commit at each step that works and at least every
  10 minutes, and after each commit run `git format-patch a9a93d9aa..HEAD -o ~/outballrev2/patches/`. The sprite can restart
  without warning and kill you, so anything not committed can be lost.
- Python: `~/venv/bin/python` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, sympy, numpy). At most 4 processes, all
  under `nice -n 10`. Run anything longer than 2 minutes as `nohup nice -n 10 ... > ~/outballrev2/<name>.log 2>&1 &` and wait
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
- Before a run longer than 10 minutes, write its forecast (time and result) in `~/outballrev2/forecast.md`, then score it.
- Before you finish, run from the root: `wrap_prose.py --since a9a93d9aa`, `proof_status_lint.py`,
  `check_links.py`, `make_doc_index.py check`, and `check_la_sites.py` in solver/proof. Each must exit 0. A literal |
  inside a table cell must be written \| even in a code span.
- Cap: 7 hours from your start. Write `date -u` to `~/outballrev2/start.txt` first. At the cap, commit what works, write the
  report and stop.
- Finish by writing `~/outballrev2/REPORT.md`: the verdict first; then the branch's commits; each command you ran, with its
  exit code and its decisive line; what is not done; anything wrong in the notes; a proposed findings row (at most 400
  characters, with its status word from AGENTS.md); and a proposed issue comment.
- Before your report, run `check_csv_makers.py` (every CSV you add must be named in a tracked script, with the command that writes it) and `make_doc_index.py write`. Say in the script if it needs an 80-bit `np.longdouble`:
  ARM Macs have only 64 bits, so such a script must stop there with a message.
- If the permission check declines a command, stop that line of work and write it in the report. Do not try the same
  thing in another form.
