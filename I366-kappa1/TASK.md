# Task: make (H-J) certified with a fixed outer radius (#366), choptuik-large-d

**Why.** proof/HJ_scope.md found that Route 2 gives (H-J), the hypothesis of Lemma J, at every ln n₀ tried from 14 to 50:
Lemma LC in full mode with the outer radius held at Z_B = 0.0085, then Lemma J. It is numerical evidence only, because
`hj_probe.py` patches the radius parameter κ₁ into `GeoLC`, and Lemma D′ is not written for Lemma LC and Lemma J. This
task does the missing parts that HJ_scope.md §2 (Route 2, "Missing") and §4 list.

**Steps.**
1. Read HJ_scope.md, proof/B_chain.md §1 (Lemma D′), §13 and §14, and the three scripts. Add an option `--kappa1=` (or
   `--zb=`, whichever states the fixed radius exactly) to `solver/proof/b8m_lc.py`, `b8m_lcj.py` and
   `b8m_lc_numcheck.py`. The default must leave every output bit for bit as it is: show it by rerunning the stored
   73.89 commands with and without the option and comparing with the stored logs, apart from times. κ₁ for a given ln n₀
   must be an exact rational times ln n₀ in arb, or a stated decimal rounded so that the radius is not larger than Z_B
   allows: say which, and why it is safe.
2. The record each script writes must carry κ₁ (and Z_B), and `b8m_lcj.py` must refuse a record whose radius differs
   from its own. Give that refusal a control.
3. Write Lemma D′ for Lemma LC and Lemma J as a new subsection of proof/HJ_scope.md: every place where R_out or κ₁ enters
   the two scripts, why each constant proved at n₀ then holds for all n ≥ n₀, and what it does not cover. Check the claim
   by reading every use of n₀, `nf`, `la.log(n)` and `Rout` in the scripts, not only the lines HJ_scope.md names. If a
   constant is not monotone in n, say so: that is a result, and the lemma then fails as stated.
4. Run the closure with `--lip` and then Lemma J at ln n₀ = 73.89 (control: must reproduce the stored record), 50, 45,
   40, 30 and 20 (forecast them first; HJ_scope.md has the probe's values), and `b8m_lc_numcheck.py` at 45. Each closure
   takes about 200 s and Lemma J 60 s, one process each, so run up to 4 at once. Add a control that must fail: the radius
   Z_B = 0.0101 at ln n₀ = 45.
5. Update HJ_scope.md's verdict and status words to what is then shown. Use *certified* only if the lemma of step 3 is
   written and complete; add "not reviewed" beside it, since an independent review comes later.

Edit only the three scripts named, `solver/proof/hj_probe.py` (to drop its patch if the option replaces it) and
proof/HJ_scope.md. Outputs go in `~/out366k/`.

## How you work (read first)

You run headless on a Fly sprite (x86-64 Linux, 8 cores) for t5, the coordinator of choptuik-large-d. Read AGENTS.md
first and follow it. You have no GitHub credentials and no `gh`: you cannot push or post, and t5 copies your branch to
GitHub and posts for you.

- Your worktree is `~/w366k` on branch `wip/i366-kappa1`, made from origin/main. Commit at each step that works and at least every
  10 minutes, and after each commit run `git format-patch origin/main..HEAD -o ~/out366k/patches/`. The sprite can restart
  without warning and kill you, so anything not committed can be lost.
- Python: `~/venv/bin/python` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, sympy, numpy). At most 4 processes, all
  under `nice -n 10`. Run anything longer than 2 minutes as `nohup nice -n 10 ... > ~/out366k/<name>.log 2>&1 &` and wait
  on its log. Your shell's background jobs die after 2 hours. `hpkernel` is not installed and must not be built.
- Edit only the files your task names. Never edit README.md or the papers. If a note or a log says something wrong,
  report it; do not fix it unless the task says to.
- Commit messages: a title of at most 72 characters (count it), with a prefix the repository's history uses (`proof:`,
  `notes:` or the script's name), a body of 1-3 sentences, no attribution lines, and no mention of AI.
- Every number you quote comes from a file a script wrote. Read times from `date -u`. Say what each ± is.
- Every new check must be able to fail: give it a `--mutate=` that makes it fail, run that, and give the exit code.
- Before a run longer than 10 minutes, write its forecast (time and result) in `~/out366k/forecast.md`, then score it.
- Before you finish, run from the root: `wrap_prose.py --since origin/main`, `proof_status_lint.py`,
  `check_links.py`, `make_doc_index.py check`, and `check_la_sites.py` in solver/proof. Each must exit 0. A literal |
  inside a table cell must be written \| even in a code span.
- Cap: 3 hours from your start. Write `date -u` to `~/out366k/start.txt` first. At the cap, commit what works, write the
  report and stop.
- Finish by writing `~/out366k/REPORT.md`: the verdict first; then the branch's commits; each command you ran, with its
  exit code and its decisive line; what is not done; anything wrong in the notes; a proposed findings row (at most 400
  characters, with its status word from AGENTS.md); and a proposed issue comment.
