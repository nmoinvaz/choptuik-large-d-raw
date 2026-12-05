#!/usr/bin/env python3
"""git merge-tree --write-tree --name-only origin/main BRANCH for each branch; and where main cites the branch by name."""
import sys, json, subprocess, re
repo, mainref, branches_file, out = sys.argv[1:5]
res = {}
for b in [l.strip() for l in open(branches_file) if l.strip()]:
    r = subprocess.run(["git", "-C", repo, "merge-tree", "--write-tree", "--name-only", "--no-messages", mainref, b],
                       capture_output=True, text=True)
    lines = r.stdout.split("\n")
    conflicted = [l for l in lines[1:] if l.strip()] if r.returncode == 1 else []
    # cites: the branch name (without origin/) in main's README, notes, findings.csv, AGENTS.md, proof, matter
    short = b.replace("origin/", "", 1)
    g = subprocess.run(["git", "-C", repo, "grep", "-n", "-F", "-e", short, mainref, "--", "README.md", "notes", "findings.csv",
                        "AGENTS.md", "proof", "matter", "PROOF.md", "GAMMA.md", "paper"], capture_output=True, text=True)
    cites = []
    for ln in g.stdout.splitlines():
        # exact token boundary: the name must not continue with [\w/-]
        if re.search(re.escape(short) + r"(?![\w/-])", ln):
            cites.append(ln.split(":", 1)[1][:160] if ln.startswith(mainref + ":") else ln[:160])
    res[b] = dict(rc=r.returncode, n_conflicts=len(conflicted), conflicted=conflicted[:40],
                  tree=lines[0].strip(), err=r.stderr.strip()[:200], cited_by=cites[:5], n_cites=len(cites))
json.dump(res, open(out, "w"), indent=1)
print(sum(1 for v in res.values() if v["rc"] == 0), "clean;", sum(1 for v in res.values() if v["rc"] == 1), "conflicting;",
      sum(1 for v in res.values() if v["rc"] not in (0, 1)), "error")
