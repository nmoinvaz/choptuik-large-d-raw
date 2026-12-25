import subprocess
s = open("REPORT.md", encoding="utf-8").read()
log = subprocess.run(["git", "-C", "D:/choptuik-ladder8", "log", "--reverse", "--format=- `%h` %s", "origin/wip/i1326-curve..HEAD"],
                     capture_output=True, text=True, encoding="utf-8", check=True).stdout.rstrip()
a, b = s.index("## Commits\n"), s.index("## Commands\n")
s = s[:a] + "## Commits\n\n" + log + "\n\n" + s[b:]
a = s.index("## Not done\n")
lints = """From the root, all exit 0: `wrap_prose.py --since origin/wip/i1326-curve`, `proof_status_lint.py`, `check_links.py`,
`check_csv_makers.py`, `make_doc_index.py check`, and `check_la_sites.py` in `solver/proof` (0 left). The D 63 check of
`ladder_8up_ties.py` was run again with the final code (`logs/ck63n.log`): the same, exit 0, and its mutation exit 1.

"""
s = s[:a] + lints + s[a:]
open("REPORT.md", "w", encoding="utf-8", newline="").write(s)
