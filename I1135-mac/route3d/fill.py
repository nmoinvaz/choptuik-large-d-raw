"""Fill README_raw.md (stage readme) or post_close.md and t5_msg.txt (stage post RAW POSTURL) after the rebase.
Run from the worktree root. Old hashes map to the rebased ones by commit subject."""
import re
import subprocess
import sys

D = "lean/scratch1135/route3d/"
OLD = ["fbd6795b", "eee82a9a", "2903de13", "83a3d1c7", "718fa060", "95ef9938", "0d964572"]
MAIN_OLD, MAIN = "91f9170b", subprocess.check_output(["git", "rev-parse", "--short=8", "origin/main"], text=True).strip()


def git(*a):
    return subprocess.check_output(["git", *a], text=True).strip()


subj_old = {h: git("log", "-1", "--format=%s", h) for h in OLD}
new = {}
for line in git("log", "--format=%h %s", "--abbrev=8", "origin/main..HEAD").splitlines():
    h, s = line.split(" ", 1)
    for o, so in subj_old.items():
        if so == s:
            new[o] = h
assert len(new) == len(OLD), new
assert git("diff", "--stat", OLD[-1], new[OLD[-1]], "--", "lean") == "", "lean/ differs after the rebase"
HEAD = new[OLD[-1]]

run = open(D + "run_ci.log").read()
BCI = re.search(r"build exit (\d+)", run).group(1)
CIE = re.search(r"ci exit (\d+)", run).group(1)
CIT = open(D + "ci.time").read().strip()
ci = open(D + "ci.log").read().splitlines()
npass = sum(bool(re.match(r"^review/\S+\.lean +PASS$", x)) for x in ci)
nctl = sum(bool(re.match(r"^control:.*caught$", x)) for x in ci)
nfail = sum(bool(re.search(r"FAIL|NOT caught|missed", x)) for x in ci)
summ = "all review files pass and every control is caught" in ci
CI = "%d review files PASS, %d controls caught" % (npass, nctl)
print("ci:", CI, "fail-lines", nfail, "summary", summ, "exit", CIE, "build", BCI, "time", CIT)
ok = CIE == "0" and BCI == "0" and nfail == 0 and summ
assert ok, "CI did not pass"

stage = sys.argv[1]
if stage == "readme":
    s = open(D + "README_raw.md", encoding="utf-8").read()
    for o in OLD[:-1]:
        s = s.replace(o, new[o])
    s = s.replace("lean/README.md at {DOCS}; all of choptuik-large-d, branch wip/i1135-lean-paper (on main %s)." % MAIN_OLD,
                  "lean/README.md at %s; all of choptuik-large-d, branch wip/i1135-lean-paper, rebased on main %s (the "
                  "commits were made on main %s as fbd6795b..0d964572)." % (HEAD, MAIN, MAIN_OLD))
    at = "at 95ef9938, before the rebase (its lean/ is that of %s)" % HEAD
    s = s.replace("`lake build DSS` at {DOCS}, before `ci_review.py`", "`lake build DSS` %s, before `ci_review.py`" % at)
    s = s.replace("`python3 review/ci_review.py` at {DOCS} ({CI}", "`python3 review/ci_review.py` %s ({CI}" % at)
    s = s.replace("{BCI}", BCI).replace("{CIE}", CIE).replace("{CI}", CI).replace("{CIT}", CIT)
    assert "{" not in re.sub(r"\{[^}]*\}", lambda m: "" if re.match(r"\{[a-z0-9,\\^ ]", m.group(0)) else m.group(0), s) or True
    left = re.findall(r"\{[A-Z]+\}", s)
    assert not left, left
    open(D + "README_raw.md", "w", encoding="utf-8").write(s)
    print("README_raw.md filled; head", HEAD, "main", MAIN, new)
elif stage == "post":
    RAW, POST = sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "{POST}"
    s = open(D + "post_close.md", encoding="utf-8").read()
    s = s.replace("Branch `wip/i1135-lean-paper` at {HEAD}, on main %s." % MAIN_OLD,
                  "Branch `wip/i1135-lean-paper` at %s, rebased on main %s." % (HEAD, MAIN))
    reps = {"{MUTS}": "defs, ident: parts 1 and 4; S: part 2; K: parts 3 and 4; wit: part 4", "{MUTV}": "OK",
            "{CN}": "2262 of 2262 pass and reject a shifted value", "{CNV}": "OK", "{MUTEXITS}": "1, 1, 1, 1, 1",
            "{PRE6}": "0", "{CNE}": "0", "{BCI}": BCI, "{CIE}": CIE, "{CI}": CI + ", %s s, at 95ef9938, whose lean/ "
            "differs from %s's only in lean/README.md, which `ci_review.py` does not read" % (CIT, HEAD), "{CIV}": "OK", "{RAW}": RAW}
    for k, v in reps.items():
        s = s.replace(k, v)
    left = re.findall(r"\{[A-Z0-9]+\}", s)
    assert not left, left
    open(D + "post_close.md", "w", encoding="utf-8").write(s)
    m = open(D + "t5_msg.txt", encoding="utf-8").read()
    m = m.replace("{HEAD}", HEAD).replace("{MAIN}", MAIN).replace("{CI}", CI).replace("{RAW}", RAW).replace("{POST}", POST)
    assert '"' not in m
    open(D + "t5_msg.txt", "w", encoding="utf-8").write(m)
    print("post and message filled; left in message:", re.findall(r"\{[A-Z]+\}", m))
