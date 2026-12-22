# Task: does B8's bootstrap close at M = 3? Measure its kernel gain (#364)

**Why.** Theorem B(3)'s first cost is now B8(3) (proof/B3_scope.md 12.8, item 1; 13.1). B8 bounds the outer solution's remainder by a bootstrap on a sector. At M = 1 it is certified (`b8m_atoms.py`,
`b8m_bounds.py`, `b8m_lcj.py`). At M = 3 the data are measured (12.5: h_S 9.75 times M = 1's, d0 6 times, delta_Phi 181), but **whether the bootstrap closes with the kernel gain gamma_F at M = 3 was never
measured**, and B8's threshold (e^14 in arc mode, e^62 in full) rests on it. Answer that in double precision before anyone ports weeks of certificate code.

1. Read proof/B_chain.md 4 and the parts of 8 that use B8, proof/HJ_scope.md 3.8 and 4.4.7, B3_scope.md 2, 10.6, 12.5 and 12.8, then `b8m_atoms.py`, `b8m_bounds.py`, `b8m_h8`'s caller, `n0_held.py` (its B8 part).
   Write the bootstrap inequality with every constant named: which come from the kernel (atoms, cells, gamma_F), which from the data (h_V, h_S, h_c, d0, delta), which are choices (K, delta_ref, L, mode).
2. **Forecast** (`~/out364j/forecast.md`): gamma_F(3), the closing ln n in both modes, and the time, before any M = 3 number.
3. **Measure** in double precision, `solver/proof/b8_gain.py`: the kernel gain and the closing ln n at M = 1 first. It must reproduce the certified M = 1 constants from below (a sampled sup is at most the certified
   bound), with the ratio per constant. Then the same code at M = 3 and 5. The 2 x 2 determinant of M = 1 becomes 6 x 6 at M = 3: write it for general odd M, and check it against `b8m_atoms.py` at M = 1.
4. **Verdict**: closes or not at M = 3, at which ln n, in which mode and with which delta_ref, and what sets it. If it does not close, name the term and by how much, and whether a weight per harmonic (a diagonal
   scaling of the norm) repairs it: try the best scaling, do not only suggest it.
5. **Checks**: a planted constant-coefficient kernel with a known gain; the grid doubled; the controls: one harmonic dropped from the coupling, the kernel's sign flipped, delta_ref below delta_Phi. Each exits 1.
6. **Write-up**: a new section at the end of proof/B3_scope.md before its Progress list, verdict first, at most 90 lines; numbers in CSVs under `solver/proof/data/` that the script writes. Everything is *numerical evidence*.

## How you work (read first)

You run headless on a Fly sprite (x86-64 Linux, 8 cores) for t5, the coordinator of choptuik-large-d. Read AGENTS.md
first and follow it. You have no GitHub credentials and no `gh`: you cannot push or post, and t5 copies your branch to
GitHub and posts for you.

- Your worktree is `~/w364j` on branch `wip/i364-b8gain`, made from origin/main. Commit at each step that works and at least every
  10 minutes, and after each commit run `git format-patch origin/main..HEAD -o ~/out364j/patches/`. The sprite can restart
  without warning and kill you, so anything not committed can be lost.
- Python: `~/venv/bin/python` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, sympy, numpy). At most 4 processes, all
  under `nice -n 10`. Run anything longer than 2 minutes as `nohup nice -n 10 ... > ~/out364j/<name>.log 2>&1 &` and wait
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
- Before a run longer than 10 minutes, write its forecast (time and result) in `~/out364j/forecast.md`, then score it.
- Before you finish, run from the root: `wrap_prose.py --since origin/main`, `proof_status_lint.py`,
  `check_links.py`, `make_doc_index.py check`, and `check_la_sites.py` in solver/proof. Each must exit 0. A literal |
  inside a table cell must be written \| even in a code span.
- Cap: 3 hours from your start. Write `date -u` to `~/out364j/start.txt` first. At the cap, commit what works, write the
  report and stop.
- Finish by writing `~/out364j/REPORT.md`: the verdict first; then the branch's commits; each command you ran, with its
  exit code and its decisive line; what is not done; anything wrong in the notes; a proposed findings row (at most 400
  characters, with its status word from AGENTS.md); and a proposed issue comment.
