# Task: every committed table names the script that makes it, with a lint (#1319), choptuik-large-d

**Why.** AGENTS.md: "Never quote a number that is not in a file in the repository with a script that produces it." A table can
be committed today without its script. `hp/data/nec_angle.csv` came in with commit f1bd2239 alongside only
notes/LIT_REVIEW.md, which quotes 1.1e-9 at D 4 and 1.7e-13 at D 1000 from it, and no script in the tree names it.

**State (t5's count at main 186e753d).** 175 tracked CSV files. 44 have a file name that appears in no tracked .py, .sh, .rs or
.yml file. The list is in `~/out1319/unnamed.txt`. Most of the 44 are made by a script that takes the output path as an
argument or builds the name from a pattern (`stretched_<point>_mconv.csv`), so the maker exists and is only not recorded.

**Steps.**
1. For each of the 44, find its maker. Use the commit that added it (`git log --diff-filter=A --format='%h %s' -- FILE`), that
   commit's message and other files, the notes that name the table, and scripts whose header row equals the table's header.
   Sort them into three classes in `~/out1319/tables.csv` (file, class, maker, command, evidence):
   - **maker in the tree**: the script and the command that writes it;
   - **maker not in the tree**: written by a script that lives only in the raw-data repository or was never committed;
   - **by hand**: typed from logs.
2. Record each maker where a reader looks. Do not add a `#` first line to the CSVs: their readers do not all skip one. Use
   one registry file, `data/csv_makers.csv` (columns: file, maker, command, note), sorted by file, for tables whose name no
   script holds. A pattern such as `hp/data/stretched_*_mconv.csv` may stand for a family. If the repository already has a
   registry that fits (look at SOFTWARE.md, `make_doc_index.py`, `hp/data/README*`), extend that one and say so.
3. For a table with the maker in the tree and its input also in the repository, run the maker and compare byte for byte
   (or say which columns differ). Do this for every such table that takes under 5 minutes. Report every mismatch; do not
   overwrite a committed table.
4. `nec_angle.csv`: write its script. The quantity is in notes/LIT_REVIEW.md's row on Ecker, Ecker and Grumiller
   (arXiv:2411.09233) and in f1bd2239's message: the null-energy-condition angle on stored states against the closed form.
   Derive the formula from the note, put the script beside the hp data scripts, and make it read a state path given as an
   argument. The states are in the raw-data repository, which is public: clone it sparsely
   (`git clone --filter=blob:none --no-checkout https://github.com/nmoinvaz/choptuik-large-d-raw`, then check out only the states
   you need; never clone it whole, it is tens of GB). Reproduce at least the D 4 row, the lowest D row and one large-D row
   that have states, to the table's stated error, with a `--mutate=` that must miss. If a state cannot be found, say which.
5. Add the lint, `check_csv_makers.py` in the root: every tracked CSV must have its file name in a tracked script or be covered
   by the registry, every registry row must match at least one tracked file, and every maker it names must exist (a maker
   outside the tree is written `raw:FOLDER/script` or `hand`, with a note). Controls: `--mutate=plant` (a CSV with neither),
   `--mutate=stale` (a registry row that matches nothing) and `--mutate=gone` (a maker that does not exist) must each exit 1.
   Add it with its controls to the Lint workflow (.github/workflows/lint.yml), written like the jobs beside it, and to the
   list of lints wherever the repository documents them (one place).

Edit only: the new lint, the registry, the new nec script, lint.yml, SOFTWARE.md's index line for new scripts, and
notes/README.md or the doc index if `make_doc_index.py check` asks for it. If LIT_REVIEW.md's two quoted numbers do not reproduce,
report it and leave the note alone.

## How you work (read first)

You run headless on a Fly sprite (x86-64 Linux, 8 cores) for t5, the coordinator of choptuik-large-d. Read AGENTS.md
first and follow it. You have no GitHub credentials and no `gh`: you cannot push or post, and t5 copies your branch to
GitHub and posts for you.

- Your worktree is `~/w1319` on branch `wip/i1319-csv-makers`, made from the tip of main plus two reviewed branches about to be merged. Commit at each step that works and at least every
  10 minutes, and after each commit run `git format-patch origin/main..HEAD -o ~/out1319/patches/`. The sprite can restart
  without warning and kill you, so anything not committed can be lost.
- Python: `~/venv/bin/python` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, sympy, numpy). At most 4 processes, all
  under `nice -n 10`. Run anything longer than 2 minutes as `nohup nice -n 10 ... > ~/out1319/<name>.log 2>&1 &` and wait
  on its log. Your shell's background jobs die after 2 hours. `hpkernel` is not installed and must not be built.
- Edit only the files your task names. Never edit README.md or the papers. If a note or a log says something wrong,
  report it; do not fix it unless the task says to.
- Commit messages: a title of at most 72 characters (count it), with a prefix the repository's history uses (`proof:`,
  `notes:` or the script's name), a body of 1-3 sentences, no attribution lines, and no mention of AI.
- Every number you quote comes from a file a script wrote. Read times from `date -u`. Say what each ± is.
- Every new check must be able to fail: give it a `--mutate=` that makes it fail, run that, and give the exit code.
- Before a run longer than 10 minutes, write its forecast (time and result) in `~/out1319/forecast.md`, then score it.
- Before you finish, run from the root: `wrap_prose.py --since origin/main`, `proof_status_lint.py`,
  `check_links.py`, `make_doc_index.py check`, and `check_la_sites.py` in solver/proof. Each must exit 0. A literal |
  inside a table cell must be written \| even in a code span.
- Cap: 3 hours from your start. Write `date -u` to `~/out1319/start.txt` first. At the cap, commit what works, write the
  report and stop.
- Finish by writing `~/out1319/REPORT.md`: the verdict first; then the branch's commits; each command you ran, with its
  exit code and its decisive line; what is not done; anything wrong in the notes; a proposed findings row (at most 400
  characters, with its status word from AGENTS.md); and a proposed issue comment.

